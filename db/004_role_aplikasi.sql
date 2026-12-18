-- 004_role_aplikasi.sql  (OPSIONAL)
-- Produksi saat ini memakai role bawaan dari integrasi Neon (DATABASE_URL diisi otomatis),
-- jadi file ini tidak wajib. Pakai bila ingin role berhak minimal: hanya baca/tulis tabel aplikasi.
-- JANGAN commit password asli. Ganti GANTI_DENGAN_PASSWORD_KUAT sebelum dijalankan
-- (mis. python -c "import secrets;print(secrets.token_urlsafe(24))"),
-- lalu jalankan file ini sekali lewat SQL Editor (Neon console) dan ganti DATABASE_URL di Vercel
-- dengan user kpsp_app (host pooler Neon, ...-pooler...neon.tech, sslmode=require).

CREATE ROLE kpsp_app LOGIN PASSWORD 'GANTI_DENGAN_PASSWORD_KUAT';
GRANT USAGE ON SCHEMA public TO kpsp_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO kpsp_app;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO kpsp_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO kpsp_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE, SELECT ON SEQUENCES TO kpsp_app;
