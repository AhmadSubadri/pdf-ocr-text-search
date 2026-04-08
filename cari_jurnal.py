"""
Cari Jurnal di PDF Screenshot (OCR-based)
==========================================
Script ini membaca PDF yang isinya gambar/screenshot,
lalu mencari nama jurnal menggunakan OCR.

Kebutuhan instalasi:
    pip install pymupdf pytesseract pillow
    sudo apt install tesseract-ocr tesseract-ocr-ind  (Linux)
    atau download dari: https://github.com/UB-Mannheim/tesseract/wiki (Windows)
"""

import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import sys

# =============================================
# KONFIGURASI — UBAH BAGIAN INI
# =============================================

PDF_PATH = "jurnalnya.pdf"          # Ganti dengan path PDF kamu
NAMA_JURNAL = "Demak Universal Journal of Islam and Sharia"     # Ganti dengan nama jurnal yang dicari

# (Opsional) Kalau di Windows dan tesseract tidak di PATH, uncomment baris ini:
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# =============================================


def ocr_pdf_cari_jurnal(pdf_path, nama_jurnal):
    print(f"📄 Membuka PDF: {pdf_path}")
    print(f"🔍 Mencari jurnal: '{nama_jurnal}'\n")

    doc = fitz.open(pdf_path)
    total_halaman = len(doc)
    print(f"   Total halaman: {total_halaman}\n")

    hasil_temuan = []
    nama_lower = nama_jurnal.lower()

    for i, page in enumerate(doc):
        print(f"⏳ Memproses halaman {i+1}/{total_halaman}...", end="\r")

        # Render halaman jadi gambar (300 DPI untuk hasil OCR lebih akurat)
        mat = fitz.Matrix(300 / 72, 300 / 72)
        pix = page.get_pixmap(matrix=mat)
        img = Image.open(io.BytesIO(pix.tobytes("png")))

        # OCR — gunakan bahasa Indonesia + Inggris
        teks = pytesseract.image_to_string(img, lang="ind+eng")

        # Cari nama jurnal (case-insensitive)
        if nama_lower in teks.lower():
            # Ambil baris-baris yang mengandung nama jurnal
            baris_cocok = [
                baris.strip()
                for baris in teks.splitlines()
                if nama_lower in baris.lower() and baris.strip()
            ]
            hasil_temuan.append({
                "halaman": i + 1,
                "baris": baris_cocok
            })

    print("\n" + "=" * 60)

    if hasil_temuan:
        print(f"✅ JURNAL DITEMUKAN di {len(hasil_temuan)} halaman!\n")
        for item in hasil_temuan:
            print(f"  📌 Halaman {item['halaman']}:")
            for baris in item['baris']:
                print(f"     → {baris}")
            print()
    else:
        print(f"❌ Jurnal '{nama_jurnal}' TIDAK ditemukan dalam PDF.")
        print("   Tips: Coba kata kunci yang lebih pendek atau singkatan judulnya.")

    print("=" * 60)
    return hasil_temuan


if __name__ == "__main__":
    # Bisa juga dijalankan dengan argumen:
    # python cari_jurnal.py "nama_file.pdf" "Nama Jurnal Saya"
    if len(sys.argv) == 3:
        PDF_PATH = sys.argv[1]
        NAMA_JURNAL = sys.argv[2]

    ocr_pdf_cari_jurnal(PDF_PATH, NAMA_JURNAL)