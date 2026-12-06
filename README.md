# MarkItDown GUI

> Bahasa / Language: **Bahasa Indonesia** | [English](README.en.md)

Antarmuka grafis (GUI) desktop yang ringan dan lintas platform untuk **[Microsoft MarkItDown](https://github.com/microsoft/markitdown)**, dibangun menggunakan Python dan `tkinter`. Ubah berbagai format dokumen (PDF, Word, PowerPoint, Excel, HTML, CSV, JSON, XML, dan lainnya) menjadi berkas **Markdown (`.md`)** dengan mudah tanpa perlu mengetik perintah di terminal.

---

## Fitur Utama

* **Mode Berkas Tunggal & Batch Folder:** Konversi satu dokumen secara satuan atau konversi seluruh dokumen yang didukung di dalam satu folder sekaligus.
* **Pengaturan Lokasi Output Otomatis:** Hasil konversi `.md` otomatis disimpan di folder yang sama dengan berkas/folder asal, disertai opsi untuk memilih folder tujuan khusus.
* **Pratinjau Langsung & Salin ke Clipboard:** Lihat hasil teks Markdown secara instan di layar dan salin ke *clipboard* dengan satu klik.
* **Antarmuka Responsif (Non-Blocking UI):** Proses konversi berjalan di *background thread* sehingga aplikasi tidak macet (*not responding*) saat memproses PDF berukuran besar atau puluhan berkas sekaligus.

---

## Prasyarat & Instalasi

1. **Kloning repositori ini:**
   ```bash
   git clone [https://github.com/hazira-rozi/markitdown-gui.git](https://github.com/hazira-rozi/markitdown-gui.git)
   cd markitdown

   ```

2. **Instal pustaka Microsoft `markitdown` beserta seluruh dependensinya:**
   ```bash
   python -m pip install "markitdown[all]"

   ```

*(Catatan untuk pengguna Linux: pastikan paket `python3-tkinter` sudah terpasang melalui manajer paket distribusi Anda.)*

3. **Jalankan aplikasi:**
   ```bash
   python markitdown_gui.py

   ```

---

## Membuat File `.exe` Mandiri untuk Windows (Opsional)

Jika ingin membagikan aplikasi ini ke pengguna Windows yang tidak memiliki instalasi Python:

   ```powershell
   python -m pip install pyinstaller
   python -m PyInstaller --noconfirm --onefile --windowed --name "MarkItDown-GUI" --collect-all markitdown --collect-all magika markitdown_gui.py

   ```

Berkas aplikasi siap pakai akan tersedia di folder `dist/MarkItDown-GUI.exe`.

---

## Kredit & Apresiasi

* **Mesin Konversi Utama:** Seluruh proses ekstraksi dokumen dan konversi ke Markdown sepenuhnya ditenagai oleh **[Microsoft MarkItDown](https://github.com/microsoft/markitdown)**, proyek sumber terbuka yang dikembangkan oleh **Microsoft** di bawah lisensi MIT.
* **Antarmuka Pengguna (GUI):** Dibangun menggunakan pustaka standar Python `tkinter` / `ttk`.

---

## Lisensi

Proyek pembungkus GUI ini dirilis di bawah **Lisensi MIT**. Silakan merujuk ke [repositori resmi Microsoft MarkItDown](https://github.com/microsoft/markitdown/blob/main/LICENSE) untuk detail lisensi pustaka utamanya.
