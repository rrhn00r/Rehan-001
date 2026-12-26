# Data Contract Produksi

**Versi kontrak:** 1.0.0  
**Schema:** `schemas/project.schema.json`  
**Contoh:** `schemas/example-project.json`

## Tujuan
Data Contract adalah format pertukaran data tunggal untuk tahap riset, penulisan, storyboard, Blender, audio, FFmpeg, dan quality control. Setiap tahap membaca dan memperbarui bagian yang menjadi tanggung jawabnya tanpa mengubah arti field milik tahap lain.

## Aturan umum
- File proyek menggunakan JSON UTF-8.
- `schema_version` wajib mengikuti versi kontrak.
- ID bersifat stabil, unik dalam lingkup proyek, dan menggunakan huruf kecil, angka, serta tanda hubung.
- Waktu disimpan sebagai integer milidetik (`*_ms`); frame rate dinyatakan terpisah.
- Durasi scene dan segmen naskah harus positif.
- Path aset relatif terhadap direktori proyek; jangan menanamkan kredensial atau path privat mesin.
- URL sumber harus dapat ditelusuri. Catat tanggal akses bila relevan.
- Klaim faktual harus menunjuk ke satu atau lebih source ID. Klaim tanpa sumber tidak boleh dianggap terverifikasi.
- Status `reconstructed` menandai visualisasi rekonstruksi, bukan rekaman asli.
- Data yang belum diketahui ditulis sebagai status/ketidakpastian, bukan diisi dengan tebakan.

## Struktur tingkat atas
| Bagian | Tanggung jawab |
|---|---|
| `project` | Identitas, bahasa, durasi sasaran, dan format output |
| `research` | Sumber, klaim, tingkat kepastian, dan catatan konflik |
| `script` | Segmen narasi, timing, dan kaitan ke klaim |
| `visual` | Scene, beat visual, karakter, lingkungan, kamera, dan aset |
| `audio` | Track, jenis audio, sumber, dan timing |
| `subtitles` | Teks subtitle dan timing |
| `render` | Pengaturan render yang dimaksudkan |
| `quality_control` | Daftar pemeriksaan beserta status dan catatan |

## Status riset
- `verified`: didukung sumber yang dicatat.
- `disputed`: terdapat perbedaan atau sengketa sumber.
- `unknown`: belum diketahui atau belum cukup bukti.
- `reconstructed`: detail visual/naratif merupakan rekonstruksi.

Status tersebut bukan penilaian otomatis atas kredibilitas sumber. Editor tetap harus meninjau konteks dan bukti.

## Timing dan sinkronisasi
- Semua timestamp dimulai dari nol.
- Gunakan milidetik, bukan format waktu bebas.
- Segmen naskah, scene, audio, dan subtitle menggunakan timeline yang sama.
- Rentang waktu ditulis sebagai `start_ms` dan `end_ms`; nilai akhir harus lebih besar dari nilai awal.
- Kontrak memvalidasi bentuk dan tipe data. Konsistensi antar-rentang, total durasi, dan keberadaan file perlu diperiksa oleh validator/runtime pada tahap berikutnya.

## Ketentuan untuk integrasi
- Blender hanya mengonsumsi bagian `visual` dan pengaturan relevan dari `render`.
- Audio/video assembly mengonsumsi `script`, `audio`, `subtitles`, dan timeline scene.
- Generator tidak boleh menghapus sumber riset atau status ketidakpastian.
- Field baru memerlukan pembaruan schema dan peningkatan versi kontrak bila perubahan tidak kompatibel.
- Jangan menganggap file JSON valid hanya karena dapat dibuka; validasi terhadap JSON Schema wajib diterapkan sebelum pipeline dijalankan.

## Batas versi 1
Versi ini adalah fondasi data untuk video pendek 15–60 detik, 24 FPS, maksimal 1280×720, MP4. Ini belum mencakup multi-bahasa kompleks, multi-format deliverables, lip-sync fonem, motion capture, atau manajemen aset jarak jauh.
