# 🚀 MD-Viewer: Portable Markdown-to-EXE

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Platform: Windows](https://img.shields.io/badge/platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![UI: Dark Mode](https://img.shields.io/badge/ui-dark--mode-blueviolet.svg)](#)

**MD-Viewer** is a high-performance, lightweight tool designed to transform your Markdown documents into sleek, **standalone Windows executables (.exe)**. No Python installation, no browser tabs, and zero runtime dependencies required on the target machine.

---

## ✨ Key Features

- **📦 True Portability:** Generates a single-file EXE. Move it to any Windows PC and it just works.
- **🎨 Stunning Dark UI:** A refined, modern interface with a deep grey palette, readable typography, and smooth transitions.
- **📂 Multi-File Support:** Bundles multiple `.md` files automatically and provides an elegant file picker on launch.
- **📍 Dynamic Sidebar TOC:** Automatically scans your Markdown for headers and builds a clickable Table of Contents.
- **⚡ High Performance:** Powered by `pywebview` and the Chromium-based **WebView2** engine for instant rendering.
- **🖼️ Custom Branding:** Automatically embeds `icon.ico` into the final executable if present in the folder.
- **🔍 Advanced Rendering:** Full support for GFM (GitHub Flavored Markdown), tables, code blocks, and footnotes.

---

## 📸 Preview

> *Imagine a sleek, dark-themed interface with a sidebar on the left and beautifully rendered Markdown on the right.*
> 
> | Feature | Description |
> | :--- | :--- |
> | **Navigation** | Smooth scroll-to-section via the TOC or a dedicated "Back to Top" button. |
> | **Selection** | A focused overlay to choose between documents when multiple files are bundled. |
> | **Reading** | Clean line heights and optimized column widths for long-form reading. |

---

## 🛠️ Quick Start

### 1. Prerequisites
Ensure you have **Python 3.10+** installed. The final executable requires **Microsoft Edge WebView2 Runtime** (standard on Windows 10/11).

### 2. Setup
Clone the repository and install the builder dependencies:
```powershell
git clone https://github.com/JohnySir/MD-Viewer-Builder.git
cd MD-Viewer-Builder
pip install -r requirements.txt
```

### 3. Build Your EXE
Place your `.md` files in the root folder. Optionally, add an `icon.ico` for custom branding.
```powershell
python builder.py
```

### 4. Distribution
Find your finished standalone app in the `dist/` folder!

---

## ⚙️ How it Works

1. **Scanner:** The `builder.py` script scans your directory for all `.md` files.
2. **Bundler:** Content is serialized into a JSON data structure and prepared for embedding.
3. **Compiler:** `PyInstaller` compiles the `viewer.py` logic along with the bundled content into a single binary.
4. **Viewer:** Upon launch, the app extracts the content into memory and renders it using a custom-themed HTML/JS shell.

---

## 🧩 Tech Stack

- **[markdown-it-py](https://github.com/executablebooks/markdown-it-py):** The engine behind the precise Markdown rendering.
- **[pywebview](https://pywebview.flowrl.com/):** Creates the native window and provides the JS-Python bridge.
- **[Rich](https://github.com/Textualize/rich):** Powers the beautiful, colorful CLI build process.
- **[PyInstaller](https://www.pyinstaller.org/):** Handles the binary compilation and resource bundling.

---

## ⚠️ Troubleshooting: Windows Sandbox

If you are running the EXE in a **Windows Sandbox** or a very clean OS installation and see a white screen:
1. Ensure the **WebView2 Runtime** is installed.
2. The app is optimized for the **Edge/Chromium** engine. If the environment defaults to an older IE engine, some styles may not render.
3. The app includes a built-in polling mechanism to ensure the JS-Python bridge initializes correctly even in slower virtual environments.

---

## 🤝 Contributing

Contributions are welcome! Whether it's a new CSS theme, improved Markdown plugins, or better CLI feedback—feel free to open a PR.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<p align="center">
  Developed with ❤️ for the Markdown Community.
</p>
