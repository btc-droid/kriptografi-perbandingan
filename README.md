# Perbandingan Kriptografi Simetris vs Asimetris

> **Tugas UTS — Keamanan Jaringan / Kriptografi**  
> Materi: Symmetric Cryptography dan Asymmetric Cryptography

---

## 📋 Deskripsi

Program ini membandingkan dua metode kriptografi:
- **Simetris** menggunakan **AES via Fernet**
- **Asimetris** menggunakan **RSA-2048**

Perbandingan meliputi kecepatan proses, ukuran ciphertext, dan tingkat keamanan dasar.

---

## 📁 Struktur File

```
Tugas Kriptografi/
├── kriptografi_perbandingan.py   # Source code utama
└── README.md                     # Dokumentasi ini
```

---

## ⚙️ Persyaratan

- Python 3.x ([download di sini](https://www.python.org/downloads/))
- Library `cryptography`

---

## 🚀 Cara Menjalankan

### 1. Install library
```
py -m pip install cryptography
```

### 2. Jalankan program
```
py kriptografi_perbandingan.py
```

---

## 📊 Output Program

Program akan menampilkan:

1. **Proses generate kunci** — kunci AES/Fernet dan pasangan kunci RSA
2. **Hasil enkripsi & dekripsi** — untuk 3 ukuran pesan (pendek, sedang, panjang)
3. **Tabel perbandingan kecepatan** — waktu enkripsi dan dekripsi tiap metode
4. **Tabel perbandingan karakteristik** — aspek keamanan, distribusi kunci, dll
5. **Kesimpulan**

---

## 📈 Tabel Perbandingan Karakteristik

| Aspek | Simetris (AES/Fernet) | Asimetris (RSA-2048) |
|---|---|---|
| Jenis kunci | 1 kunci (rahasia bersama) | 2 kunci (publik + privat) |
| Ukuran kunci | 256 bit | 2048 bit |
| Kecepatan | Sangat cepat | Lambat (~10–100x lebih lambat) |
| Ukuran ciphertext | ~plaintext + overhead kecil | Tetap 256 byte |
| Batas ukuran pesan | Tidak ada batas praktis | Maks ~190 byte (RSA-2048) |
| Distribusi kunci | Sulit (harus saluran aman) | Mudah (kunci publik boleh dibagi) |
| Autentikasi | Tidak langsung | Ya (tanda tangan digital) |
| Non-repudiation | Tidak | Ya |
| Contoh algoritma | AES, DES, Fernet | RSA, ECC, ElGamal |
| Kegunaan umum | Enkripsi data massal | Pertukaran kunci, tanda tangan |

---

## 🔑 Kesimpulan

- **AES/Fernet** unggul dalam **kecepatan** → cocok untuk enkripsi data besar
- **RSA** unggul dalam **keamanan distribusi kunci** dan mendukung autentikasi
- Sistem nyata (HTTPS, SSH, PGP) menggabungkan keduanya (**hybrid cryptography**):
  - RSA digunakan untuk bertukar kunci simetris secara aman
  - AES digunakan untuk enkripsi data sebenarnya

---

## 👤 Informasi

| | |
|---|---|
| Mata Kuliah | Keamanan Jaringan / Kriptografi |
| Tugas | UTS — Soal No. Urut 16-Selesai (Genap) |
| Topik | Symmetric & Asymmetric Cryptography |
