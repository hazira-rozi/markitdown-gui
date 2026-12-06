# MarkItDown GUI

> Language / Bahasa: [Bahasa Indonesia](README.md) | **English**

A lightweight, cross-platform desktop GUI wrapper for **[Microsoft MarkItDown](https://github.com/microsoft/markitdown)** built with Python and `tkinter`. Easily convert various document formats (PDF, Word, PowerPoint, Excel, HTML, CSV, JSON, XML, and more) into clean **Markdown (`.md`)** files without using the command line.

---

## Key Features

* **Single File & Batch Folder Modes:** Convert an individual document or batch-convert all supported files inside a directory at once.
* **Smart Output Path Handling:** Automatically saves `.md` output in the same directory as the source file/folder, with an optional toggle to specify a custom destination folder.
* **Live Preview & Clipboard Copy:** Inspect the generated Markdown immediately and copy it to your clipboard in one click.
* **Non-Blocking UI:** Runs conversions on a background worker thread so the window remains responsive during large PDF or batch jobs.

---

## Prerequisites & Installation

1. **Clone this repository:**
   ```bash
   git clone [https://github.com/hazira-rozi/markitdown-gui.git](https://github.com/hazira-rozi/markitdown-gui.git)
   cd markitdown
   
   ```

2.  **Install Microsoft 'markitdown' with all document dependencies:**
   ```bash
   python -m pip install "markitdown[all]"

   ```

*(Note for Linux users: ensure `python3-tkinter` is installed via your system package manager.)*
3. **Run the application:**
   ```bash
   python markitdown_gui.py

   ```

---

## Building a Standalone Windows `.exe` (Optional)

To distribute this app to Windows users without requiring a Python installation:

   ```powershell
   python -m pip install pyinstaller
   python -m PyInstaller --noconfirm --onefile --windowed --name "MarkItDown-GUI" --collect-all markitdown --collect-all magika markitdown_gui.py

   ```

The compiled executable will be generated at `dist/MarkItDown-GUI.exe`.

---

## Credits & Acknowledgments

* **Core Conversion Engine:** All document parsing and Markdown conversion logic is powered by **[Microsoft MarkItDown](https://github.com/microsoft/markitdown)**, developed by **Microsoft** and licensed under the MIT License.
* **GUI Wrapper:** Built using Python's standard `tkinter` / `ttk` toolkit.

---

## License

This GUI wrapper is released under the **MIT License**. Please refer to the [official Microsoft MarkItDown repository](https://github.com/microsoft/markitdown/blob/main/LICENSE) for upstream licensing details.

```

*(Note: Because nested triple backticks inside a single chat block can get split by the browser renderer, verify that the three `bash` and `powershell` code blocks inside your pasted files close cleanly with three backticks ```` ``` ```` on their own line before committing in VS Code.)*