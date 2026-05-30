"""
=============================================================
  PERBANDINGAN KRIPTOGRAFI SIMETRIS (AES/Fernet) vs ASIMETRIS (RSA)
  Tugas UTS - Keamanan Jaringan / Kriptografi
=============================================================
"""

import time
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

# ─────────────────────────────────────────────────────────────
# BAGIAN 1: SETUP KUNCI
# ─────────────────────────────────────────────────────────────

print("=" * 65)
print("  PERBANDINGAN KRIPTOGRAFI SIMETRIS vs ASIMETRIS")
print("=" * 65)

# --- Simetris: AES via Fernet ---
print("\n[1] Membuat kunci SIMETRIS (AES-128 via Fernet)...")
fernet_key = Fernet.generate_key()
cipher_sym = Fernet(fernet_key)
print(f"    Kunci Fernet (base64): {fernet_key.decode()[:40]}...")
print(f"    Panjang kunci        : {len(fernet_key)} byte (base64) = 32 byte (AES-256)")

# --- Asimetris: RSA 2048-bit ---
print("\n[2] Membuat pasangan kunci ASIMETRIS (RSA-2048)...")
t_keygen_start = time.perf_counter()
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
)
t_keygen = (time.perf_counter() - t_keygen_start) * 1000
public_key = private_key.public_key()

pub_bytes = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
priv_bytes = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.TraditionalOpenSSL,
    encryption_algorithm=serialization.NoEncryption()
)
print(f"    Kunci publik         : {len(pub_bytes)} byte")
print(f"    Kunci privat         : {len(priv_bytes)} byte")
print(f"    Waktu generate kunci : {t_keygen:.2f} ms")

# ─────────────────────────────────────────────────────────────
# BAGIAN 2: ENKRIPSI & DEKRIPSI
# ─────────────────────────────────────────────────────────────

test_cases = {
    "Pesan Pendek (13 char)": b"Hello, World!",
    "Pesan Sedang (53 char)": b"Ini adalah pesan rahasia untuk pengujian kriptografi.",
    "Pesan Panjang (100 char)": b"A" * 100,
}

results = []

print("\n" + "=" * 65)
print("  PENGUJIAN ENKRIPSI & DEKRIPSI")
print("=" * 65)

for label, plaintext in test_cases.items():
    print(f"\n[Uji] {label}")
    print(f"  Plaintext  : {plaintext[:50]}{'...' if len(plaintext) > 50 else ''}")
    print(f"  Ukuran     : {len(plaintext)} byte")

    # ── Simetris ──
    t0 = time.perf_counter()
    ciphertext_sym = cipher_sym.encrypt(plaintext)
    t_enc_sym = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    decrypted_sym = cipher_sym.decrypt(ciphertext_sym)
    t_dec_sym = (time.perf_counter() - t0) * 1000

    assert decrypted_sym == plaintext, "Dekripsi simetris gagal!"

    # ── Asimetris ──
    t0 = time.perf_counter()
    ciphertext_asym = public_key.encrypt(
        plaintext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    t_enc_asym = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    decrypted_asym = private_key.decrypt(
        ciphertext_asym,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    t_dec_asym = (time.perf_counter() - t0) * 1000

    assert decrypted_asym == plaintext, "Dekripsi asimetris gagal!"

    # Output per kasus
    print(f"\n  [SIMETRIS - AES/Fernet]")
    print(f"    Ciphertext (hex) : {ciphertext_sym.hex()[:60]}...")
    print(f"    Ukuran ciphertext: {len(ciphertext_sym)} byte")
    print(f"    Waktu enkripsi   : {t_enc_sym:.4f} ms")
    print(f"    Waktu dekripsi   : {t_dec_sym:.4f} ms")
    print(f"    Hasil dekripsi   : {decrypted_sym[:40]}... ✓")

    print(f"\n  [ASIMETRIS - RSA]")
    print(f"    Ciphertext (hex) : {ciphertext_asym.hex()[:60]}...")
    print(f"    Ukuran ciphertext: {len(ciphertext_asym)} byte")
    print(f"    Waktu enkripsi   : {t_enc_asym:.4f} ms")
    print(f"    Waktu dekripsi   : {t_dec_asym:.4f} ms")
    print(f"    Hasil dekripsi   : {decrypted_asym[:40]}... ✓")

    results.append({
        "label": label,
        "plaintext_size": len(plaintext),
        "sym_cipher_size": len(ciphertext_sym),
        "asym_cipher_size": len(ciphertext_asym),
        "sym_enc_ms": t_enc_sym,
        "sym_dec_ms": t_dec_sym,
        "asym_enc_ms": t_enc_asym,
        "asym_dec_ms": t_dec_asym,
    })

# ─────────────────────────────────────────────────────────────
# BAGIAN 3: TABEL PERBANDINGAN
# ─────────────────────────────────────────────────────────────

print("\n")
print("=" * 65)
print("  TABEL PERBANDINGAN HASIL PENGUJIAN")
print("=" * 65)

# Header
header = f"{'Ukuran Plaintext':<22} {'Metode':<12} {'Ukuran Cipher':<16} {'Enc (ms)':<12} {'Dec (ms)':<12}"
print(header)
print("-" * 74)

for r in results:
    ps = f"{r['plaintext_size']} byte"
    print(f"{r['label']:<22} {'AES/Fernet':<12} {str(r['sym_cipher_size'])+' byte':<16} {r['sym_enc_ms']:<12.4f} {r['sym_dec_ms']:<12.4f}")
    print(f"{'':<22} {'RSA-2048':<12} {str(r['asym_cipher_size'])+' byte':<16} {r['asym_enc_ms']:<12.4f} {r['asym_dec_ms']:<12.4f}")
    print("-" * 74)

# ─────────────────────────────────────────────────────────────
# BAGIAN 4: TABEL PERBANDINGAN KARAKTERISTIK
# ─────────────────────────────────────────────────────────────

print("\n")
print("=" * 65)
print("  TABEL PERBANDINGAN KARAKTERISTIK KEAMANAN")
print("=" * 65)

karakteristik = [
    ("Jenis kunci",          "1 kunci (rahasia bersama)",  "2 kunci (publik + privat)"),
    ("Ukuran kunci",         "128/192/256 bit",            "1024–4096 bit (umum 2048)"),
    ("Kecepatan",            "SANGAT CEPAT",               "LAMBAT (~10–100x lebih lambat)"),
    ("Ukuran ciphertext",    "~plaintext + overhead kecil","Tetap = ukuran kunci (256 byte)"),
    ("Batas ukuran pesan",   "Tidak ada batas praktis",   "Terbatas (maks ~190 byte RSA-2048)"),
    ("Distribusi kunci",     "Sulit (harus aman)",         "Mudah (kunci publik boleh dibagi)"),
    ("Kerahasiaan (konfid.)",  "Ya",                        "Ya"),
    ("Autentikasi",          "Tidak langsung",             "Ya (dengan tanda tangan digital)"),
    ("Non-repudiation",      "Tidak",                      "Ya"),
    ("Contoh algoritma",     "AES, DES, Fernet",           "RSA, ECC, ElGamal"),
    ("Kegunaan umum",        "Enkripsi data massal",       "Pertukaran kunci, tanda tangan"),
]

print(f"\n{'Aspek':<28} {'Simetris (AES)':<30} {'Asimetris (RSA)'}")
print("-" * 85)
for aspek, sym, asym in karakteristik:
    print(f"{aspek:<28} {sym:<30} {asym}")

print("\n")
print("=" * 65)
print("  KESIMPULAN")
print("=" * 65)
print("""
  • AES/Fernet (Simetris) unggul dalam KECEPATAN dan cocok untuk
    mengenkripsi data dalam jumlah besar.

  • RSA (Asimetris) unggul dalam KEAMANAN distribusi kunci dan
    mendukung autentikasi serta non-repudiation.

  • Sistem nyata umumnya menggabungkan keduanya (hybrid):
    RSA untuk bertukar kunci simetris, lalu AES untuk enkripsi data.
    Contoh: TLS/HTTPS, PGP, SSH.
""")
print("=" * 65)
print("  Semua pengujian BERHASIL ✓")
print("=" * 65)
