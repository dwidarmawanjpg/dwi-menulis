# QA Tipografi dan Paginasi

## 1. Normalisasi Dokumen yang Dapat Diedit

Modifikasi `.docx` yang sudah ada dan pertahankan isinya. Terapkan font yang disetujui ke seluruh style paragraf dan setiap run individual, termasuk sel tabel, header, footer, daftar (list), serta entri daftar isi yang dihasilkan. Hapus binding `asciiTheme`, `hAnsiTheme`, `eastAsiaTheme`, dan `cstheme` dari `w:rFonts` bila ada; atur secara eksplisit `ascii`, `hAnsi`, `eastAsia`, dan `cs` ke keluarga font target. Atur ukuran run secara eksplisit karena pemformatan tema bawaan dapat bertahan meskipun font di level style sudah diubah.

Gunakan `Heading 1` hanya untuk bab dan bagian utama; gunakan `Heading 2` untuk subbab bernomor. Aktifkan `page_break_before=True` pada paragraf judul bab, bukan menyisipkan paragraf page-break terpisah: paragraf pemisah yang kosong bisa meluber menjadi halaman kosong bernomor. Jaga agar judul tetap menyatu dengan paragraf berikutnya (`keep_with_next`), tetapi jangan merantai setiap paragraf isi dengan `keep_with_next`.

Atur lebar tabel berdasarkan kebutuhan konten dan perbarui baik lebar kolom maupun lebar sel. Jaga total lebar tabel tetap berada dalam batas lebar halaman dikurangi margin. Ulangi baris header menggunakan `w:tblHeader` dan cegah baris terbelah dengan `w:cantSplit` selama baris tersebut masih muat dalam satu halaman. Jangan mengecilkan ukuran font tabel semata-mata untuk mempertahankan jumlah halaman sebelumnya.

*(Untuk mempercepat langkah ini, gunakan fungsi `normalize_document_fonts`, `prevent_table_split`, dan `reset_centered_paragraph_indents` di [docx_helpers.py](../scripts/docx_helpers.py).)*

## 2. Render dan Periksa Output Aktual

```bash
wordcraft-cli convert document.docx output/document.pdf --update-fields --strict
pdffonts output/document.pdf
pdftotext -layout output/document.pdf scratch/document.txt
wordcraft-cli render document.docx scratch/cover.png --page 1 --strict
```

Atau jalankan skrip audit gabungan:

```bash
bash scripts/qa_audit.sh document.docx /tmp/qa_audit
```

Periksa `pdffonts` untuk mendeteksi keluarga font yang tidak diharapkan, bukan awalan subset: beberapa subset Times New Roman bukan berarti beberapa keluarga font yang berbeda. Pastikan setiap run teks juga menggunakan keluarga dan ukuran font yang diminta di dalam DOCX. Rasterisasi dan periksa secara visual setidaknya halaman sampul, satu halaman bab/isi, dan satu halaman tabel yang padat. Periksa gambar penuh sebelum melakukan zoom; pemotongan (crop) dengan batas perkiraan dapat menyembunyikan garis batas atau nama.

Pisahkan teks hasil ekstraksi berdasarkan karakter *form-feed* (`\x0c`) dan periksa isi per halaman. Tandai halaman yang hanya berisi nomor halaman, judul yatim (*orphaned headings*), halaman lanjutan yang terlalu pendek secara tidak proporsional, dan tabel yang meluber. Perbaiki properti spasi dan pemisah halaman tanpa mengecilkan tipografi yang sudah disetujui. Bab penutup yang sedikit isinya bukan otomatis merupakan cacat halaman kosong.

## 3. Selesaikan Daftar Isi dan Pemeriksaan Regresi

Utamakan indeks daftar isi Word/WordCraft yang diperbarui hingga level outline 2. Gunakan `wordcraft-cli convert document.docx output/document.pdf --update-fields --strict` untuk me-refresh field yang tidak terkunci sebelum mengekspor PDF, atau perbarui dan simpan TOC langsung di dalam `.docx` melalui:

```bash
wordcraft-cli run --file document.docx --cmd 'references.updateToc' --cmd 'references.updateFields' --save document.docx --save output/document.pdf
```

*(Gunakan `references.toc` terlebih dahulu jika belum ada field daftar isi.)* Perhatikan bahwa `--strict` akan keluar dengan kode 3 dan mencetak baris diagnostik JSON ke `stderr` apabila ada karakter/glyph yang tidak bisa digambar atau gambar yang hilang/gagal didekode.

Setelah menyimpan, periksa struktur dokumen dengan `wordcraft-cli inspect document.docx` dan `wordcraft-cli info document.docx`, lalu cocokkan entri daftar isi akhir terhadap label halaman aktual pada PDF hasil render. Jika menggunakan daftar isi statis sebagai cadangan eksplisit, ambil nomor halaman dari PDF hasil render dengan mengecualikan halaman daftar isi dari pencocokan judul, render ulang, dan periksa kembali setiap entri; daftar isi statis wajib dibuat ulang setelah ada suntingan berikutnya.

Pisahkan sampul, halaman awal, dan isi utama dengan batas section (*section boundaries*). Matikan tautan footer (*unlink footers*) sebelum mengatur `w:pgNumType`: `lowerRoman` dimulai dari 1 untuk halaman awal, `decimal` dimulai dari 1 untuk BAB I, dan tanpa reset untuk lampiran landscape berikutnya. Hitung jumlah halaman fisik PDF secara terpisah dari label halaman tercetak.

Untuk lampiran lebar, atur orientasi landscape sekaligus tukar dimensi lebar/tinggi halaman pada section tersebut, lalu ukur gambar agar muat dalam lebar pakai **DAN** tinggi pakai sambil mempertahankan rasio aspeknya. Sisakan ruang vertikal untuk judul, caption, catatan kaki/disclaimer, dan footer sebelum memilih ukuran gambar; menyesuaikan lebar saja masih bisa menciptakan halaman luapan bernomor. Hapus `w:pgNumType/@w:start` yang diwariskan pada section lampiran agar penomoran berlanjut, bukan mengulang dari awal. Atur paragraf gambar ke spasi tunggal dan periksa caption serta gambar secara bersamaan; spasi 1.5 yang diwariskan atau paragraf penjelas yang berlebihan dapat membuat lampiran meluber ke halaman tambahan yang hampir kosong. Pertahankan disclaimer penting di bagian lain saat menghapus prosa lampiran yang berlebihan.

Pertahankan tabel pendek agar tetap utuh dalam satu halaman hanya jika memang muat satu halaman: rantai `keep_with_next` di semua baris kecuali baris terakhir, dan jaga agar caption tetap menyatu dengan baris pertama. Ulangi header untuk tabel yang lebih panjang dan cegah baris tunggal terbelah. Jangan memaksa tabel berukuran besar menjadi rantai yang tidak bisa terputus, karena hal itu akan menghasilkan celah besar atau luapan halaman.

Setelah render final, verifikasi seluruh nama anggota dan NIM terhadap daftar kelas yang diperiksa, bukan nama panggilan atau daftar tim lomba lama. Pastikan paragraf sumber utama tetap ada dan isi teks/tabel asli tidak ikut berubah secara tidak sengaja selama revisi yang hanya bertujuan merapikan format. Nyatakan batasan cakupan pemeriksaan visual alih-alih mengklaim setiap halaman telah ditinjau.

### Mempertahankan Gambar dan Batas Section Saat Edit Teks

Jangan pernah menetapkan `run.text = run.text.replace(...)` ke setiap run: bahkan penugasan tanpa perubahan (*no-op*) akan mengganti turunan run dan menghapus gambar. Batasi penggantian hanya pada run yang mengandung teks target dan pertahankan run yang berisi gambar (gunakan `replace_text_preserve_drawings` dan `count_drawings` di `scripts/docx_helpers.py`). Sebelum dan sesudah revisi, bandingkan jumlah gambar (*drawing count*), relasi gambar, isi paragraf tubuh, dan isi tabel; ekstraksi teks tidak dapat mendeteksi gambar yang hilang. Saat menghapus paragraf, pertahankan atau pindahkan `w:pPr/w:sectPr` terlebih dahulu: menghapusnya dapat menggabungkan halaman tubuh portrait ke lampiran landscape, mengubah margin, dan mereset penomoran. Render ulang dan verifikasi jumlah section, ukuran halaman, label halaman, serta keberadaan gambar setelah setiap edit struktural.

### Mengedit DOCX Hasil Round-Trip

Ketika `python-docx` memunculkan error enum alignment pada nilai OOXML seperti `w:jc="start"`, periksa atribut alignment XML secara langsung alih-alih melakukan iterasi melalui getter `.alignment`. Terapkan hanya perubahan alignment/indent yang dimaksud; pembacaan properti paragraf secara luas dapat gagal pada nilai valid yang dihasilkan oleh editor lain. Sebagai contoh, pilih paragraf rata tengah dengan `p._p.xpath('./w:pPr/w:jc[@w:val="center"]')`, lalu reset indentasinya (tersedia pada `reset_centered_paragraph_indents` di `scripts/docx_helpers.py`).

## 4. Pengiriman Hasil (Deliver)

Sediakan baik file `.docx` yang dapat diedit maupun `.pdf` hasil render, buka pratinjau PDF, dan identifikasi revisi saat ini dengan jelas. Simpan skrip kerja dan gambar raster perantara di luar folder hasil akhir (*deliverable folder*). Laporkan jumlah halaman akhir aktual dan hasil audit font; jumlah halaman yang lebih banyak dapat diterima apabila disebabkan oleh ukuran font yang disetujui, spasi baris, dan pemisahan bab/bagian utama.
