# 📄 PDF OCR Text Search

Script Python untuk mencari teks di dalam PDF berbasis gambar (scan/screenshot) menggunakan OCR (Tesseract).

⚠️ Tool ini **tidak hanya untuk jurnal**, tapi bisa digunakan untuk mencari teks apapun di PDF yang tidak bisa di-copy.

---

## 🚀 Fitur

- 🔍 Mencari teks dalam PDF berbasis gambar
- 🧠 Menggunakan OCR (Tesseract)
- 🌐 Support bahasa Indonesia + Inggris
- 📑 Menampilkan hasil beserta nomor halaman
- ⚡ Bisa dijalankan via CLI

---

## 🛠️ Cara Pakai

### 1. Install dulu dependensinya:

```bash
pip install pymupdf pytesseract pillow
```

Dan install Tesseract OCR-nya:

- **Linux / Ubuntu:**

```bash
sudo apt install tesseract-ocr tesseract-ocr-ind
```

- **Windows:**
  Download installer dari sini:
  https://github.com/UB-Mannheim/tesseract/wiki

Lalu **uncomment baris `tesseract_cmd` di script**.

---

### 2. Edit 2 baris di bagian KONFIGURASI:

```python
PDF_PATH = "daftar_jurnal.pdf"       # path ke file PDF kamu
NAMA_JURNAL = "Jurnal Teknik Sipil"  # teks yang mau dicari
```

---

### 3. Jalankan:

```bash
python cari_jurnal.py
```

Atau langsung dari terminal:

```bash
python cari_jurnal.py "daftar_jurnal.pdf" "Nama Jurnal Saya"
```

---

## 💡 Tips

- Kalau tidak ketemu:
  - Coba kata kunci yang lebih pendek
  - Gunakan bagian unik dari teks

- OCR kadang menghasilkan typo kecil, jadi pencarian tidak selalu 100% presisi
- Gunakan PDF dengan kualitas gambar yang jelas untuk hasil terbaik

---

## 📌 Use Case

- 📚 Mencari nama jurnal di PDF scan (SINTA, dll)
- 📄 Dokumen hasil scan
- 🧾 Invoice / arsip lama
- 📸 Screenshot dalam PDF

---

## 👨‍💻 Author

Made with ❤️ to simplify searching text in scanned PDFs

---
