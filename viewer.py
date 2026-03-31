import sys
import os
import json
import base64
import webview
from markdown_it import MarkdownIt
from mdit_py_plugins.front_matter import front_matter_plugin
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.anchors import anchors_plugin

# Configuration
DARK_THEME_CSS = """
:root {
    --bg-color: #1e1e1e;
    --text-color: #d4d4d4;
    --header-color: #569cd6;
    --link-color: #4ec9b0;
    --code-bg: #2d2d2d;
    --border-color: #404040;
    --sidebar-bg: #252526;
    --button-bg: #0e639c;
    --button-hover: #1177bb;
}

body {
    background-color: var(--bg-color);
    color: var(--text-color);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    margin: 0;
    padding: 0;
    line-height: 1.6;
    display: flex;
    height: 100vh;
}

#sidebar {
    width: 250px;
    background-color: var(--sidebar-bg);
    border-right: 1px solid var(--border-color);
    overflow-y: auto;
    padding: 20px;
    flex-shrink: 0;
    display: flex;
    flex-direction: column;
}

#content {
    flex-grow: 1;
    overflow-y: auto;
    padding: 40px;
    scroll-behavior: smooth;
    position: relative;
}

.markdown-body {
    max-width: 900px;
    margin: 0 auto;
}

h1, h2, h3, h4, h5, h6 { color: var(--header-color); border-bottom: 1px solid var(--border-color); padding-bottom: 0.3em; }
a { color: var(--link-color); text-decoration: none; }
a:hover { text-decoration: underline; }

code {
    background-color: var(--code-bg);
    padding: 0.2em 0.4em;
    border-radius: 3px;
    font-family: 'Consolas', 'Monaco', monospace;
}

pre {
    background-color: var(--code-bg);
    padding: 16px;
    border-radius: 6px;
    overflow: auto;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
}

th, td {
    border: 1px solid var(--border-color);
    padding: 8px 12px;
}

th { background-color: var(--sidebar-bg); }

blockquote {
    border-left: 4px solid var(--header-color);
    margin: 0;
    padding-left: 20px;
    color: #a0a0a0;
}

/* Scroll to top button */
#scroll-top {
    position: fixed;
    bottom: 30px;
    right: 30px;
    background: var(--button-bg);
    color: white;
    border: none;
    border-radius: 50%;
    width: 45px;
    height: 45px;
    cursor: pointer;
    display: none;
    font-size: 20px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.3);
}

#scroll-top:hover { background: var(--button-hover); }

/* File Chooser (for multiple files) */
#file-chooser {
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(0,0,0,0.85);
    z-index: 1000;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.file-item {
    background: var(--sidebar-bg);
    padding: 15px 30px;
    margin: 10px;
    border-radius: 5px;
    cursor: pointer;
    width: 300px;
    text-align: center;
    transition: transform 0.2s;
    border: 1px solid var(--border-color);
}

.file-item:hover { transform: scale(1.05); background: var(--button-bg); }

/* TOC Sidebar items */
.toc-item {
    display: block;
    padding: 5px 0;
    font-size: 0.9em;
    color: #ccc;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
"""

JS_LOGIC = """
function scrollToTop() {
    document.getElementById('content').scrollTo(0, 0);
}

function scrollToSection(id) {
    const el = document.getElementById(id);
    if (el) {
        el.scrollIntoView({ behavior: 'smooth' });
    }
}

function handleScroll() {
    const btn = document.getElementById('scroll-top');
    const content = document.getElementById('content');
    if (content.scrollTop > 300) {
        btn.style.display = 'block';
    } else {
        btn.style.display = 'none';
    }
}

function openFile(filename) {
    document.getElementById('file-chooser').style.display = 'none';
    pywebview.api.get_markdown(filename).then(res => {
        document.getElementById('markdown-render').innerHTML = res.html;
        document.getElementById('sidebar-toc').innerHTML = res.toc;
        document.title = filename + ' - MD Viewer';
    });
}

document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('content').addEventListener('scroll', handleScroll);
});
"""

class API:
    def __init__(self, md_files):
        self.md_files = md_files
        self.md = (
            MarkdownIt("gfm-like")
            .use(front_matter_plugin)
            .use(footnote_plugin)
            .use(anchors_plugin)
        )

    def get_markdown(self, filename):
        raw_content = self.md_files.get(filename, "# File not found")
        html = self.md.render(raw_content)
        
        # Extract headers for TOC
        toc_html = "<h3>Table of Contents</h3>"
        import re
        headers = re.findall(r'^(#{1,6})\s+(.*)', raw_content, re.MULTILINE)
        if headers:
            for level, title in headers:
                indent = (len(level) - 1) * 15
                # Clean title for anchor (basic slugify)
                slug = re.sub(r'[^\w\s-]', '', title.lower()).replace(' ', '-')
                toc_html += f'<a class="toc-item" style="padding-left: {indent}px" href="#{slug}" onclick="scrollToSection(\'{slug}\')">{title}</a>'
        else:
            toc_html += "<p>No headers found</p>"

        return {"html": html, "toc": toc_html}

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

def main():
    try:
        data_path = resource_path("bundled_files.json")
        if os.path.exists(data_path):
            with open(data_path, 'r', encoding='utf-8') as f:
                md_files = json.load(f)
        else:
            md_files = {}
            for f in os.listdir('.'):
                if f.endswith('.md') and f != 'GEMINI.md':
                    with open(f, 'r', encoding='utf-8', errors='ignore') as file:
                        md_files[f] = file.read()
    except Exception as e:
        md_files = {"Error": f"# Error loading files\n\n{str(e)}"}

    api = API(md_files)
    
    file_list_html = "".join([f'<div class="file-item" onclick="openFile(\'{f}\')">{f}</div>' for f in md_files.keys()])
    show_chooser = 'flex' if len(md_files) > 1 else 'none'
    auto_open = list(md_files.keys())[0] if len(md_files) == 1 else ""

    html_shell = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>{DARK_THEME_CSS}</style>
    </head>
    <body>
        <div id="sidebar">
            <div id="sidebar-toc"></div>
        </div>
        <div id="content">
            <div id="markdown-render" class="markdown-body"></div>
            <button id="scroll-top" onclick="scrollToTop()">↑</button>
        </div>
        
        <div id="file-chooser" style="display: {show_chooser}">
            <h2 style="color: white;">Select a Markdown file</h2>
            {file_list_html}
        </div>

        <script>{JS_LOGIC}</script>
        <script>
            window.addEventListener('pywebviewready', () => {{
                if ("{auto_open}") {{
                    openFile("{auto_open}");
                }}
            }});
        </script>
    </body>
    </html>
    """

    window = webview.create_window("Markdown Viewer", html=html_shell, js_api=api, width=1200, height=800)
    webview.start()

if __name__ == "__main__":
    main()
