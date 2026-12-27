# Integrasi Master Workflow dengan Claude Gratis

## Tujuan

Dokumen ini menjelaskan dua hal yang berbeda:
1. Pemeriksaan otomatis repository untuk menjaga konsistensi file proyek.
2. Cara manual memakai Master Production Workflow Guide di Claude gratis melalui Claude.ai.

Repository tidak dapat membuktikan perilaku runtime Claude.ai hanya dengan memeriksa file Markdown.

## Komponen repository

- Master workflow guide: `.claude/skills/master-production/SKILL.md`
- Modul workflow: `.claude/skills/master-production/references/`
- Panduan penggunaan Claude gratis: `docs/claude-free-guide.md`
- Integration tests: `tests/test_skill_integration.py`
- Project validator: `src/validation/validate_project.py`
- GitHub Actions: `.github/workflows/validate-project.yml`

## Model penggunaan Claude gratis

Pengguna membuka Claude.ai, lalu mengunggah atau menempelkan Master Skill dan dokumen proyek yang relevan. Master Skill berfungsi sebagai instruksi workflow portable. Ia tidak otomatis dipasang, dikenali, atau dipanggil sebagai slash command hanya karena berada di repository.

Claude gratis tidak diasumsikan memiliki akses langsung ke GitHub, terminal, filesystem lokal, Python, Blender, atau FFmpeg. Pengguna memindahkan file dan menjalankan perintah secara manual, kecuali sesi aktual menyediakan alat yang dapat digunakan dan pengguna menyetujui tindakannya.

Lihat `docs/claude-free-guide.md` untuk langkah rinci dan prompt awal siap salin.

## Pemeriksaan otomatis repository

Workflow GitHub Actions berjalan pada push ke `main` dan pull request yang menargetkan `main`. Job menggunakan Python 3.11, memasang dependensi dari `requirements-validation.txt`, memvalidasi example project, lalu menjalankan seluruh unittest.

Permission workflow dibatasi ke `contents: read`. Workflow tidak membutuhkan secrets, tidak mengunggah aset, tidak menjalankan Blender/FFmpeg, dan tidak melakukan deployment.

Keberadaan workflow bukan bukti bahwa workflow sudah berjalan. Periksa tab Actions dan commit terkait untuk status run aktual.

## Jalankan secara lokal

Dari root repository:

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```

## Arti hasil

- **Validator lulus:** data contoh memenuhi schema dan pemeriksaan semantik yang tersedia.
- **Unit/integration tests lulus:** pemeriksaan kode dan tautan antar-file yang ditulis dalam test suite lulus.
- **GitHub Actions lulus:** perintah tersebut benar-benar berjalan di runner GitHub dan job berakhir sukses.
- **Panduan digunakan di Claude gratis:** pengguna benar-benar mengunggah/menempelkan dokumen ke Claude.ai dan memeriksa respons yang dihasilkan. Ini adalah uji manual, bukan sesuatu yang dibuktikan oleh GitHub Actions.
- **Produksi runtime teruji:** Python, Blender, FFmpeg, atau pipeline lain benar-benar dijalankan dan output-nya diperiksa di lingkungan yang sesuai.

## Batas keamanan

Workflow hanya memiliki izin baca repository. Jangan menambahkan token, secrets, permission tulis, atau langkah deployment ke workflow validasi ini tanpa kebutuhan dan persetujuan tersendiri. Tinjau perubahan workflow dan dependensi sebelum menggabungkan perubahan dari pihak luar.
