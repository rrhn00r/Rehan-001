# Integrasi Master Workflow dengan Claude Gratis

## Tujuan
Dokumen ini memisahkan pemeriksaan otomatis repository dari pengujian perilaku Master Skill di Claude.ai. Repository tidak dapat membuktikan runtime Claude.ai hanya dengan memeriksa Markdown.

## Komponen
- Master workflow: `.claude/skills/master-production/SKILL.md`
- Modul workflow: `.claude/skills/master-production/references/`
- Panduan penggunaan: `docs/claude-free-guide.md`
- Uji penerimaan manual: `docs/claude-free-acceptance-test.md`
- Template: `templates/`
- Integration tests: `tests/test_skill_integration.py`
- Validator: `src/validation/validate_project.py`

## Model penggunaan
Pengguna mengunggah/menempelkan Master Skill dan dokumen relevan ke Claude.ai. File repository tidak otomatis memasang Skill, slash command, atau akses GitHub. Jangan mengasumsikan terminal, filesystem, Python, Blender, FFmpeg, atau fitur akun tertentu tersedia.

## Pemeriksaan otomatis
GitHub Actions berjalan pada push ke `main` dan pull request ke `main`. Job memasang dependency validasi, memvalidasi example project, dan menjalankan unittest. Permission dibatasi `contents: read`. Periksa tab Actions untuk status run aktual.

## Pemeriksaan manual
Gunakan `docs/claude-free-acceptance-test.md` pada sesi Claude.ai aktual. Catat hasil dan bukti. Jangan menyebut runtime test lulus sebelum skenario benar-benar dijalankan dan ditinjau.

## Makna status
- Validator lulus: project data memenuhi schema dan semantic checks yang tersedia.
- Unit/integration tests lulus: pemeriksaan kode/file yang ditulis dalam test suite lulus.
- GitHub Actions lulus: job CI benar-benar selesai sukses.
- Manual acceptance lulus: skenario perilaku benar-benar dijalankan di Claude.ai dan hasilnya diperiksa.
- Produksi runtime teruji: Python/Blender/FFmpeg benar-benar dijalankan dan output diperiksa.

## Keamanan
Workflow hanya read-only. Jangan menambahkan secrets, write permissions, upload aset, atau deployment tanpa kebutuhan dan persetujuan terpisah. Review perubahan workflow dan dependency.
