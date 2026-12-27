# AI Animated True Story Short

Sistem produksi modular untuk video pendek **Animated True Story Short** berbasis cerita nyata.

## Identitas
- Curiosity-Driven Edutainment / Bite-Sized Explainer.
- High-Contrast Minimalist 2D-on-3D, karakter faceless, lingkungan low-poly.
- Palet hitam, putih, merah, kuning.
- Target awal 15–60 detik, 24 FPS, maksimal 1280×720, MP4.

## Prinsip
1. Akurasi fakta lebih penting daripada dramatisasi.
2. Dokumentasi/kode bukan bukti eksekusi.
3. Prioritaskan perangkat lokal dan open-source.
4. Kode AI tidak tepercaya sampai ditinjau dan divalidasi.
5. Perubahan repository dilakukan bertahap dengan persetujuan.

## Panduan
- [Instruksi proyek Claude](CLAUDE.md)
- [Master Production Workflow](.claude/skills/master-production/SKILL.md)
- [Panduan Claude gratis](docs/claude-free-guide.md)
- [Uji penerimaan manual Claude](docs/claude-free-acceptance-test.md)
- [Arsitektur](docs/architecture.md)
- [Identitas visual](docs/visual-identity.md)
- [Aturan produksi](docs/production-rules.md)
- [Kontrak data](docs/data-contract.md)
- [Aturan validasi](docs/validation-rules.md)
- [Integrasi](docs/skill-integration.md)
- [Production pipeline](docs/production-pipeline.md)
- [Keselamatan](docs/safety.md)

## Template
- [Laporan fase](templates/phase-report.md)
- [Claim ledger](templates/claim-ledger.md)
- [Storyboard](templates/storyboard.md)

## Validasi dan tes lokal
Dari root repository:
```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```
Tambahkan `--check-assets` untuk pemeriksaan aset lokal. Periksa tab Actions untuk status CI aktual.

## Penggunaan Claude gratis
Target proyek adalah Claude.ai gratis, bukan Claude Code. Pengguna harus mengunggah/menempelkan Master Skill dan dokumen terkait. File tidak otomatis menjadi Skill aktif, slash command, atau memberi akses GitHub/terminal/Python/Blender/FFmpeg.

## Status
Fondasi, schema, validator, workflow, dan integrasi repository telah ditambahkan. Starter Blender/FFmpeg kini disediakan untuk eksekusi lokal; render nyata, integrasi audio, uji manual Claude.ai, dan QC manusia harus dilakukan secara nyata. Jangan menganggapnya teruji hanya dari CI.
