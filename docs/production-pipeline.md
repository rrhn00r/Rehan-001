# Fondasi Production Pipeline (Tahap 8)

## Status dan batas
Tahap ini menyediakan generator Blender dan helper assembly FFmpeg lokal. CI menguji validator, Python syntax, pemetaan argumen, dan pemrosesan metadata. CI tidak menjalankan Blender atau FFmpeg dan tidak membuktikan kualitas hasil render. Kedua aplikasi harus tersedia pada komputer pengguna.

## Alur
1. Pipeline Blender dan FFmpeg project mode menjalankan validasi schema, referensi, timeline, dan path secara wajib sebelum membaca metadata produksi. Referensi aset lokal juga diperiksa keberadaannya.
2. Render video visual dasar dengan Blender.
3. Periksa hasil render.
4. Baca metadata audio dan subtitle dari project JSON, lalu rakit MP4 dengan FFmpeg.
5. Putar dan tinjau MP4 akhir; catat QC manusia.

## Persiapan
Pastikan Python 3.11+, dependency validasi, Blender, dan FFmpeg tersedia. Catat versi aktual sebelum produksi.

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```

## Generator Blender
Lihat [Blender Integration](blender-integration.md) untuk arsitektur modular, karakter dasar, environment, seluruh beat storyboard, kamera, dan instruksi render nyata.

```bash
blender --background --python src/production/blender_scene.py -- --project schemas/example-project.json --output output/visual-only.mp4
```

## Assembly dari project JSON (direkomendasikan)
```bash
python -m src.production.assemble_video --video output/visual-only.mp4 --project schemas/example-project.json --output output/final.mp4
```

Mode ini membaca satu track `voiceover` dan subtitle cues dari project JSON. Asset audio dicari relatif terhadap lokasi file project. Timing start/end dan gain track voiceover diterapkan. Subtitle SRT sementara dibuat dari cues, lalu disematkan sebagai soft subtitle MP4. Jenis track musik, ambience, foley, dan effect belum didukung dan akan ditolak secara eksplisit agar tidak hilang diam-diam.

## Assembly manual
```bash
python -m src.production.assemble_video --video output/visual-only.mp4 --voiceover assets/voiceover.wav --subtitles assets/captions.srt --output output/final.mp4
```
Opsi voiceover dan subtitle boleh dihilangkan. Output tidak ditimpa.

## Batasan starter
- Visual procedural masih berupa bentuk geometris; belum ada rig karakter kompleks, aset eksternal, atau interpretasi sinematik lengkap untuk setiap treatment.
- Gerakan kamera memakai preset sederhana.
- Maksimal satu voiceover; musik, ambience, foley, dan efek belum dimix.
- Belum ada normalisasi loudness, subtitle karaoke, pemeriksaan kualitas visual/audio otomatis, atau human review otomatis.
- Tidak ada instalasi otomatis, pengunduhan aset, akses jaringan, commit, atau publikasi.

## Bukti pengujian
Unit tests memeriksa helper Blender tanpa memerlukan Blender, pemetaan argumen FFmpeg, timing/gain voiceover, resolusi metadata, dan pembuatan SRT. Tes tersebut tidak menjalankan Blender/FFmpeg dan tidak membuktikan video nyata berhasil dibuat. Pemutaran video dan QC manusia tetap wajib.

## Validasi dan batas path
Lihat [Validation Hardening](validation-hardening.md). Output produksi baru harus berada di dalam workspace aktif dan file yang sudah ada tidak ditimpa. Aset yang dirujuk project harus berada di dalam direktori project; symlink yang mengarah keluar ditolak.
