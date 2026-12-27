# Integrasi Master Skill dan Runtime Check

## Tujuan

Tahap ini menghubungkan Master Production Skill dengan pemeriksaan otomatis repository. Pemeriksaan otomatis memastikan file Skill, modul referensi, dokumen proyek, schema, dan validator tidak terlepas satu sama lain ketika repository berubah.

## Komponen

- Skill entry point: `.claude/skills/master-production/SKILL.md`
- Modul workflow: `.claude/skills/master-production/references/`
- Integration tests: `tests/test_skill_integration.py`
- Project validator: `src/validation/validate_project.py`
- GitHub Actions: `.github/workflows/validate-project.yml`

## Pemeriksaan otomatis

Workflow GitHub Actions berjalan pada push ke `main` dan pull request yang menargetkan `main`. Job menggunakan Python 3.11, memasang hanya dependensi dari `requirements-validation.txt`, memvalidasi example project, lalu menjalankan seluruh unittest.

Permission workflow dibatasi ke `contents: read`. Workflow tidak membutuhkan secrets, tidak mengunggah aset, tidak menjalankan Blender/FFmpeg, dan tidak melakukan deployment.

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
- **Skill runtime teruji:** harus dibuktikan terpisah di aplikasi host yang mendukung Agent Skills, misalnya dengan memastikan Skill terdeteksi dan mengikuti instruksi ketika dipanggil.

GitHub Actions tidak dapat membuktikan bahwa Claude Code mengenali atau menjalankan Skill. Tes tersebut membutuhkan akses ke instalasi Claude Code yang sebenarnya. GitHub Actions juga tidak membuktikan Blender, FFmpeg, voice generation, atau video end-to-end berjalan.

## Batas keamanan

Workflow hanya memiliki izin baca repository. Jangan menambahkan token, secrets, permission tulis, atau langkah deployment ke workflow validasi ini tanpa kebutuhan dan persetujuan tersendiri. Tinjau perubahan workflow dan dependensi sebelum menggabungkan perubahan dari pihak luar.
