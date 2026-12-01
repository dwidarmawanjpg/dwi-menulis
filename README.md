# `dwi-menulis` — Academic Writing, Anti-AI & `.docx` Formatting Skill

**`dwi-menulis`** adalah *Agent Skill* (kompatibel dengan standar [Agent Skills](https://agentskills.io)) yang dirancang untuk mengubah AI coding/writing agent menjadi asisten penulisan dan pemformatan dokumen akademik yang **rapi, taat EYD V, bebas klise tulisan AI, jujur terhadap rujukan, dan siap cetak dalam format `.docx` maupun PDF**.

Berbeda dari sekadar *system prompt* biasa, skill ini membekali agent dengan **13 berkas referensi kaidah bahasa & pedoman**, **6 skrip otomasi Python/Bash**, serta **aset grafis** untuk memvalidasi isi, mengecek DOI/daftar pustaka, memanipulasi XML `.docx` secara aman, hingga mengaudit hasil ekspor PDF halaman demi halaman.

> **Langsung lompat ke:** [Cara Install](#-cara-install) · [Before & After](#-before--after-contoh-nyata) · [Cara Pakai & Tes](#-cara-pakai--tes-setelah-install) · [Struktur Direktori](#-struktur-direktori)

---

## Kenapa Pakai `dwi-menulis`?

| Aspek | Tanpa Skill (AI Standar) | Dengan `dwi-menulis` |
| :--- | :--- | :--- |
| **Gaya Bahasa** | Penuh klise (*"Di era digital ini..."*, *"memainkan peran krusial"*), boros kata, banyak *em-dash* (`—`). | Langsung ke inti, mengalir, bebas pola AI (*Indonesia & Inggris*), tanpa mengubah argumen asli penulis. |
| **Kaidah EYD V & KBBI** | Sering campur aduk bentuk tidak baku (*analisa*, *resiko*, *merubah*) dan salah format angka/satuan. | Dicek otomatis oleh `scripts/periksa.py` (desimal koma, satuan berspasi `25 °C`, kata baku, kalimat efektif). |
| **Integritas Referensi** | Rentan mengarang DOI, tahun, atau menyisipkan fakta tambahan yang tidak ada di naskah. | Wajib verifikasi ganda via `scripts/openalex.py` (OpenAlex/Crossref) + Web Search. Data kurang ditandai `[PERLU DATA: …]`. |
| **Edit File `.docx`** | Sering membuat file baru dari nol atau menimpa `p.text` sehingga logo/gambar dan *section break* hilang. | **Direct modification** via `scripts/docx_helpers.py` — merevisi teks tanpa merusak gambar, rumus OMML, atau margin. |
| **Format & Paginasi** | Nomor halaman sering kacau (cover ikut bernomor, halaman kosong terselip, tabel terpotong). | Mendukung mode **Authentic Student** maupun **Dokumen Formal** (Romawi/Arab per section) + audit PDF via `scripts/qa_audit.sh`. |

---

## Cara Install

Pilih salah satu cara di bawah sesuai sistem operasi dan AI agent yang kamu gunakan.

### Opsi 1 — Cara Tercepat via CLI (`npx skills`)

Jika sudah terpasang Node.js, cukup jalankan:

```bash
npx skills add dwidarmawanjpg/dwi-menulis
```

Ikuti pilihan di layar untuk memasangnya ke agent yang kamu pakai (Antigravity, Claude Code, Cursor, Codex, OpenCode, dll.).

### Opsi 2 — Manual via `git clone` (Disarankan untuk Kontributor)

#### Linux / macOS

```bash
# Untuk Antigravity
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git ~/.gemini/config/skills/dwi-menulis

# Untuk Claude Code
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git ~/.claude/skills/dwi-menulis

# Untuk agent standar ~/.agents/skills/ (Codex, OpenCode, dll.)
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git ~/.agents/skills/dwi-menulis
```

#### Windows (PowerShell)

```powershell
# Untuk Antigravity
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git "$env:USERPROFILE\.gemini\config\skills\dwi-menulis"

# Untuk Claude Code
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git "$env:USERPROFILE\.claude\skills\dwi-menulis"

# Untuk agent standar .agents\skills\
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git "$env:USERPROFILE\.agents\skills\dwi-menulis"
```

#### Pasang Khusus di Satu Folder Proyek Saja

Jika hanya ingin dipakai di satu folder tugas/skripsi tertentu, clone ke dalam proyek tersebut:

```bash
git clone https://github.com/dwidarmawanjpg/dwi-menulis.git .agents/skills/dwi-menulis
```

### Opsi 3 — Tanpa Git (Download ZIP)

1. Klik tombol **Code** → **Download ZIP** di halaman repo ini.
2. Ekstrak folder hasil download, lalu ubah namanya menjadi `dwi-menulis` (pastikan file `SKILL.md` ada langsung di dalam folder `dwi-menulis/`).
3. Pindahkan folder `dwi-menulis` ke direktori skills agent milikmu (misalnya `~/.gemini/config/skills/dwi-menulis` atau `~/.agents/skills/dwi-menulis`).

> **Catatan:** Pengguna **tidak perlu** memiliki file PDF pedoman asli Undiksha—seluruh intisari aturannya sudah tersimpan di `references/pedoman-undiksha-2016.md`.

---

## Cara Pakai & Tes Setelah Install

1. **Restart / buka sesi baru** di AI agent kamu agar daftar skill dimuat ulang.
2. **Tes dengan prompt sederhana**, misalnya:
   - *"Gunakan skill `dwi-menulis` untuk menyunting paragraf ini agar bebas pola AI dan sesuai EYD V."*
   - *"Rapikan format file `tugas.docx` ini sesuai mode Authentic Student di `dwi-menulis`."*
   - *"Cek daftar pustaka di `makalah.docx` memakai `dwi-menulis`."*
3. **Update ke versi terbaru** (jika install via `git clone`):

```bash
cd ~/.gemini/config/skills/dwi-menulis   # sesuaikan dengan lokasi install kamu
git pull
```

---

## Before & After (Contoh Nyata)

### 1. Penulisan Pendahuluan (Anti-AI & Kalimat Efektif)

> **Before (Kaku / Khas AI):**
> *"Di era digital ini, tidak dapat dipungkiri bahwa teknologi Internet of Things memainkan peran yang sangat penting dalam berbagai macam bidang kehidupan. Hal ini menunjukkan bahwa diperlukan adanya suatu sistem di mana data hasil uji emisi kendaraan, yang saat ini masih dicatat manual dan memakan waktu sekitar 15 menit per kendaraan, dapat dipantau secara real-time. Oleh karena itu, dalam penelitian ini membahas perancangan sistem pemantauan uji emisi."*

> **After (`dwi-menulis`):**
> *"Hasil uji emisi kendaraan masih dicatat manual dan memakan waktu sekitar 15 menit per kendaraan. Penelitian ini merancang sistem berbasis *Internet of Things* (IoT) untuk memantau hasil uji emisi secara langsung (*real-time*)."*

*Apa yang diperbaiki:* Pembuka klise (*"Di era digital ini..."*), kata mubazir (*"berbagai macam"*), konstruksi *"di mana"*, dan kalimat tanpa subjek (*"dalam penelitian ini membahas..."*) dibuang—tanpa mengarang angka baru (angka `15 menit` dipertahankan dari naskah asli).

### 2. Bagian Metode & Hasil (Padat & Taat EYD V)

> **Before:**
> *"Telah dilakukan pengukuran terhadap tegangan keluaran oleh peneliti dengan menggunakan osiloskop, yang mana pengukuran tersebut dilakukan sebanyak 3 kali pengulangan di mana setiap pengulangan dilakukan pada suhu 25 derajat Celcius."*

> **After (`dwi-menulis`):**
> *"Tegangan keluaran diukur dengan osiloskop sebanyak tiga kali pada suhu 25 °C."*

*Apa yang diperbaiki:* Dari 32 kata menjadi 12 kata tanpa kehilangan satu pun informasi. Bentuk pasif `diukur` dipertahankan karena lazim pada bab Metode, dan penulisan satuan disesuaikan dengan EYD V (`25 °C`).

### 3. Kejujuran Data pada Simpulan

> **Before:**
> *"Dengan demikian dapat disimpulkan bahwa secara keseluruhan sistem yang dirancang telah berhasil berjalan dengan baik pada 48 dari 50 uji dan dapat menjadi salah satu solusi yang inovatif. Adapun 2 kegagalan terjadi pada saat sinyal seluler lemah."*

> **After (`dwi-menulis`):**
> *"Sistem bekerja sesuai rancangan pada 48 dari 50 uji. Dua kegagalan terjadi saat sinyal seluler lemah. [PERLU DATA: rencana penanganan sinyal lemah, bila ingin dijadikan saran]"*

*Apa yang diperbaiki:* Klaim normatif (*"solusi yang inovatif"*) dihapus, dan celah data ditandai secara eksplisit alih-alih diisi asumsi buatan AI.

---

## Fitur Utama

1. **Dua Mode Format Dokumen:**
   - **Mode A — Authentic Student (*"Seadanya"*):** Untuk tugas mingguan, analisis kasus, esai singkat, atau LKM. Kertas A4, margin 2.5 cm, Times New Roman 12 pt, spasi 1.15, rata kiri-kanan, identitas polos tanpa tabel lebar atau dekorasi berlebihan.
   - **Mode B — Dokumen Formal:** Untuk proposal, makalah, laporan PKL/magang, hingga skripsi/tesis. Lengkap dengan aturan section break, penomoran halaman terpisah (Cover disembunyikan → Halaman awal Romawi kecil `i, ii, iii` → BAB I angka Arab `1, 2, 3`), tata letak cover, serta referensi bawaan **Pedoman Undiksha 2016** (`references/pedoman-undiksha-2016.md`).
2. **Audit Bahasa & Pola AI (`scripts/periksa.py`):** Mendeteksi kata tidak baku, kesalahan EYD V, singkatan, dan pola kalimat AI dalam bahasa Indonesia maupun Inggris.
3. **Verifikasi Sitasi (`scripts/openalex.py`):** Mengecek keaslian metadata artikel/DOI ke OpenAlex/Crossref dan memformat sitasi APA/IEEE.
4. **Ekstraktor Pedoman Kampus (`scripts/scan_pedoman.py`):** Punya file PDF pedoman penulisan kampus/prodi sendiri? Ekstrak ringkasan aturannya langsung agar bisa dipakai agent.
5. **QA Visual & Tipografi PDF (`scripts/qa_audit.sh`):** Mengecek jumlah halaman, konsistensi font (`pdffonts`), kepadatan kata per halaman, mendeteksi halaman kosong (*blank page defect*), placeholder `[PERLU DATA: …]`, dan sisa karakter `—`.

---

## Struktur Direktori

```text
dwi-menulis/
├── SKILL.md                          # Instruksi utama & alur kerja agent
├── README.md                         # Dokumentasi repositori ini
├── assets/
│   └── logo_undiksha.png             # Aset logo untuk cover formal Undiksha
├── references/                       # Rujukan kaidah (dimuat sesuai kebutuhan)
│   ├── bagian-naskah.md              # Struktur bab & panduan isi per bagian
│   ├── contoh-sebelum-sesudah.md     # Contoh suntingan lintas bidang ilmu
│   ├── ejaan-eyd-v.md                # Angka, desimal, satuan, tanda baca EYD V
│   ├── istilah.md                    # Aturan serapan, padanan, & cetak miring
│   ├── kalimat-efektif.md            # Pola perbaikan subjek hilang & pleonasme
│   ├── kata-baku.md                  # Daftar kata baku KBBI
│   ├── pedoman-undiksha-2016.md      # Ringkasan Pedoman Karya Ilmiah Undiksha
│   ├── pertahankan.md                # Hal yang tidak boleh dikoreksi berlebihan
│   ├── pola-ai-inggris.md            # Pola anti-AI berbahasa Inggris
│   ├── pola-ai.md                    # Pola anti-AI berbahasa Indonesia
│   ├── singkatan.md                  # Kaidah singkatan & akronim
│   ├── sitasi-dan-etika.md           # Aturan sitasi, parafrase, & integritas
│   └── typography-pagination-qa.md   # Panduan XML .docx, margin, & QA halaman
└── scripts/                          # Alat bantu eksekusi & validasi
    ├── docx_helpers.py               # Helper aman untuk python-docx
    ├── openalex.py                   # Cek referensi & format APA/IEEE
    ├── periksa.py                    # Linter EYD V, KBBI, & pola AI
    ├── qa_audit.sh                   # Audit menyeluruh hasil ekspor PDF
    ├── run_python.sh                 # Auto-bootstrap venv (python-docx & Pillow)
    └── scan_pedoman.py               # Ekstrak aturan format dari PDF pedoman
```

---

## Cara Pakai Skrip Secara Mandiri

Selain dipanggil otomatis oleh AI agent, semua skrip di `scripts/` juga bisa dijalankan langsung dari terminal:

```bash
# 1. Cek kaidah EYD V, kata baku, & pola AI pada naskah (.docx / .md / .txt)
bash scripts/run_python.sh scripts/periksa.py naskah.docx

# 2. Verifikasi DOI & buat sitasi format APA / IEEE
bash scripts/run_python.sh scripts/openalex.py rujukan 10.1109/5.771073 --gaya ieee

# 3. Ekstrak ringkasan aturan dari PDF pedoman kampus lain
bash scripts/run_python.sh scripts/scan_pedoman.py pedoman_kampus.pdf

# 4. Audit menyeluruh hasil .docx -> PDF
bash scripts/qa_audit.sh naskah.docx
```

### Dependensi

- **Wajib untuk skrip Python:** Python 3. Saat dijalankan lewat `scripts/run_python.sh`, skrip akan otomatis membuat *virtualenv* di `~/.cache/dwi-menulis-venv` serta memasang `python-docx` dan `Pillow`.
- **Opsional (khusus `scripts/qa_audit.sh`):**
  - `wordcraft-cli` (konversi `.docx` ke PDF dengan pembaruan *field*/TOC)
  - `poppler-utils` (`pdfinfo`, `pdffonts`, `pdftotext`)

---

## Berkontribusi

Teman-teman sangat dipersilakan untuk ikut mengembangkan skill ini lewat **Issues** maupun **Pull Request**, misalnya:

- Menambah daftar kata baku, singkatan, atau pola kalimat AI baru di `references/` dan `scripts/periksa.py`.
- Menambahkan ringkasan pedoman penulisan kampus/prodi lain (bisa diawali dengan menjalankan `scripts/scan_pedoman.py <pedoman.pdf>` lalu dirapikan ke `references/pedoman-<kampus>.md`).
- Menyempurnakan helper `python-docx` atau aturan audit di `scripts/qa_audit.sh`.
- Menambahkan contoh *before–after* dari bidang keilmuan lain di `references/contoh-sebelum-sesudah.md`.
