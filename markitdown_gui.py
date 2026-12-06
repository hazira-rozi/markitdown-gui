import os
import threading
import webbrowser
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk
from markitdown import MarkItDown

SUPPORTED_EXTENSIONS = {
    ".pdf", ".docx", ".pptx", ".xlsx", ".xls",
    ".html", ".htm", ".csv", ".json", ".xml", ".txt", ".zip",
}

MICROSOFT_REPO_URL = "https://github.com/microsoft/markitdown"
WRAPPER_REPO_URL = "https://github.com/hazira-rozi/markitdown-gui"


class MarkItDownApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("MarkItDown GUI — Document to Markdown Converter")
        self.root.geometry("800x640")
        self.root.minsize(680, 540)

        # State variables
        self.mode_var = tk.StringVar(value="file")  # "file" or "folder"
        self.input_path_var = tk.StringVar()
        self.output_dir_var = tk.StringVar()
        self.custom_output_var = tk.BooleanVar(value=False)
        self.status_var = tk.StringVar(value="Ready")

        # Initialize MarkItDown engine
        self.md_converter = MarkItDown()

        self._setup_styles()
        self._build_ui()

    def _setup_styles(self):
        style = ttk.Style()
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure("TButton", padding=6)
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
        style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"))
        style.configure("Link.TLabel", foreground="#0066cc", font=("Segoe UI", 9, "underline"))

    def _build_ui(self):
        main_frame = ttk.Frame(self.root, padding=16)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Header
        header = ttk.Label(
            main_frame,
            text="MarkItDown GUI — Document to Markdown Converter",
            style="Header.TLabel",
        )
        header.pack(anchor=tk.W, pady=(0, 12))

        # --- File / Folder Configuration ---
        io_frame = ttk.LabelFrame(main_frame, text="Input & Output Configuration", padding=12)
        io_frame.pack(fill=tk.X, pady=(0, 12))
        io_frame.columnconfigure(1, weight=1)

        # Mode Selector Row
        ttk.Label(io_frame, text="Conversion Mode:").grid(row=0, column=0, sticky=tk.W, pady=4)
        mode_frame = ttk.Frame(io_frame)
        mode_frame.grid(row=0, column=1, columnspan=2, sticky=tk.W, padx=8, pady=4)

        ttk.Radiobutton(
            mode_frame,
            text="Single File",
            variable=self.mode_var,
            value="file",
            command=self._on_mode_change,
        ).pack(side=tk.LEFT, padx=(0, 16))

        ttk.Radiobutton(
            mode_frame,
            text="Batch Folder (all supported files)",
            variable=self.mode_var,
            value="folder",
            command=self._on_mode_change,
        ).pack(side=tk.LEFT)

        # Input Path Row
        self.input_label = ttk.Label(io_frame, text="Input File:")
        self.input_label.grid(row=1, column=0, sticky=tk.W, pady=4)

        self.input_entry = ttk.Entry(io_frame, textvariable=self.input_path_var)
        self.input_entry.grid(row=1, column=1, sticky=tk.EW, padx=8, pady=4)

        ttk.Button(io_frame, text="Browse...", command=self._browse_input).grid(
            row=1, column=2, pady=4
        )

        # Output Directory Row
        ttk.Label(io_frame, text="Output Folder:").grid(row=2, column=0, sticky=tk.W, pady=4)
        self.output_entry = ttk.Entry(
            io_frame, textvariable=self.output_dir_var, state="disabled"
        )
        self.output_entry.grid(row=2, column=1, sticky=tk.EW, padx=8, pady=4)

        self.browse_out_btn = ttk.Button(
            io_frame,
            text="Change...",
            command=self._browse_output,
            state="disabled",
        )
        self.browse_out_btn.grid(row=2, column=2, pady=4)

        # Checkbox for Custom Output Directory
        self.custom_chk = ttk.Checkbutton(
            io_frame,
            text="Use custom output folder (defaults to same folder as input)",
            variable=self.custom_output_var,
            command=self._toggle_output_state,
        )
        self.custom_chk.grid(row=3, column=1, columnspan=2, sticky=tk.W, padx=8, pady=(4, 0))

        # --- Action Bar ---
        action_frame = ttk.Frame(main_frame)
        action_frame.pack(fill=tk.X, pady=(0, 12))

        self.convert_btn = ttk.Button(
            action_frame,
            text="Convert to Markdown (.md)",
            style="Accent.TButton",
            command=self._start_conversion,
        )
        self.convert_btn.pack(side=tk.LEFT)

        self.copy_btn = ttk.Button(
            action_frame,
            text="Copy Markdown",
            command=self._copy_to_clipboard,
            state="disabled",
        )
        self.copy_btn.pack(side=tk.LEFT, padx=(8, 0))

        self.progress = ttk.Progressbar(action_frame, mode="indeterminate", length=180)
        self.progress.pack(side=tk.LEFT, padx=12)

        # --- Preview / Log Area ---
        preview_frame = ttk.LabelFrame(
            main_frame, text="Markdown Output Preview / Batch Log", padding=8
        )
        preview_frame.pack(fill=tk.BOTH, expand=True)

        self.preview_text = scrolledtext.ScrolledText(
            preview_frame, wrap=tk.WORD, font=("Consolas", 10), state="disabled"
        )
        self.preview_text.pack(fill=tk.BOTH, expand=True)

        # --- Attribution Footer ---
        credit_frame = ttk.Frame(main_frame)
        credit_frame.pack(fill=tk.X, pady=(8, 0))

        # Row 1: Official Microsoft MarkItDown repository
        ms_row = ttk.Frame(credit_frame)
        ms_row.pack(fill=tk.X)

        ttk.Label(
            ms_row,
            text="Powered by Microsoft MarkItDown (MIT License): ",
            font=("Segoe UI", 9),
        ).pack(side=tk.LEFT)

        ms_link = ttk.Label(
            ms_row,
            text=MICROSOFT_REPO_URL,
            style="Link.TLabel",
            cursor="hand2",
        )
        ms_link.pack(side=tk.LEFT)
        ms_link.bind("<Button-1>", lambda _e: webbrowser.open_new(MICROSOFT_REPO_URL))

        # Row 2: Your GUI wrapper repository
        repo_row = ttk.Frame(credit_frame)
        repo_row.pack(fill=tk.X, pady=(2, 0))

        ttk.Label(
            repo_row,
            text="GUI Wrapper Repository: ",
            font=("Segoe UI", 9),
        ).pack(side=tk.LEFT)

        repo_link = ttk.Label(
            repo_row,
            text=WRAPPER_REPO_URL,
            style="Link.TLabel",
            cursor="hand2",
        )
        repo_link.pack(side=tk.LEFT)
        repo_link.bind("<Button-1>", lambda _e: webbrowser.open_new(WRAPPER_REPO_URL))

        # --- Status Bar ---
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W,
            padding=(8, 4),
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def _on_mode_change(self):
        self.input_path_var.set("")
        if not self.custom_output_var.get():
            self.output_dir_var.set("")

        if self.mode_var.get() == "file":
            self.input_label.config(text="Input File:")
        else:
            self.input_label.config(text="Input Folder:")

    def _browse_input(self):
        if self.mode_var.get() == "file":
            filetypes = [
                (
                    "Supported Documents",
                    "*.pdf *.docx *.pptx *.xlsx *.xls *.html *.htm *.csv *.json *.xml *.txt *.zip",
                ),
                ("PDF Files", "*.pdf"),
                ("Office Documents", "*.docx *.pptx *.xlsx"),
                ("All Files", "*.*"),
            ]
            selected = filedialog.askopenfilename(
                title="Select File to Convert", filetypes=filetypes
            )
            if selected:
                self.input_path_var.set(selected)
                if not self.custom_output_var.get():
                    self.output_dir_var.set(str(Path(selected).parent))
        else:
            selected = filedialog.askdirectory(title="Select Folder to Batch Convert")
            if selected:
                self.input_path_var.set(selected)
                if not self.custom_output_var.get():
                    self.output_dir_var.set(selected)

    def _browse_output(self):
        initial_dir = self.output_dir_var.get() or os.getcwd()
        folder = filedialog.askdirectory(
            title="Select Output Folder", initialdir=initial_dir
        )
        if folder:
            self.output_dir_var.set(folder)

    def _toggle_output_state(self):
        if self.custom_output_var.get():
            self.output_entry.config(state="normal")
            self.browse_out_btn.config(state="normal")
        else:
            self.output_entry.config(state="disabled")
            self.browse_out_btn.config(state="disabled")
            raw_input = self.input_path_var.get().strip()
            if raw_input:
                p = Path(raw_input)
                default_out = p.parent if self.mode_var.get() == "file" else p
                self.output_dir_var.set(str(default_out))

    def _copy_to_clipboard(self):
        content = self.preview_text.get("1.0", tk.END).strip()
        if not content:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(content)
        self.root.update()
        self.status_var.set("Copied preview content to clipboard.")

    def _set_preview_content(self, text: str):
        self.preview_text.config(state="normal")
        self.preview_text.delete("1.0", tk.END)
        self.preview_text.insert(tk.END, text)
        self.preview_text.config(state="disabled")
        self.copy_btn.config(state="normal" if text.strip() else "disabled")

    def _start_conversion(self):
        raw_input = self.input_path_var.get().strip()
        raw_output = self.output_dir_var.get().strip()

        if not raw_input:
            messagebox.showerror("Missing Input", "Please select an input file or folder.")
            return

        input_path = Path(raw_input)
        output_dir = Path(raw_output)

        if not output_dir.is_dir():
            messagebox.showerror("Invalid Output", "Please select a valid output folder.")
            return

        if self.mode_var.get() == "file":
            if not input_path.is_file():
                messagebox.showerror("Invalid File", "The selected input file does not exist.")
                return

            output_file = output_dir / f"{input_path.stem}.md"
            if output_file.exists():
                if not messagebox.askyesno(
                    "Overwrite File?",
                    f"'{output_file.name}' already exists.\nOverwrite it?",
                ):
                    return

            self._set_busy(True, f"Converting {input_path.name}...")
            threading.Thread(
                target=self._run_single_conversion,
                args=(input_path, output_file),
                daemon=True,
            ).start()
        else:
            if not input_path.is_dir():
                messagebox.showerror("Invalid Folder", "The selected input folder does not exist.")
                return

            files_to_convert = [
                f for f in sorted(input_path.iterdir())
                if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
            ]

            if not files_to_convert:
                messagebox.showwarning(
                    "No Supported Files",
                    "No supported documents were found in the selected folder.",
                )
                return

            if not messagebox.askyesno(
                "Confirm Batch Conversion",
                f"Found {len(files_to_convert)} supported file(s) in '{input_path.name}'.\n"
                f"Existing .md files with matching names in '{output_dir}' will be overwritten.\n\n"
                "Continue?",
            ):
                return

            self._set_busy(True, f"Batch converting {len(files_to_convert)} file(s)...")
            threading.Thread(
                target=self._run_batch_conversion,
                args=(files_to_convert, output_dir),
                daemon=True,
            ).start()

    def _run_single_conversion(self, input_path: Path, output_file: Path):
        try:
            result = self.md_converter.convert(str(input_path))
            markdown_content = result.text_content
            output_file.write_text(markdown_content, encoding="utf-8")

            self.root.after(
                0,
                self._on_single_success,
                output_file,
                markdown_content,
            )
        except Exception as exc:
            self.root.after(0, self._on_error, str(exc))

    def _run_batch_conversion(self, files: list[Path], output_dir: Path):
        logs = []
        success_count = 0

        for idx, file_path in enumerate(files, start=1):
            self.root.after(
                0,
                self.status_var.set,
                f"[{idx}/{len(files)}] Converting {file_path.name}...",
            )
            try:
                result = self.md_converter.convert(str(file_path))
                out_file = output_dir / f"{file_path.stem}.md"
                out_file.write_text(result.text_content, encoding="utf-8")
                logs.append(f"[OK]   {file_path.name} -> {out_file.name}")
                success_count += 1
            except Exception as exc:
                logs.append(f"[FAIL] {file_path.name} ({exc})")

        summary = (
            f"Batch Conversion Complete: {success_count}/{len(files)} succeeded.\n"
            f"Output Folder: {output_dir}\n"
            + "-" * 60
            + "\n"
            + "\n".join(logs)
        )
        self.root.after(0, self._on_batch_complete, summary, success_count, len(files))

    def _on_single_success(self, output_file: Path, content: str):
        self._set_busy(False, f"Saved: {output_file}")
        self._set_preview_content(content)
        messagebox.showinfo("Success", f"File converted successfully:\n{output_file}")

    def _on_batch_complete(self, summary_log: str, success_count: int, total: int):
        self._set_busy(False, f"Batch finished: {success_count}/{total} converted.")
        self._set_preview_content(summary_log)
        messagebox.showinfo(
            "Batch Complete",
            f"Converted {success_count} of {total} file(s) to Markdown.",
        )

    def _on_error(self, error_msg: str):
        self._set_busy(False, "Conversion failed.")
        messagebox.showerror("Conversion Error", f"Failed to convert file:\n\n{error_msg}")

    def _set_busy(self, is_busy: bool, status_text: str):
        self.status_var.set(status_text)
        if is_busy:
            self.convert_btn.config(state="disabled")
            self.copy_btn.config(state="disabled")
            self.progress.start(10)
        else:
            self.convert_btn.config(state="normal")
            self.progress.stop()


if __name__ == "__main__":
    root = tk.Tk()
    app = MarkItDownApp(root)
    root.mainloop()