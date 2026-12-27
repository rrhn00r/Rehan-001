# AI Animated True Story Short

Sistem produksi modular untuk membuat video pendek **Animated True Story Short** berbasis cerita nyata.

## Identitas proyek
- Format: Curiosity-Driven Edutainment / Bite-Sized Explainer.
- Visual: High-Contrast Minimalist 2D-on-3D, karakter faceless, lingkungan low-poly.
- Palet: hitam, putih, merah, kuning.
- Target awal: 15–60 detik, 24 FPS, maksimal 1280×720, MP4.

## Prinsip utama
1. Akurasi fakta lebih penting daripada dramatisasi.
2. Dokumentasi atau kode tertulis bukan bukti eksekusi.
3. Prioritaskan perangkat lokal dan open-source.
4. Anggap kode yang dihasilkan AI tidak tepercaya sampai divalidasi.
5. Perubahan repositori dilakukan bertahap dan dengan persetujuan.

## Panduan
- [Instruksi proyek untuk Claude](CLAUDE.md)
- [Master Production Skill](.claude/skills/master-production/SKILL.md)
- [Panduan Claude gratis](docs/claude-free-guide.md)
- [Arsitektur](docs/architecture.md)
- [Identitas visual](docs/visual-identity.md)
- [Aturan produksi](docs/production-rules.md)
- [Kontrak data](docs/data-contract.md)
- [Aturan validasi](docs/validation-rules.md)
- [Integrasi dan pemeriksaan](docs/skill-integration.md)
- [Keselamatan](docs/safety.md)

## Validasi proyek
Dari root repository, pasang dependensi dan jalankan:

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```

Tambahkan `--check-assets` pada perintah validator untuk memeriksa keberadaan aset lokal yang dirujuk.

GitHub Actions disiapkan untuk menjalankan pemeriksaan data dan integrasi file pada push ke `main` dan pull request. Keberadaan workflow tidak membuktikan bahwa suatu run sudah terjadi; periksa tab Actions untuk status aktual.

## Menggunakan Claude gratis

Proyek ini ditujukan untuk **Claude gratis di Claude.ai**, bukan Claude Code. Mulai dari [panduan Claude gratis](docs/claude-free-guide.md). Pengguna perlu mengunggah atau menempelkan Master Skill dan dokumen referensi yang dibutuhkan ke percakapan. Jangan menganggap Claude otomatis membaca GitHub, menjalankan terminal/Python, atau mengubah repository.

File Master Skill merupakan panduan workflow yang bisa dipakai ulang; file tersebut tidak otomatis menjadi Skill aktif atau slash command di Claude.ai.

## Status

Fondasi proyek, kontrak data, validator, panduan Master Skill, dan pemeriksaan integrasi repository telah ditambahkan. Eksekusi validator/test dan kompatibilitas perilaku pada akun Claude gratis harus dibuktikan melalui penggunaan nyata. Blender, FFmpeg, dan pipeline end-to-end belum dinyatakan tersedia.
