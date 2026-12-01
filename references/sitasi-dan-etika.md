# Sitasi, Gaya Rujukan, dan Etika Naskah Ilmiah

## 1. Aturan Keras Integritas Sumber & Data

1. **Rujukan wajib terlacak:** Rujukan hanya boleh masuk naskah bila keberadaannya sudah dicek (via `scripts/openalex.py` dan/atau pencarian web) dan isinya memang mendukung klaim kalimat yang mengutipnya.
2. **Jangan pernah mengarang daftar pustaka dari ingatan:** Judul, penulis, tahun, volume, nomor halaman, pasal peraturan, dan DOI diambil dari metadata terverifikasi, bukan ditebak.
3. **Gunakan penanda baku bila belum ada sumber/data:**
   - `[PERLU DATA: …]` bila angka, hasil uji, nomor etik, atau rincian lapangan belum diberikan pengguna.
   - `[PERLU RUJUKAN: …]` bila klaim membutuhkan sitasi yang belum terverifikasi.
4. **Jangan mengubah angka atau memindah sitasi saat menyunting:** Saat menyunting draf pengguna, angka, hasil, nama, dan posisi sitasi dipertahankan apa adanya. Bila ada angka/tahun/DOI yang tampak janggal, tanyakan kepada pengguna.
5. **Kekuatan klaim sebanding dengan bukti:**
   - `menunjukkan` atau `mengindikasikan` tidak sama dengan `membuktikan`.
   - Korelasi ditulis sebagai hubungan, bukan sebab-akibat.
   - Kata `signifikan` dalam naskah kuantitatif hanya dipakai dalam arti statistik beserta nilai ujinya (misal *p* < 0,05), tanpa diperkuat menjadi `sangat signifikan`.

## 2. Alur Verifikasi Ganda (OpenAlex + Pencarian Web)

1. **Cek metadata & DOI via `openalex.py`:**
   - Satu rujukan: `python3 scripts/openalex.py cek "Judul" --penulis "…" --tahun …`
   - Seluruh daftar pustaka (satu baris per entri): `python3 scripts/openalex.py daftar pustaka.txt`
   - Format siap tempel dari DOI: `python3 scripts/openalex.py rujukan 10.xxxx/xxx --gaya apa|ieee|bib`
2. **Silang-cek via Pencarian Web:**
   - Banyak jurnal Indonesia (Garuda/SINTA/OJS lokal), buku teks, skripsi terdahulu, dan peraturan perundang-undangan belum memiliki DOI atau belum terindeks di OpenAlex.
   - Jika tidak ditemukan di OpenAlex, cari di web (laman OJS jurnal, Garuda, Google Scholar, atau JDIH untuk regulasi). Sebaliknya, jika ditemukan via pencarian web dan memiliki DOI, validasi metadatanya dengan `openalex.py doi <DOI>`.
   - Bila tidak ditemukan di keduanya, jangan mengarang—tandai `[PERLU RUJUKAN: …]`.

## 3. Gaya Sitasi yang Lazim di Indonesia

Ikuti pedoman dosen, kampus, atau jurnal sasaran terlebih dahulu. Jika tidak ditentukan, pilih sesuai bidang:

| Gaya | Bidang yang Lazim | Dalam Teks | Contoh Daftar Pustaka (Format) |
| --- | --- | --- | --- |
| **APA 7** | Sosial, pendidikan, ekonomi, psikologi, umum | (Santoso, 2021) atau Santoso (2021) | Santoso, B. (2021). Judul artikel. *Nama Jurnal*, *12*(2), 45–60. https://doi.org/… |
| **IEEE** | Teknik, informatika, elektro | [1], [2]–[4] | [1] B. Santoso, "Judul artikel," *Nama Jurnal*, vol. 12, no. 2, hlm. 45–60, 2021. |
| **Vancouver** | Kedokteran, keperawatan, kesehatan | Superskrip ¹ atau (1) | 1. Santoso B. Judul artikel. Nama Jurnal. 2021;12(2):45–60. |
| **Catatan Kaki / Hukum** | Ilmu hukum, sejarah, filsafat, humaniora | Catatan kaki bernomor¹ | Buku/jurnal sesuai pedoman fakultas; regulasi ditulis lengkap: *Undang-Undang Nomor … Tahun … tentang … (Lembaran Negara RI Tahun … Nomor …)*. |

Catatan bahasa Indonesia: gunakan `dkk.` untuk *et al.* (tiga penulis atau lebih pada APA 7 dalam teks Indonesia) dan `hlm.` untuk halaman, kecuali pedoman sasaran mewajibkan bentuk Inggris.

## 4. Cara Menyitir di Dalam Kalimat & Kutipan Langsung

- **Subjek vs akhir kalimat:** Jadikan penulis sebagai subjek bila membahas temuan/metode spesifiknya (*"Wibowo dkk. (2022) mengukur…"*); letakkan di akhir kalimat bila menyatakan fakta yang didukung beberapa sumber.
- **Variasikan verba pelapor:** Gunakan verba yang presisi (*mengukur, menemukan, mengusulkan, membandingkan, membantah, memperluas, merangkum*) agar tidak monoton memakai *"mengatakan"* atau *"menyatakan"*.
- **Hindari pleonasme rujukan:** Jangan menulis *"Menurut X mengatakan bahwa…"*. Pilih salah satu: *"Menurut X (2021), …"* atau *"X (2021) menyatakan bahwa…"*.
- **Sintesis per tema, bukan daftar sumber:** Kelompokkan beberapa sumber yang membahas temuan serupa dalam satu alur argumen (lihat contoh tinjauan pustaka di `references/contoh-sebelum-sesudah.md`).
- **Kutipan langsung:**
  - Kurang dari 4 baris (< 40 kata): menyatu dalam paragraf dengan tanda petik dua (`"..."`) beserta nomor halaman/pasal.
  - Empat baris atau lebih (≥ 40 kata): ditulis sebagai paragraf blok menjorok ke dalam (*block quote*), tanpa tanda petik, spasi 1.0.
  - Kutipan langsung, transkrip informan, bunyi pasal, dan ejaan arsip lama **tidak boleh disunting**; tambahkan `[*sic*]` bila ada salah ketik pada sumber asli.

## 5. Templat Pernyataan Penggunaan AI (Bila Diminta Kampus / Jurnal)

Jika naskah akan dikirim ke jurnal atau tugas akhir yang mewajibkan deklarasi penggunaan alat bantu AI, sesuaikan salah satu templat berikut:

- **Jurnal Nasional (SINTA) / Kampus Indonesia:**
  > Dalam penyusunan naskah ini, penulis menggunakan [NAMA ALAT] untuk membantu [penyuntingan bahasa dan pemeriksaan ejaan / penataan struktur draf]. Seluruh data, analisis, rujukan, dan isi ilmiah telah diperiksa oleh penulis, dan penulis bertanggung jawab penuh atas keseluruhan isi naskah.

- **Elsevier (*Declaration of generative AI and AI-assisted technologies in the writing process*):**
  > During the preparation of this work the author(s) used [TOOL NAME] in order to [PURPOSE, e.g., improve the readability and language of the manuscript]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the publication.

- **IEEE (*Acknowledgment*):**
  > The authors used [TOOL NAME] to [TASK] in [SECTION]. All AI-assisted text was reviewed and revised by the authors, who take full responsibility for the content.
