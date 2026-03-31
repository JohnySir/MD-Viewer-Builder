import os
import sys
import json
import shutil
import subprocess
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.panel import Panel
from rich.table import Table

console = Console()

def build():
    console.print(Panel("[bold cyan]Markdown-to-EXE Builder[/bold cyan]", expand=False))

    # 1. Scan for MD files
    md_files = [f for f in os.listdir('.') if f.endswith('.md') and f != 'GEMINI.md']
    if not md_files:
        console.print("[bold red]Error: No .md files found in the current directory![/bold red]")
        return

    console.print(f"[green]Found {len(md_files)} Markdown file(s):[/green]")
    for f in md_files:
        console.print(f" - {f}")

    # 2. Create bundled_files.json
    console.print("\n[yellow]Preparing content...[/yellow]")
    bundled_data = {}
    for f in md_files:
        try:
            with open(f, 'r', encoding='utf-8') as file:
                bundled_data[f] = file.read()
        except UnicodeDecodeError:
            with open(f, 'r', encoding='latin-1') as file:
                bundled_data[f] = file.read()
    
    with open('bundled_files.json', 'w', encoding='utf-8') as f:
        json.dump(bundled_data, f, ensure_ascii=False, indent=2)
    
    console.print("[green]Created bundled_files.json[/green]")

    # 3. Check for icon
    icon_arg = []
    if os.path.exists('icon.ico'):
        console.print("[green]Found icon.ico, will use it for the EXE.[/green]")
        icon_arg = ['--icon=icon.ico']
    else:
        console.print("[dim]No icon.ico found, using default icon.[/dim]")

    # 4. Run PyInstaller
    exe_name = "MD_Viewer"
    if len(md_files) == 1:
        exe_name = os.path.splitext(md_files[0])[0]

    # Clean previous build artifacts
    if os.path.exists('dist'): shutil.rmtree('dist')
    if os.path.exists('build'): shutil.rmtree('build')

    pyinstaller_cmd = [
        'pyinstaller',
        '--onefile',
        '--noconsole',
        f'--name={exe_name}',
        '--add-data=bundled_files.json;.',
        '--clean',
        *icon_arg,
        'viewer.py'
    ]

    console.print(f"\n[bold blue]Starting build process for {exe_name}.exe...[/bold blue]")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console
    ) as progress:
        task = progress.add_task("[cyan]Bundling with PyInstaller...", total=None)
        
        process = subprocess.Popen(
            pyinstaller_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            shell=True
        )

        while True:
            line = process.stdout.readline()
            if not line and process.poll() is not None:
                break
            if line:
                progress.update(task, description=f"[cyan]Packing: {line[:50].strip()}...")
        
        if process.returncode != 0:
            console.print("[bold red]PyInstaller failed![/bold red]")
            # No cleanup on failure to allow investigation
            return

        progress.update(task, completed=100, description="[bold green]Build Complete![/bold green]")

    # 5. Cleanup temp files
    console.print("\n[yellow]Cleaning up temporary build files...[/yellow]")
    if os.path.exists('bundled_files.json'):
        os.remove('bundled_files.json')
    if os.path.exists(f'{exe_name}.spec'):
        os.remove(f'{exe_name}.spec')
    
    # We keep 'dist' and 'build' might be cleaned if user wants, but usually we leave 'dist'
    console.print(Panel(f"[bold green]Success![/bold green]\nYour standalone EXE is in the [bold]dist/[/bold] folder.", expand=False))

if __name__ == "__main__":
    build()
