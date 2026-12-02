#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <input.docx> [output_dir]" >&2
  exit 1
fi

INPUT_DOCX="$1"
OUT_DIR="${2:-/tmp/qa_audit}"
BASENAME="$(basename "${INPUT_DOCX%.*}")"
OUT_PDF="${OUT_DIR}/${BASENAME}.pdf"
OUT_TXT="${OUT_DIR}/${BASENAME}.txt"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Pastikan ukuran kertas fallback di WordCraft selalu A4
export WORDCRAFT_REGION="${WORDCRAFT_REGION:-id-ID}"

mkdir -p "$OUT_DIR"

echo "=== 1. WordCraft Strict PDF Conversion (with field/TOC update) ==="
wordcraft-cli convert "$INPUT_DOCX" "$OUT_PDF" --update-fields --strict

echo ""
echo "=== 2. WordCraft Document Info ==="
wordcraft-cli info "$INPUT_DOCX"

echo ""
echo "=== 3. PDF Page & Size Info ==="
pdfinfo "$OUT_PDF" | grep -E "^(Pages:|Page size:)" || true

echo ""
echo "=== 4. PDF Font Audit (pdffonts) ==="
FONT_OUT="$(pdffonts "$OUT_PDF")"
echo "$FONT_OUT"
if echo "$FONT_OUT" | grep -Eq "Calibri|ArialMT|Aptos"; then
  echo "[WARN] Terdeteksi font Calibri/Arial/Aptos di PDF! Pastikan memang diminta pedoman atau jalankan normalize_document_fonts()."
fi

echo ""
echo "=== 5. Page-by-Page Text Density, Blank Page, & Placeholder Gate ==="
pdftotext -layout "$OUT_PDF" "$OUT_TXT"
python3 - "$INPUT_DOCX" "$OUT_TXT" <<'PY'
import re
import sys
import zipfile
from pathlib import Path

docx_path = Path(sys.argv[1])
text = Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace")
pages = text.split("\x0c")
if pages and not pages[-1].strip():
    pages.pop()

for idx, page in enumerate(pages, start=1):
    lines = [line.strip() for line in page.splitlines() if line.strip()]
    # Abaikan baris yang hanya berisi nomor halaman (Arab/Romawi) saat menghitung isi halaman
    content_lines = [
        ln for ln in lines
        if not re.fullmatch(r"(?:\d+|[ivxlcdmIVXLCDM]+)", ln)
    ]
    word_count = sum(len(line.split()) for line in content_lines)
    if word_count == 0:
        flag = " [BLANK PAGE DEFECT!]"
    elif word_count < 25:
        flag = " [LOW CONTENT / CHECK ORPHAN]"
    else:
        flag = ""
    preview = content_lines[0][:60] if content_lines else "(halaman kosong / nomor saja)"
    print(f"Page {idx:2d}: {word_count:4d} words | {len(content_lines):2d} lines | {preview}{flag}")

# Cek penanda yang belum diselesaikan & em-dash
placeholders = re.findall(r"\[PERLU (?:DATA|RUJUKAN):[^\]]*\]|\{\{[^}]+\}\}", text)
if placeholders:
    print(f"\n[WARN] Penanda belum terisi ({len(placeholders)}): {placeholders[:5]}")

em_dashes = text.count("—")
if em_dashes:
    print(f"[WARN] Ditemukan {em_dashes} karakter em-dash (—) di teks PDF; ganti dengan koma/titik/kalimat langsung.")

# Statistik tulisan & kepadatan tanda kurung non-sitasi
total_words = len(text.split())
sentences = [s.strip() for s in re.split(r"[.!?]+(?:\s+|$)", text) if len(s.split()) >= 3]
avg_wps = (sum(len(s.split()) for s in sentences) / len(sentences)) if sentences else 0.0
non_cit_parens = [
    m.group(1).strip()
    for m in re.finditer(r"\(([^()\n]{4,})\)", text)
    if not re.search(r"\b(?:19|20)\d{2}[a-z]?\b", m.group(1))
    and not re.match(r"^(?:[pntrFMz]|SD|SE|CI|OR)\s*[<>=≤≥±]|^(?:lihat\s+)?(?:tabel|gambar|bagan|grafik|lampiran|bab|pasal|rumus)\b", m.group(1).strip(), re.I)
    and not (re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9./-]{0,14}", m.group(1).strip()) and sum(c.isupper() or c.isdigit() for c in m.group(1)) >= 2)
]
parens_per_500 = (len(non_cit_parens) * 500 / total_words) if total_words else 0.0
print(f"\n[INFO] Statistik teks: {total_words} kata, rata-rata {avg_wps:.1f} kata/kalimat, {len(non_cit_parens)} kurung non-sitasi ({parens_per_500:.1f} per 500 kata).")
if parens_per_500 > 4.0 and len(non_cit_parens) >= 3:
    print(f"[WARN] Kepadatan kurung non-sitasi tinggi ({len(non_cit_parens)} buah); periksa temuan AI-20 dan lebur kurung penjelas ke kalimat.")

# Cek keberadaan gambar & OMML equation di DOCX
if docx_path.suffix.lower() == ".docx" and docx_path.is_file():
    with zipfile.ZipFile(docx_path, "r") as z:
        xml_parts = [
            z.read(n).decode("utf-8", errors="ignore")
            for n in z.namelist()
            if n.startswith("word/") and n.endswith(".xml")
        ]
    joined = "\n".join(xml_parts)
    drawings = len(re.findall(r"<w:(?:drawing|pict)\b", joined))
    equations = len(re.findall(r"<m:oMath\b", joined))
    print(f"\n[INFO] Elemen DOCX terdeteksi: {drawings} gambar/logo, {equations} rumus OMML (<m:oMath>).")
PY

echo ""
echo "=== 6. Audit Kaidah EYD V, KBBI, & Pola AI (periksa.py) ==="
python3 "${SCRIPT_DIR}/periksa.py" "$INPUT_DOCX" || true

echo ""
echo "Audit selesai. Output PDF: $OUT_PDF"
