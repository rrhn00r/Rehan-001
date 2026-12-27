# Panduan Operasional Rehn di Claude Gratis

Panduan ini untuk **Claude.ai gratis (browser/aplikasi)**, bukan Claude Code. Fitur dan batas akun dapat berubah; jangan menjanjikan kuota, jumlah unggahan, atau akses alat tertentu. Gunakan hanya kemampuan yang benar-benar terlihat di sesi Anda.

## A. Persiapan
1. Buka repository `rrhn00r/Rehan-001`.
2. Unduh `.claude/skills/master-production/SKILL.md`, `CLAUDE.md`, dan dokumen inti: arsitektur, aturan produksi, identitas visual, keselamatan, kontrak data, aturan validasi.
3. Untuk JSON, sertakan schema, example project, dan validator.
4. Simpan empat modul referensi dan unggah modul sesuai fase.
File di GitHub tidak otomatis dibaca Claude; unggah atau tempelkan secara manual.

## B. Prompt awal siap salin
> Anda membantu proyek Rehn, sistem produksi AI Animated True Story Short. Gunakan Master Production Workflow yang saya lampirkan dan patuhi dokumen proyek yang tersedia. Saya menggunakan Claude gratis di Claude.ai, bukan Claude Code. Jangan menganggap Anda memiliki akses otomatis ke GitHub, terminal, filesystem, Python, Blender, FFmpeg, atau layanan berbayar. Sebutkan file dan kemampuan yang benar-benar tersedia. Jangan mengklaim membaca, mengubah, memvalidasi, menjalankan, atau merender sesuatu tanpa bukti. Gunakan bahasa Indonesia sederhana. Ikuti fase, keluaran, dan approval gate. Kerjakan hanya fase yang saya minta. Jika file penting belum tersedia, minta file itu—jangan menebak. Jika membuat/mengubah file, berikan isi lengkap dan path tujuan agar saya simpan sendiri. Mulailah dengan merangkum input, batas kemampuan, dan satu langkah berikutnya.

## C. Permintaan per fase
- Riset: “Kerjakan Phase 1 untuk topik … Sertakan sumber dan claim ledger. Jangan menulis naskah final sebelum saya meninjau fakta.”
- Naskah: “Dari riset yang disetujui, kerjakan Phase 2 dan tautkan fakta ke claim ID.”
- Storyboard: “Kerjakan Phase 3; gunakan identitas Rehn dan tandai rekonstruksi.”
- JSON: “Kerjakan Phase 4 dengan schema terlampir. Jika validator tidak dapat dijalankan, tandai belum divalidasi.”
- Handoff: “Siapkan instruksi Blender/audio/FFmpeg saja. Jangan menjalankan kode atau menginstal software.”
- QC: “Tinjau hanya file/output yang saya lampirkan. Pisahkan tes otomatis dan review manusia.”

## D. Percakapan panjang / pindah chat
1. Minta ringkasan memakai `templates/phase-report.md`.
2. Simpan ringkasan secara lokal.
3. Di chat baru, unggah Master Skill, dokumen fase terkait, dan ringkasan terakhir.
4. Minta Claude mengidentifikasi versi/file yang tersedia. Jangan jadikan ingatan chat pengganti schema atau sumber terbaru.

## E. GitHub manual
Minta isi file lengkap dan path tujuan; simpan backup; bandingkan diff; terapkan sendiri melalui GitHub/Git lokal; periksa commit dan tab Actions. Jangan menyimpulkan CI lulus sebelum run sukses. Jangan pernah memasukkan password, token, API key, atau rahasia.

## F. Pemeriksaan lokal
Dari root repository jika Python tersedia:
```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```
Perintah belum dijalankan hanya karena tercantum. Catat output aktual. Gunakan `--check-assets` hanya bila aset tersedia. Periksa dan pahami script sebelum menjalankannya.

## G. Template dan uji manual
Gunakan `templates/phase-report.md`, `templates/claim-ledger.md`, `templates/storyboard.md`, dan `docs/claude-free-acceptance-test.md`. Uji manual harus dilakukan pada Claude.ai yang benar-benar digunakan. CI sukses tidak membuktikan perilaku Claude.ai, kualitas fakta, atau kualitas video.

## H. Batas penting
Naskah kode bukan hasil eksekusi. JSON belum valid sebelum validator berjalan. Metadata bukan pengganti menonton/mendengarkan video. Jika alat tidak tersedia, gunakan handoff tertulis dan beri status pending.
