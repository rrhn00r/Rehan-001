# Aturan Validasi Proyek

## Tujuan
Dokumen ini menetapkan pemeriksaan minimum sebelum data proyek diteruskan ke tahap produksi. Validator berada di `src/validation/validate_project.py`.

## Lapisan pemeriksaan
1. **JSON parsing:** file harus merupakan JSON UTF-8 yang dapat dibaca.
2. **JSON Schema:** field wajib, tipe, enum, batas resolusi/durasi, format tanggal/URL, dan struktur objek.
3. **Semantic validation:** ID unik per koleksi, referensi sumber/klaim, status klaim, rentang waktu, dan keamanan path.
4. **Asset validation opsional:** `--check-assets` memeriksa keberadaan file aset lokal.

## Aturan semantik
- Setiap ID harus unik di dalam koleksinya.
- Setiap `source_id` yang dirujuk klaim atau track audio harus tersedia di `research.sources`.
- Setiap `claim_id` yang dirujuk segmen naskah atau visual beat harus tersedia di `research.claims`.
- Klaim berstatus `verified` wajib memiliki minimal satu source ID.
- Rentang waktu harus memiliki `end_ms > start_ms` dan tidak boleh melewati `target_duration_ms`.
- Path aset dan output harus relatif; path absolut, path ber-drive Windows, backslash, dan traversal `..` ditolak.
- File output render tidak diwajibkan sudah ada ketika validasi dilakukan.
- Validasi tidak menilai kebenaran isi sumber, kualitas narasi, kualitas visual, atau kualitas audio. Hal tersebut tetap memerlukan review manusia.

## Menjalankan validator
Dari root repository:

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
```

Untuk memeriksa file aset lokal yang dirujuk:

```bash
python -m src.validation.validate_project path/to/project.json --check-assets
```

## Menjalankan pengujian
```bash
python -m unittest discover -s tests -v
```

## Batasan yang diketahui
- Validator tidak melakukan pencarian web atau verifikasi fakta.
- Validator tidak memeriksa lisensi aset secara otomatis.
- Validator belum memeriksa overlap antar-track audio karena overlap memang dapat disengaja.
- Validator belum memastikan scene menutupi seluruh timeline tanpa jeda.
- Pemeriksaan file aset hanya memeriksa keberadaan file, bukan format, isi, atau keamanannya.
- JSON Schema dan pemeriksaan semantik tidak membuktikan bahwa Blender/FFmpeg berhasil menghasilkan video.
