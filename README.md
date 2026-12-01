# dwi-menulis

Skill untuk AI coding/writing agent dalam menyusun, menyunting, dan memformat dokumen akademik (`.docx` & PDF) berbahasa Indonesia maupun Inggris agar rapi, sesuai EYD V, bebas ciri tulisan AI, dan lolos audit tipografi serta paginasi.

## Fitur Utama

- **Dua Mode Format Dokumen:**
  - *Authentic Student* (tugas mingguan, esai singkat, LKM tanpa template khusus)
  - *Dokumen Formal* (proposal, makalah, laporan, skripsi/tesis) lengkap dengan aturan margin, penomoran halaman Romawi/Arab per section, serta fallback pedoman Undiksha 2016 (`references/pedoman-undiksha-2016.md`).
- **Audit Bahasa & Anti-AI (`scripts/periksa.py`):** Pemeriksaan kaidah EYD V, kata baku KBBI, singkatan, kalimat efektif, dan deteksi pola kalimat AI (Indonesia & Inggris).
- **Verifikasi Sitasi (`scripts/openalex.py`):** Pencocokan metadata jurnal/artikel via OpenAlex/Crossref serta format rujukan APA/IEEE.
- **Manipulasi `.docx` Aman (`scripts/docx_helpers.py`):** Helper `python-docx` untuk modifikasi langsung tanpa merusak gambar atau *section break*.
- **Ekstraktor Pedoman Kampus (`scripts/scan_pedoman.py`):** Mengekstrak ringkasan aturan format dari PDF pedoman kampus lain.
- **QA Audit PDF (`scripts/qa_audit.sh`):** Audit halaman kosong, kepadatan teks, konsistensi font, placeholder belum terisi, dan karakter em-dash.

## Cara Pasang

Clone repositori ini ke direktori skills agent yang kamu gunakan, misalnya:

```bash
# Antigravity
git clone <URL_REPO> ~/.gemini/config/skills/dwi-menulis

# Atau di direktori agent lain (mis. ~/.agents/skills/dwi-menulis)
```

> Catatan: Pengguna **tidak perlu** memiliki file PDF pedoman asli Undiksha karena ringkasan aturannya sudah diekstrak ke `references/pedoman-undiksha-2016.md`.

## Dependensi

- **Python 3** (untuk semua skrip di `scripts/`): Jalankan lewat `bash scripts/run_python.sh <script.py>` agar otomatis membuat virtualenv lokal (`~/.cache/dwi-menulis-venv`) dan memasang `python-docx` serta `Pillow`.
- **Opsional (untuk `scripts/qa_audit.sh`):**
  - `wordcraft-cli` (konversi `.docx` ke PDF dengan pembaruan field/TOC)
  - `poppler-utils` (`pdfinfo`, `pdffonts`, `pdftotext`)

## Cara Berkontribusi

Pull Request dan Issue sangat terbuka, misalnya untuk:
- Menambah aturan kata baku, singkatan, atau pola anti-AI di `references/` dan `scripts/periksa.py`
- Menambahkan ringkasan pedoman penulisan kampus/prodi lain (gunakan `scripts/scan_pedoman.py <pedoman.pdf>`)
- Memperbaiki helper `python-docx` atau aturan QA di `scripts/`
