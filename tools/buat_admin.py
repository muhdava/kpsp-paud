"""Buat SQL (atau hash) untuk akun admin / petugas Puskesmas di database Postgres (Neon).

Password diketik saat dijalankan (tidak tampil di layar), lalu di-hash dengan
werkzeug (sama seperti aplikasi). Salin SQL keluaran ke SQL Editor Neon, ATAU isi hash-nya ke
env Vercel ADMIN_PASSWORD_HASH sebelum database baru pertama kali dipakai (admin awal dibuat otomatis).

    python tools/buat_admin.py

Untuk database SQLite lokal tidak perlu skrip ini: akun admin dibuat otomatis saat
`python app/app.py` pertama kali dijalankan (password di app/instance/admin_awal.txt).
"""
import getpass
import re

from werkzeug.security import generate_password_hash


def sql_teks(s):
    return "'" + s.replace("'", "''") + "'"


def main():
    username = input("Username (huruf/angka, mis. admin): ").strip().lower()
    if not re.fullmatch(r"[a-z0-9_.]{3,30}", username):
        raise SystemExit("Username harus 3-30 karakter huruf kecil/angka/titik/garis bawah.")
    nama = input("Nama lengkap: ").strip() or "Petugas Puskesmas"
    pw = getpass.getpass("Password (min. 6, tidak tampil): ")
    if len(pw) < 6 or pw != getpass.getpass("Ulangi password: "):
        raise SystemExit("Password kurang dari 6 karakter atau tidak sama.")
    h = generate_password_hash(pw)
    print("\n-- Hash (untuk env ADMIN_PASSWORD_HASH):\n" + h)
    print("\n-- Atau jalankan di SQL Editor Neon:")
    print("INSERT INTO pengguna (username, password_hash, nama, peran, aktif)\n"
          f"VALUES ({sql_teks(username)}, {sql_teks(h)}, {sql_teks(nama)}, 'puskesmas', 1);")


if __name__ == "__main__":
    main()
