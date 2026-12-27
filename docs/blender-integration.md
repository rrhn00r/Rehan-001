# Integrasi Blender — Fondasi Tahap 7

## Tujuan dan status

Renderer procedural dibagi menjadi modul scene, aset geometris, kamera, dan helper timeline. Sistem membaca project JSON yang sama; schema v1.0.0 tidak diubah. Ini adalah fondasi visual yang dapat dikembangkan, bukan jaminan kualitas final.

## Arsitektur

- `blender_scene.py`: entry point, validasi wajib, orkestrasi scene, dan konfigurasi render.
- `blender_assets.py`: material, stage low-poly, karakter faceless, dan token visual per beat.
- `blender_camera.py`: kamera dan preset gerakan.
- `blender_utils.py`: pembagian timeline beat, konversi frame, caption ringkas, dan nama objek aman.

## Perilaku saat ini

- Semua beat dalam setiap scene dirender; karena kontrak v1.0.0 belum memiliki timestamp beat, durasi scene dibagi rata antar beat.
- Setiap scene membuat backdrop dan elemen low-poly sederhana.
- Entri `characters` membuat karakter bean tanpa wajah; nama karakter menjadi ID objek.
- Treatment visual dipetakan ke bentuk geometris simbolik. Bentuk ini bukan bukti atau rekonstruksi faktual.
- Caption visual memakai kata pertama dari deskripsi beat sebagai label singkat.
- Kamera mendukung `slow-push-in`, `push-in`, `dolly-in`, `pull-out`, `pan-left`, `pan-right`, `tilt-up`, dan `tilt-down`; gerakan lain menjadi statis.

## Validasi dan keselamatan

Entry point menjalankan validasi schema, referensi, timeline, dan aset sebelum membaca project. Output harus berada di workspace aktif dan tidak boleh menimpa file yang sudah ada. Asset eksternal tidak diunduh dan tidak dieksekusi.

## Uji dan render nyata

Tes Python memeriksa helper timeline dan sintaks modul tanpa memerlukan Blender. Untuk render nyata, instal Blender secara lokal dan jalankan:

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json --check-assets
blender --background --python src/production/blender_scene.py -- --project schemas/example-project.json --output output/blender-smoke-test.mp4
```

Perintah render membutuhkan Blender dan membuat MP4 di dalam workspace. Jika file output sudah ada, pilih nama baru. CI standar tidak menginstal Blender dan tidak membuktikan render nyata berhasil. Setelah render, putar MP4 dan lakukan QC visual manusia.
