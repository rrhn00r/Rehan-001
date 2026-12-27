# Fondasi Production Pipeline (Tahap 8)

## Status dan batas
Tahap ini menambahkan starter generator Blender dan helper assembly FFmpeg yang digunakan secara lokal. Kode belum membuktikan hasil render atau kualitas visual/audio. Blender dan FFmpeg harus tersedia pada komputer pengguna dan dijalankan manual. Tidak ada ketergantungan Claude Code atau layanan AI berbayar.

## Alur
1. Validasi project JSON dengan validator repository.
2. Jalankan generator Blender untuk membuat video visual dasar.
3. Periksa hasil render secara manual.
4. Jalankan helper FFmpeg untuk menggabungkan voiceover dan subtitle opsional.
5. Putar dan tinjau MP4 akhir; catat hasil QC.

## Persiapan
Pastikan Python 3.11+, dependency validasi, Blender, dan FFmpeg tersedia. Catat versi aktual sebelum produksi. Jalankan kode hanya setelah meninjaunya.

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
```

## Generator Blender
Jalankan dari root repository:

```bash
blender --background --python src/production/blender_scene.py -- --project schemas/example-project.json --output output/visual-only.mp4
```

Generator membuat backdrop warna, teks beat pertama, dan simbol geometris untuk setiap `visual.scenes`. Ini placeholder teknis, bukan karakter/scene final, simulasi, atau visual siap publikasi. Output yang sudah ada tidak ditimpa.

## Assembly FFmpeg

```bash
python -m src.production.assemble_video --video output/visual-only.mp4 --voiceover assets/voiceover.wav --subtitles assets/captions.srt --output output/final.mp4
```

Hilangkan `--voiceover` atau `--subtitles` bila tidak digunakan. SRT disematkan sebagai soft subtitle MP4, bukan dibakar ke gambar. Output tidak ditimpa. Audio dan subtitle harus disiapkan pengguna.

## Batasan starter
- Generator menggunakan timing scene dan beat pertama; belum mengimplementasikan seluruh detail kamera, karakter, asset_paths, dan animasi khusus.
- Audio track JSON belum otomatis dipetakan; file voiceover/SRT diberikan eksplisit melalui CLI.
- Belum ada normalisasi loudness, musik otomatis, efek suara, atau subtitle karaoke.
- Tidak ada pemeriksaan kualitas visual/audio otomatis; pemutaran dan human review wajib.
- Tidak ada instalasi otomatis, pengunduhan aset, akses jaringan, commit, atau publikasi.

## Pemeriksaan
Unit tests memeriksa sintaks generator (tanpa menjalankan Blender) dan konstruksi argumen FFmpeg. Tes tidak menjalankan Blender/FFmpeg dan tidak membuktikan video berhasil dibuat.

```bash
python -m unittest discover -s tests -v
```
