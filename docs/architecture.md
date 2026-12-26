# Arsitektur Proyek

## Tujuan
Membangun pipeline yang dapat direproduksi untuk Animated True Story Short dari riset hingga video MP4 final.

## Prinsip arsitektur
- Modular, sederhana, dan bertahap.
- Satu Master Skill Claude sebagai pintu masuk workflow kreatif setelah selesai dibangun dan diuji.
- Kode produksi tetap dipisahkan dari instruksi Skill.
- Kontrak data menjadi penghubung antar komponen.
- Blender menangani scene, karakter, kamera, lighting, animasi, dan render.
- Python mengatur validasi serta orkestrasi lokal.
- FFmpeg menyusun video, audio, dan subtitle.
- GitHub menyimpan kode, aturan, dokumentasi, serta contoh; file render besar tidak otomatis disimpan di Git.

## Komponen yang direncanakan
| Komponen | Tanggung jawab |
|---|---|
| Master Skill | Mengarahkan riset, cerita, desain, produksi, dan QC sesuai kemampuan host |
| Data contract | Menjaga format data antar tahap tetap konsisten |
| Blender | Pembuatan dan rendering adegan |
| Audio | Voiceover, ambience, musik, dan efek sesuai kebutuhan cerita |
| FFmpeg | Penyuntingan, sinkronisasi, subtitle, encoding |
| Tests | Validasi kontrak, konfigurasi, dan perilaku kode |
| GitHub Actions | Pemeriksaan otomatis yang aman dan tidak membutuhkan secrets |

## Alur produksi sasaran
1. Riset dan verifikasi sumber.
2. Pengembangan cerita dan naskah.
3. Arahan visual, karakter, lingkungan, storyboard.
4. Perencanaan kamera dan animasi.
5. Pembuatan scene dan rendering Blender.
6. Voiceover dan sound design.
7. Penyusunan video dengan FFmpeg.
8. Subtitle, QC, revisi, dan packaging.

## Target awal
- Durasi: 15–60 detik.
- Frame rate: 24 FPS.
- Resolusi maksimal tahap awal: 1280×720.
- Output: MP4.
- Aset prosedural diprioritaskan jika sesuai.

## Batasan dan keputusan
- Jangan mengasumsikan Claude dapat menjalankan program lokal atau memanggil API.
- Jangan menjadikan layanan AI berbayar sebagai syarat pipeline inti.
- Periksa versi Blender, FFmpeg, Python, dan lisensi sebelum integrasi.
- Pisahkan eksekusi lokal dari GitHub Actions; CI tidak boleh menjalankan kode produksi tidak tepercaya dengan hak istimewa.
- Struktur direktori akan tumbuh sesuai kebutuhan yang terbukti, bukan dibuat lengkap sejak awal.

## Status
Dokumen ini menetapkan rancangan. Belum ada pipeline Blender/FFmpeg atau workflow otomatis yang diimplementasikan oleh dokumen ini.
