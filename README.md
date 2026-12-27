# AI Animated True Story Short

Sistem produksi modular untuk membuat video pendek **Animated True Story Short** berbasis cerita nyata.

## Identitas proyek
- Format: Curiosity-Driven Edutainment / Bite-Sized Explainer.
- Visual: High-Contrast Minimalist 2D-on-3D, karakter faceless, lingkungan low-poly.
- Palet: hitam, putih, merah, kuning.
- Target awal: 15–60 detik, 24 FPS, maksimal 1280×720, MP4.

## Prinsip utama
1. Akurasi fakta lebih penting daripada dramatisasi.
2. Setiap komponen harus dapat diuji; dokumentasi atau kode tertulis bukan bukti eksekusi.
3. Prioritaskan perangkat lokal dan open-source.
4. Anggap kode yang dihasilkan AI tidak tepercaya sampai divalidasi.
5. Perubahan repositori dilakukan bertahap dan dengan persetujuan.

## Panduan
- [Instruksi proyek untuk Claude](CLAUDE.md)
- [Master Production Skill](.claude/skills/master-production/SKILL.md)
- [Arsitektur](docs/architecture.md)
- [Identitas visual](docs/visual-identity.md)
- [Aturan produksi](docs/production-rules.md)
- [Kontrak data](docs/data-contract.md)
- [Aturan validasi](docs/validation-rules.md)
- [Integrasi Skill dan runtime check](docs/skill-integration.md)
- [Keselamatan](docs/safety.md)

## Validasi proyek dan integrasi Skill
Pasang dependensi validasi lalu jalankan:

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```

Tambahkan `--check-assets` pada perintah validator untuk memeriksa keberadaan aset lokal yang dirujuk.

GitHub Actions menjalankan pemeriksaan data dan integrasi file secara otomatis pada push ke `main` dan pull request. Lihat [panduan integrasi](docs/skill-integration.md). Pemeriksaan ini tidak membuktikan Claude Code mendeteksi Skill atau bahwa Blender/FFmpeg berjalan.

## Menggunakan Master Skill
Pada Claude Code yang mendukung Agent Skills, Skill dapat dipanggil dengan `/master-production`. Skill juga dapat digunakan sebagai instruksi workflow dengan membaca file `.claude/skills/master-production/SKILL.md` pada host yang mendukung format tersebut. Dukungan dan pemanggilan bergantung pada aplikasi/versi host; keberadaan file di repository tidak otomatis memasang atau mengaktifkan Skill.

## Status
Fondasi proyek, kontrak data, validator, Master Production Skill, dan pemeriksaan integrasi repository telah ditambahkan. Runtime Skill pada host Claude Code masih perlu diverifikasi di instalasi sasaran. Blender, FFmpeg, dan pipeline end-to-end belum dinyatakan tersedia.
