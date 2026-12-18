# Database

Aplikasi memakai **PostgreSQL** — **bukan MySQL**. Produksi: **Neon Postgres** (Vercel Marketplace,
region Singapura), terhubung ke project Vercel `kpsp-paud`. Untuk pengembangan lokal tanpa Postgres,
aplikasi otomatis memakai **SQLite** (`app/instance/kpsp.db`) bila `DATABASE_URL` tidak diisi.

> Riwayat: sampai Desember 2026 produksi memakai Supabase (tabel di schema `kpsp`). Project Supabase
> gratis di-pause otomatis bila sepi ±1 minggu sehingga situs mati; karena itu pindah ke Neon, yang
> "tidur" saat sepi tetapi bangun sendiri ketika ada request. Database Neon dimulai dari kosong.

## Database baru disiapkan otomatis

Saat aplikasi start dengan `DATABASE_URL` Postgres, `init_db_pg()` di `app/app.py`:
1. Jika tabel belum ada → membuat semua tabel (`SKEMA_PG`, sama dengan `migrations/001`),
2. mengisi 6 kelurahan tetap,
3. membuat akun **admin** awal dari hash `ADMIN_AWAL_HASH` (atau env `ADMIN_PASSWORD_HASH`),
4. mencabut hak role API publik (`anonymous`/`anon`/`authenticated` milik Neon Data API / Supabase)
   atas tabel aplikasi, agar data hanya bisa diakses lewat aplikasi.

Database yang sudah berisi tidak diubah (perintah aman diulang). Jadi untuk database baru cukup:
buat database Neon → hubungkan ke project Vercel (mengisi `DATABASE_URL`) → deploy.

**Password admin awal** tidak disimpan di repo. Untuk database baru, buat password sendiri:
`python tools/buat_admin.py` → isi hash keluarannya ke env Vercel `ADMIN_PASSWORD_HASH` **sebelum**
deploy pertama ke database itu. Setelah login, segera ganti password di menu Profil.

## Isi folder

| File | Fungsi |
|---|---|
| `migrations/001_skema_awal.sql` | 5 tabel (kelurahan, paud, pengguna, anak, skrining) + index — referensi / penyiapan manual |
| `migrations/002_profil_pengguna.sql` | Kolom profil & foto (untuk database lama yang belum punya) |
| `migrations/003_seed_kelurahan.sql` | Mengisi 6 kelurahan wilayah kerja (tetap) |
| `004_role_aplikasi.sql` | (Opsional) role `kpsp_app` berhak minimal |
| `../tools/buat_admin.py` | Hash / SQL akun admin Puskesmas |

Penyiapan manual (alternatif dari otomatis): jalankan `001` → `002` → `003` di SQL Editor Neon,
lalu SQL dari `python tools/buat_admin.py`.

## Catatan desain

- Login dikelola aplikasi sendiri (tabel `pengguna`, hash scrypt werkzeug), **bukan** Neon Auth / Supabase Auth.
- Tanggal disimpan sebagai teks ISO (`YYYY-MM-DD`) agar sama di SQLite & Postgres.
- Hasil perhitungan (umur, z-score, status gizi, hasil KPSP) disimpan saat skrining agar riwayat
  tidak berubah walau rumus/tabel diperbarui.
- Koneksi: `DATABASE_URL` dari integrasi Neon memakai pooler (PgBouncer, mode transaksi) →
  aplikasi memakai `prepare_threshold=None`.
- Menambah kolom/tabel baru: tambahkan ke `SKEMA_PG` **dan** `SKEMA` (SQLite) di `app/app.py`
  (gunakan `IF NOT EXISTS` / `ADD COLUMN IF NOT EXISTS`), serta catat di `migrations/00X_nama.sql`.
