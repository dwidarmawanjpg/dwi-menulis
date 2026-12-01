# Pedoman Penulisan Karya Ilmiah Undiksha (Edisi 2016)

> **Sumber:** *Pedoman Penulisan Karya Ilmiah untuk Program Diploma, Sarjana, dan Pascasarjana*, Universitas Pendidikan Ganesha (Undiksha), Singaraja, 2016.  
> **Berkas Sumber:** `Pedoman-Penulisan-Karya-Ilmiah-Undiksha.pdf` (141 hlm., sudah diekstrak ke ringkasan ini).  
> **Catatan Edisi:** Edisi 2016 masih sangat relevan sebagai acuan dasar tugas kuliah dan draf proposal, tetapi untuk sidang/skripsi resmi tetap verifikasi apakah prodi/fakultas menerbitkan revisi terbaru.

---

## Hierarki Prioritas & Matriks Pemakaian

Urutan prioritas saat menyusun dokumen akademik Undiksha:
1. **Instruksi dosen / template resmi mata kuliah** (paling tinggi; misal dosen meminta IEEE, APA 7th, atau spasi 1,5).
2. **Panduan khusus Prodi S1 Sistem Informasi** (`BUKU_PANDUAN_SKRIPSI_DAN_KARYA_AKHIR_SI.md`, bila menyangkut prosedur/luaran skripsi SI).
3. **Pedoman Penulisan Karya Ilmiah Undiksha 2016** (dokumen ini).
4. **Fallback default `dwi-menulis`** (jika pedoman tidak mengatur detail tertentu).

| Jenis Dokumen | Bagian Pedoman yang Dipakai | Penyesuaian Praktis |
| :--- | :--- | :--- |
| **Tugas Singkat / LKM / Analisis Kasus** | Bab 7.5–7.6 (sitasi & rujukan bila ada), Bab 7.8 (bahasa baku), Bab 8 (anti-plagiat). | Tidak perlu cover, margin 4-3-3-3, atau spasi 2; tetap gunakan Mode A (`dwi-menulis`). |
| **Makalah / Laporan Kuliah Formal** | **Bab VII** (font TNR 12, penomoran bab/subbab, tabel & gambar, sitasi, daftar rujukan, larangan *orphan heading*), **Bab VIII**. | Margin boleh 2,5 cm merata atau 4-3-3-3 (pilih `skripsi-3343` bila dijilid); spasi isi 1,5 (kecuali dosen minta 2 spasi); tidak perlu lembar pengesahan/abstrak. |
| **Proposal Penelitian (Metlit / Sempro)** | **Bab III** (komponen proposal), **Bab IV–VI** (sesuai jenis riset), **Bab VII** (penuh), **Bab VIII**, **Lampiran Sampul**. | Ikuti margin 4-3-3-3 (`skripsi-3343`), spasi 2 (atau 1,5 jika dosen Metlit meminta), serta struktur Bab I–III + Daftar Rujukan + Lampiran. |
| **Tugas Akhir / Skripsi** | **Seluruh Bab III–VIII** + **Lampiran 01–17**. | Ikuti penuh kecuali ada revisi resmi terbaru dari FTK / Prodi S1 SI. |

---

## 1. Ukuran Kertas, Margin, Font, & Paragraf (Bab 7.1 & 7.7)

- **Kertas:** HVS putih **A4** (`21 × 29,7 cm`), minimal 70 gram.
- **Margin (Bidang Pengetikan):** Kiri **4 cm**, Atas **3 cm**, Kanan **3 cm**, Bawah **3 cm** → cocok dengan preset `apply_margin_preset(doc, "skripsi-3343")` di `scripts/docx_helpers.py`.
- **Huruf:** **Times New Roman**, ukuran **12 pt** (hitam pekat).
- **Paragraf:** Pengetikan dimulai dari margin kiri; **alinea baru menjorok 1 tab** ke dalam dari margin kiri.

---

## 2. Aturan Jarak Spasi (Bab 7.2)

- **4 spasi:**
  - Jarak penulisan awal setiap bab baru (`BAB I`, `BAB II`, dst.) dari batas atas bidang pengetikan.
  - Jarak judul bab dengan teks di bawahnya.
- **3 spasi:**
  - Jarak akhir subbab / sub-subbab dengan judul subbab / sub-subbab baru berikutnya.
  - Jarak teks sebelum tabel.
- **2 spasi:**
  - Jarak antarbaris isi naskah.
  - Jarak antaralinea.
  - Jarak antara subjudul / sub-subjudul dengan baris teks berikutnya.
  - *(Catatan adaptasi: untuk makalah/tugas harian semester 5, spasi 1,5 sering dipilih dosen; gunakan 2 spasi bila mengikuti pedoman skripsi secara penuh.)*
- **1,5 spasi:**
  - Jarak antar-entri buku/sumber dalam **Daftar Rujukan**.
- **1 spasi (tunggal):**
  - Jarak antarbaris dan antaralinea pada **Abstrak**.
  - Baris dalam satu entri Daftar Rujukan yang lebih dari 1 baris.
  - Judul tabel, judul matriks, atau judul gambar yang lebih dari 1 baris.
  - Isi tabel serta keterangan rumus, tabel, matriks, dan gambar.
  - **Kutipan langsung panjang** (> 4 baris).

---

## 3. Penomoran Halaman, Bab, & Subbab (Bab 7.3)

- **Nomor Bab:** Angka **Romawi besar** (`BAB I`, `BAB II`, dst.).
- **Nomor Halaman Bagian Awal** (sebelum BAB I: halaman judul, persetujuan, kata pengantar, daftar isi, daftar tabel/gambar): Angka **Romawi kecil** (`i, ii, iii`, mulai dari halaman judul).
- **Nomor Halaman Bagian Inti & Akhir** (BAB I sampai daftar rujukan & lampiran): Angka **Arab** (`1, 2, 3`, dimulai ulang dari `1` di BAB I).
- **Nomor Subbab:**
  - Angka Arab bertingkat **tanpa titik di digit terakhir**: `2.1`, `2.1.1`, `2.1.1.1`.
  - Boleh dikombinasikan dengan huruf untuk rincian bawah seperti `(a)`, `(b)`, asalkan **konsisten** di seluruh dokumen.

---

## 4. Penyajian Tabel & Gambar (Bab 7.4)

### Tabel (Bab 7.4.1)
- **Identitas & Posisi:** Nomor dan judul tabel diletakkan di **tengah atas tabel** (2 baris: baris 1 `Tabel <Bab>.<Urut>`, baris 2 judul dalam *Title Case* kecuali kata hubung; 1 spasi jika >1 baris).
- **Penomoran:** Reset per bab dengan angka Arab (mis. `Tabel 4.1` untuk tabel pertama di Bab IV).
- **Penempatan & Layout:**
  - Tabel ≤ ½ halaman diintegrasikan dengan teks; tabel > ½ halaman ditempatkan pada halaman tersendiri.
  - Jika tabel melintasi lebih dari 1 halaman, **ulangi baris kepala tabel** (`<w:tblHeader/>`).
  - Isi tabel **1 spasi**; gunakan singkatan baku `No.`, `%`, `f`; cantumkan unit data pada header kolom.
  - Catatan kaki tabel diletakkan di **kiri bawah tabel** (bukan footer halaman).

### Gambar (Bab 7.4.2)
- Mencakup grafik, chart, peta, sketsa, diagram, dan bagan.
- **Identitas & Posisi:** Nomor dan judul diletakkan di **tengah bawah gambar** (`Gambar 2.1` + judul *Title Case*).
- **Sumber Wajib:** Cantumkan di tengah bawah setelah judul, mis. `(Sumber: Wyrtki, 1996:139)` atau untuk buatan sendiri beri keterangan seperti `Hasil Pengamatan Sendiri` / `Olahan Penulis`.
- **Pengacuan:** Wajib disebut dalam teks **sebelum** gambar muncul dan dirujuk dengan nomornya (`Gambar 2.1`), **bukan** *"gambar di atas"* atau *"gambar di bawah"*.
- Gambar > ½ halaman ditempatkan pada halaman tersendiri.

---

## 5. Cara Merujuk Kutipan & Catatan Kaki (Bab 7.5)

- **Sistem Utama Undiksha:** **Rujuk nama (*author-date*) tanpa gelar**, format `(Nama, Tahun:Halaman)` **tanpa spasi setelah titik dua**, contoh: `(Nothofer, 1975:143)`.
- **Kutipan Langsung Pendek (≤ 4 baris):** Terpadu dalam paragraf di antara tanda petik ganda (`"..."`), wajib mencantumkan nomor halaman. Kutipan di dalam kutipan memakai petik tunggal (`'...'`).
- **Kutipan Langsung Panjang (> 4 baris):** Blok terpisah tanpa tanda petik, menjorok 5 ketukan dari margin kiri, **1 spasi**, wajib mencantumkan nomor halaman.
- **Kutipan Tidak Langsung (Parafrase):** Terpadu dalam teks tanpa tanda petik; nama penulis dapat di dalam kalimat `Sunarto (2010)` atau dalam kurung `(Sunarto, 2010)`; nomor halaman tidak wajib.
- **Kutipan Sekunder (keadaan darurat bila sumber asli tidak ditemukan):** `Kerlinger (dalam Ary, 1992:382)`.
- **Catatan Kaki (*Footnote*):** Digunakan bila disiplin/dosen mensyaratkan catatan kaki. Singkatan *ibid.*, *loc.cit.*, dan *op.cit.* ditulis **huruf kecil dan dicetak miring**.

---

## 6. Format Daftar Rujukan (Bab 7.6)

- **Sinkronisasi Wajib:** Hanya memuat sumber yang benar-benar dikutip dalam teks (dan semua yang dikutip wajib ada di Daftar Rujukan).
- **Format Fisik:** Baris kedua dst. menjorok **1 tab** (*hanging indent*), **1 spasi** dalam satu entri, **1,5 spasi** antar-entri.
- **5 Unsur Baku (Buku):** `Nama akhir, Nama awal/tengah. Tahun. *Judul (Title Case, miring)*. Kota: Penerbit.`
- **Variasi Penulis:**
  - **1 penulis, beberapa buku tahun sama:** tambahkan huruf `a`, `b` (`2015a`, `2015b`); **nama penulis ditulis ulang** (jangan diganti garis).
  - **2 penulis:** hanya nama penulis pertama yang dibalik (`Shadily, Hasan dan A.G. Pringgodigdo. 1986. ...`).
  - **> 2 penulis:** tulis penulis pertama diikuti `dkk.` (`Herusantoso, Suparman, dkk. 1987. ...`).
- **Variasi Jenis Sumber:**
  - **Buku dengan editor:** `Aminuddin (Ed). 1990. ...` atau `Letheridge, S. dan C.R. Cannon (Eds). 1980. ...`
  - **Artikel jurnal/majalah:** `Nama. Tahun. "Judul Artikel". *Nama Jurnal*, Volume X, Nomor Y (hlm. xx-xx).`
  - **Artikel internet:** `Nama. Tahun. "Judul Artikel". Tersedia pada <URL> (diakses tanggal ...).`
  - **Dokumen resmi/UU (tanpa pengarang/lembaga):** `*Undang-Undang Republik Indonesia No. 20 Tahun 2003 tentang Sistem Pendidikan Nasional*. Tahun. Kota: Penerbit.`
  - **Atas nama lembaga:** Nama lembaga di posisi pengarang (`Pusat Pembinaan dan Pengembangan Bahasa. 1988. ...`).
  - **Makalah seminar/lokakarya:** `Nama. Tahun. "Judul Makalah". Makalah disajikan dalam *Nama Kegiatan*. Lembaga Penyelenggara, Tempat dan Tanggal.`
  - **Skripsi/Tesis/Disertasi belum terbit:** Tambahkan keterangan `Skripsi (tidak diterbitkan). Jurusan/Prodi, Fakultas, Perguruan Tinggi.`

---

## 7. Bahasa Ilmiah & Larangan Layout (Bab 7.8)

- Menggunakan **Bahasa Indonesia Baku Tulis** sesuai EYD (selaraskan dengan EYD V), Tata Bahasa Baku Bahasa Indonesia (TBBI), dan KBBI terbaru.
- Kalimat efektif memenuhi tiga syarat: **ketepatan**, **kelugasan**, dan **kelengkapan**.
- **Tiga larangan layout (Bab 7.8.4):**
  1. Tidak menyisakan ruang kosong berlebihan di akhir halaman kecuali halaman akhir bab.
  2. Upayakan tabel tampil utuh dalam satu halaman.
  3. **Dilarang** meletakkan judul bab/subjudul sendirian di baris paling akhir halaman (*orphan heading* — wajib `keep_with_next=True`).

---

## 8. Sampul & Halaman Judul (Lampiran 01a–03b)

- **Judul:** Times New Roman **16 pt**, HURUF KAPITAL, **bold**, **1 spasi**, rata tengah.
- **Logo Undiksha:** Gunakan aset `assets/logo_undiksha.png`. Diameter logo di sampul **5 cm** (Lampiran 01a–01d; catatan: teks Bab 4.2.1.1 menyebut 3 cm, lembar logo khusus Lampiran 02 berdiameter **8 cm**).
- **Identitas & Institusi:** Times New Roman **12 pt**, HURUF KAPITAL, **bold**, **1,5 spasi**, urutan: `OLEH` → `NAMA LENGKAP` → `NIM ...` → `PROGRAM STUDI / JURUSAN` → `FAKULTAS` → `UNIVERSITAS PENDIDIKAN GANESHA` → `SINGARAJA` → `TAHUN`.

---

## 9. Sistematika Proposal & Tiga Jalur Penelitian (Bab III–VI)

### A. Komponen Proposal Umum (Bab III)
- **Bagian Awal:** Sampul, Halaman Judul (hlm. `i`), Lembar Persetujuan Pembimbing, Daftar Isi, Daftar Tabel, Daftar Gambar, Daftar Lampiran.
- **Bagian Inti (dapat disusun A–K atau format Bab I–III sesuai arahan dosen/prodi):**
  - Latar Belakang Masalah (kesenjangan *das sein* vs *das sollen*), Identifikasi Masalah (bentuk pernyataan, bukan pertanyaan), Pembatasan Masalah, Rumusan Masalah (kalimat tanya), Tujuan Penelitian (kalimat pernyataan sejajar rumusan), Manfaat Hasil Penelitian (teoretis & praktis).
  - Kajian Teori / Pustaka (utamakan sumber primer, prinsip kemutakhiran & relevansi).
  - Metode Penelitian: (1) Rancangan Penelitian, (2) Subjek/Populasi & Sampel, (3) Variabel & Definisi Operasional (4 unsur: konsep teoretis, indikator, instrumen, skala data), (4) Metode & Instrumen Pengumpulan Data (berbasis kisi-kisi, validasi ahli & uji coba), (5) Metode & Teknik Analisis Data.
  - Jadwal Waktu Penelitian (bentuk tabel), Daftar Rujukan, Lampiran.

### B. Ringkasan 3 Jalur Laporan / Skripsi (Bab IV–VI)
- **Penelitian Kuantitatif (Bab IV):**
  - BAB I Pendahuluan (1.1–1.6) → BAB II Kajian Teori (Deskripsi Teoretis, Penelitian Relevan, Kerangka Berpikir, Hipotesis) → BAB III Metode (Tempat/Waktu, Rancangan, Populasi/Sampel, Kontrol Validitas, Pengumpulan Data, Analisis Data, Hipotesis Statistik) → BAB IV Hasil & Pembahasan (Deskripsi Data, Uji Asumsi, Uji Hipotesis, Pembahasan, Implikasi) → BAB V Penutup (Rangkuman, Simpulan, Saran).
- **Penelitian Kualitatif (Bab V):**
  - BAB I Pendahuluan (1.1–1.6) → BAB II Kajian Pustaka (Penelitian Relevan, Landasan Teori, Model Penelitian) → BAB III Metode (Pendekatan & Jenis, Lokasi, Jenis & Sumber Data, Pengumpulan Data, Analisis Data, Pengecekan Keabsahan/Triangulasi) → BAB IV Hasil & Pembahasan (Hasil & Pembahasan, Implikasi) → BAB V Penutup (Rangkuman, Simpulan, Saran).
- **Penelitian Pengembangan / R&D (Bab VI — sering relevan untuk proyek Sistem Informasi):**
  - Terdiri atas **Bagian I** (kajian analitis 5 bab) dan **Bagian II** (produk yang dikembangkan, mis. perangkat lunak/sistem).
  - BAB I Pendahuluan (Latar Belakang, Identifikasi, Pembatasan, Rumusan, **Tujuan Pengembangan**, **Spesifikasi Produk yang Diharapkan**, **Pentingnya Pengembangan**, **Asumsi & Keterbatasan**, **Definisi Istilah**) → BAB II Kajian Pustaka (& Kerangka Berpikir/Hipotesis jika ada) → BAB III Metode (**Model Pengembangan**, **Prosedur Pengembangan**, **Uji Coba Produk**) → BAB IV Hasil & Pembahasan → BAB V Penutup.

---

## 10. Kode Etik, Orisinalitas, & Plagiarisme (Bab VIII)

- **Atribusi Bahan Pihak Lain:** Penggunaan instrumen, bagan, gambar, atau tabel wajib mencantumkan sumber dan keterangan apakah diambil utuh, sebagian, dimodifikasi, atau dikembangkan (serta izin tertulis bila memungkinkan).
- **8 Bentuk Plagiat yang Dilarang (Weber-Wulff):** (1) *Copy & paste*, (2) Penerjemahan tanpa sitasi, (3) Plagiat terselubung (ubah sedikit kata tanpa ubah struktur), (4) *Shake & paste collections*, (5) *Clause quilts* (*mosaic plagiarism*), (6) Plagiat struktural, (7) *Pawn sacrifice* (hanya menyitir sebagian kecil padahal mengambil banyak), (8) *Cut & slide*.
- **Dasar Sanksi:** Permendiknas No. 17 Tahun 2010 Pasal 12 (dari teguran, pembatalan nilai mata kuliah, hingga pemberhentian atau pembatalan ijazah).
