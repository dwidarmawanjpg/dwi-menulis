#!/usr/bin/env python3
"""Ekstraktor cepat aturan format dokumen dari berkas Pedoman Kampus / Instruksi Tugas.

Mendukung berkas .pdf (via pdftotext), .docx/.doc/.odt/.rtf (via wordcraft-cli text),
serta .txt/.md. Menghasilkan ringkasan aturan fisik (margin, font, ukuran, spasi,
indentasi alinea, format penomoran BAB/subbab, dan opsi cover) agar agent tidak
perlu menebak atau membaca manual puluhan halaman pedoman.

Pemakaian:
  python3 scripts/scan_pedoman.py <pedoman.pdf|pedoman.docx|pedoman.txt> [--json]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys


def extract_text(path: str) -> str:
    if not os.path.exists(path):
        print(f"[ERROR] Berkas tidak ditemukan: {path}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(path)[1].lower()
    if ext in (".txt", ".md"):
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()

    if ext == ".pdf" and shutil.which("pdftotext"):
        res = subprocess.run(
            ["pdftotext", "-f", "1", "-l", "50", "-layout", path, "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout

    if shutil.which("wordcraft-cli"):
        res = subprocess.run(
            ["wordcraft-cli", "text", path],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout

    with open(path, "rb") as f:
        return f.read().decode("latin1", errors="ignore")


def scan_rules(text: str, filename: str) -> dict:
    # 1. Institusi
    inst = None
    for pat in (
        r"(UNIVERSITAS\s+[A-Z][A-Z0-9\s]{4,55})",
        r"(INSTITUT\s+[A-Z][A-Z0-9\s]{4,55})",
        r"(POLITEKNIK\s+[A-Z][A-Z0-9\s]{4,55})",
        r"(SEKOLAH\s+TINGGI\s+[A-Z][A-Z0-9\s]{4,55})",
        r"(Universitas\s+[A-Za-z0-9\s]{4,55})",
    ):
        m = re.search(pat, text)
        if m:
            inst = m.group(1).splitlines()[0].strip()
            break

    # 2. Margin
    margins = {"top_cm": None, "bottom_cm": None, "left_cm": None, "right_cm": None, "note": "belum terdeteksi eksplisit"}
    if re.search(r"\b4\s*[-–,/]\s*4\s*[-–,/]\s*3\s*[-–,/]\s*3\b", text):
        margins = {"top_cm": 4.0, "left_cm": 4.0, "bottom_cm": 3.0, "right_cm": 3.0, "note": "pola 4-4-3-3"}
    elif re.search(r"\b4\s*[-–,/]\s*3\s*[-–,/]\s*4\s*[-–,/]\s*3\b", text):
        margins = {"top_cm": 4.0, "right_cm": 3.0, "bottom_cm": 3.0, "left_cm": 4.0, "note": "pola 4-3-4-3"}
    else:
        found_any = False
        for key, pat in (
            ("top_cm", r"(?:batas\s+|margin\s+)?(?:atas|top)\s*[:=]?\s*(\d+(?:[.,]\d+)?)\s*cm"),
            ("bottom_cm", r"(?:batas\s+|margin\s+)?(?:bawah|bottom)\s*[:=]?\s*(\d+(?:[.,]\d+)?)\s*cm"),
            ("left_cm", r"(?:batas\s+|margin\s+)?(?:kiri|left)\s*[:=]?\s*(\d+(?:[.,]\d+)?)\s*cm"),
            ("right_cm", r"(?:batas\s+|margin\s+)?(?:kanan|right)\s*[:=]?\s*(\d+(?:[.,]\d+)?)\s*cm"),
        ):
            m = re.search(pat, text, re.I)
            if m:
                margins[key] = float(m.group(1).replace(",", "."))
                found_any = True
        if found_any:
            margins["note"] = "terdeteksi dari teks pedoman"

    # 3. Font & Ukuran
    font_family = None
    for fam in ("Times New Roman", "Arial", "Calibri", "Book Antiqua", "Garamond", "Cambria"):
        if re.search(re.escape(fam), text, re.I):
            font_family = fam
            break

    font_size_pt = None
    m_sz = re.search(r"(?:ukuran\s*(?:huruf|font)?|font\s*size|size)\s*[:=]?\s*(1[012](?:[.,]5)?)\s*(?:pt|point)?", text, re.I)
    if not m_sz and font_family:
        m_sz = re.search(rf"{re.escape(font_family)}[^.\n]{{0,40}}?\b(1[012](?:[.,]5)?)\s*(?:pt|point)?\b", text, re.I)
    if m_sz:
        font_size_pt = float(m_sz.group(1).replace(",", "."))

    # 4. Spasi baris
    line_spacing = None
    if re.search(r"spasi[^.\n]{0,25}?\b(?:2(?:[.,]0)?|ganda|dua)\b", text, re.I):
        line_spacing = 2.0
    elif re.search(r"spasi[^.\n]{0,25}?\b(?:1[.,]5|satu\s+setengah)\b", text, re.I):
        line_spacing = 1.5
    elif re.search(r"spasi[^.\n]{0,25}?\b1[.,]15\b", text, re.I):
        line_spacing = 1.15
    elif re.search(r"spasi[^.\n]{0,25}?\b(?:1(?:[.,]0)?|tunggal|satu)\b", text, re.I):
        line_spacing = 1.0

    # 5. Indentasi alinea
    first_line_indent_cm = None
    m_ind = re.search(r"(?:indentasi|alinea|awal\s+paragraf|menjorok)[^.\n]{0,35}?(\d+(?:[.,]\d+)?)\s*cm", text, re.I)
    if m_ind:
        first_line_indent_cm = float(m_ind.group(1).replace(",", "."))

    # 6. Kertas & Penomoran Heading
    paper = "A4" if re.search(r"\bA4\b", text) else ("A5" if re.search(r"\bA5\b", text) else None)
    chapter_style = "BAB I (Romawi)" if re.search(r"\bBAB\s+[IVX]+\b", text) else (
        "BAB 1 (Arab)" if re.search(r"\bBAB\s+\d+\b", text) else None
    )
    subchapter_trailing_dot = True if re.search(r"\b1\.1\.\s+[A-Z]", text) else (
        False if re.search(r"\b1\.1\s+[A-Z]", text) else None
    )

    return {
        "source_file": os.path.basename(filename),
        "institution": inst,
        "paper": paper,
        "margins": margins,
        "font_family": font_family,
        "font_size_pt": font_size_pt,
        "line_spacing": line_spacing,
        "first_line_indent_cm": first_line_indent_cm,
        "chapter_style": chapter_style,
        "subchapter_trailing_dot": subchapter_trailing_dot,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Pindai aturan format fisik dari berkas pedoman.")
    parser.add_argument("input", help="Path ke berkas pedoman (.pdf, .docx, .txt, .md)")
    parser.add_argument("--json", action="store_true", help="Cetak hasil dalam format JSON")
    args = parser.parse_args()

    text = extract_text(args.input)
    rules = scan_rules(text, args.input)

    if args.json:
        print(json.dumps(rules, indent=2, ensure_ascii=False))
        return

    print(f"=== Hasil Pindai Pedoman: {rules['source_file']} ===")
    print(f"Institusi        : {rules['institution'] or '(tidak terdeteksi)'}")
    print(f"Ukuran Kertas    : {rules['paper'] or '(cek manual, default A4)'}")
    m = rules["margins"]
    print(
        f"Margin (cm)      : Atas={m['top_cm']}, Bawah={m['bottom_cm']}, "
        f"Kiri={m['left_cm']}, Kanan={m['right_cm']} ({m['note']})"
    )
    print(f"Font             : {rules['font_family'] or '(cek manual)'} {rules['font_size_pt'] or ''} pt")
    print(f"Spasi Baris      : {rules['line_spacing'] or '(cek manual)'}")
    print(f"Indentasi Alinea : {rules['first_line_indent_cm'] or '(cek manual)'} cm")
    print(f"Format Bab       : {rules['chapter_style'] or '(cek manual)'}")
    if rules["subchapter_trailing_dot"] is not None:
        dot_info = "1.1. (pakai titik akhir)" if rules["subchapter_trailing_dot"] else "1.1 (tanpa titik akhir)"
        print(f"Format Subbab    : {dot_info}")
    print("\nCatatan: Konfirmasi pasal tata ketik di teks pedoman bila ada nilai '(cek manual)'.")


if __name__ == "__main__":
    main()
