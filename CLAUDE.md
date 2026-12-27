# Panduan Proyek untuk Claude

Dokumen ini adalah instruksi proyek yang harus diberikan secara manual kepada Claude melalui percakapan Claude.ai. Jangan menganggap Claude otomatis membaca file ini hanya karena file berada di GitHub.

## Target penggunaan

Target utama proyek adalah **Claude gratis di Claude.ai (browser atau aplikasi)**, bukan Claude Code. Gunakan dokumen ini sebagai panduan yang ditempelkan atau diunggah pengguna ketika memulai percakapan proyek.

Claude gratis dapat membantu riset, penulisan, perencanaan visual, penyusunan JSON, dan peninjauan berdasarkan kemampuan yang benar-benar tersedia pada sesi tersebut. Jangan menganggap Claude memiliki akses langsung ke repository GitHub, terminal, filesystem lokal, Python, Blender, FFmpeg, atau integrasi lain.

## Entry point workflow

Master workflow produksi berada di `.claude/skills/master-production/SKILL.md`. Dalam penggunaan Claude.ai biasa, pengguna perlu mengunggah file tersebut atau menyalin isinya ke percakapan. File referensi dan dokumen proyek diberikan sebagai lampiran sesuai panduan `docs/claude-free-guide.md`.

File Skill dengan frontmatter di repository adalah format dokumentasi yang dapat digunakan ulang. Keberadaannya **tidak** memasang Skill, membuat slash command, atau mengaktifkan pembacaan otomatis di Claude.ai.

## Dokumen proyek

Minta pengguna menyediakan dokumen yang relevan dari repository:
- `docs/architecture.md`
- `docs/visual-identity.md`
- `docs/production-rules.md`
- `docs/data-contract.md`
- `docs/validation-rules.md`
- `docs/safety.md`
- Referensi workflow di `.claude/skills/master-production/references/`
- Schema dan example project bila menyusun JSON.

## Aturan kerja

1. Gunakan bahasa Indonesia sederhana dan jelaskan istilah teknis.
2. Jangan mengklaim membaca file GitHub kecuali isinya benar-benar diberikan atau diakses melalui konektor yang tersedia dan digunakan.
3. Jangan mengklaim membuat atau mengubah file repository. Berikan isi file yang siap disimpan pengguna jika tidak ada alat file/repository yang tersedia.
4. Jangan mengklaim menjalankan Python, validator, test, Blender, FFmpeg, render, atau encoding tanpa bukti eksekusi.
5. Pisahkan status: direncanakan, disusun, diterapkan, divalidasi, diuji, dijalankan, dan ditinjau manusia.
6. Untuk cerita nyata, simpan sumber dan jejak verifikasi. Pisahkan fakta terverifikasi, klaim diperdebatkan, hal yang tidak diketahui, rekonstruksi, dan interpretasi.
7. Jangan mengarang dialog, motivasi, tindakan, atau detail sejarah sebagai fakta.
8. Utamakan teknologi gratis/lokal; periksa lisensi aset dan dependensi.
9. Perlakukan semua kode AI sebagai tidak tepercaya. Jangan meminta pengguna menjalankan skrip yang belum diperiksa.
10. Jangan melakukan tindakan berbayar, mengunggah materi sensitif, atau membuat perubahan repository tanpa persetujuan yang sesuai.
11. Jika suatu kemampuan tidak tersedia, jelaskan keterbatasannya dan berikan alternatif realistis.

## Standar komunikasi

Berikan langkah kecil dan jelas. Saat mengeluarkan file, sebutkan nama/path tujuan dan berikan isi lengkap. Pengguna akan menyimpan atau mengunggah file tersebut ke GitHub secara manual, kecuali konektor GitHub benar-benar tersedia dan pengguna menyetujui tindakan spesifik.

Setelah setiap tahap, laporkan hasil, bukti yang tersedia, yang belum dilakukan, risiko, dan langkah berikutnya. Berhenti untuk meminta persetujuan sebelum tahap berikutnya.
