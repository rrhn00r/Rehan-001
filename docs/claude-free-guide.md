# Panduan Menggunakan Proyek dengan Claude Gratis

## Tujuan

Panduan ini menjelaskan cara memakai sistem Rehn melalui **Claude gratis di Claude.ai (browser atau aplikasi)**. Alur ini tidak membutuhkan Claude Code. Semua langkah menggunakan unggah file, salin-tempel, dan pemindahan file secara manual oleh pengguna.

## Hal penting sebelum mulai

- File `SKILL.md` di GitHub bukan tombol aktivasi otomatis di Claude.ai.
- Jangan mengandalkan perintah `/master-production`; gunakan Master Skill sebagai instruksi yang diunggah atau ditempelkan ke percakapan.
- Jangan menganggap Claude dapat membuka repository GitHub, mengedit file di GitHub, atau menjalankan terminal/Python/Blender/FFmpeg.
- Fitur, batas ukuran/jumlah file, panjang konteks, dan ketersediaan alat dapat berubah menurut akun, aplikasi, dan kebijakan layanan. Ikuti batas yang benar-benar ditampilkan oleh Claude saat digunakan.
- Untuk tahap yang membutuhkan validasi atau rendering, gunakan komputer/lokasi eksekusi yang memang memiliki Python, Blender, atau FFmpeg. Claude dapat membantu menyiapkan instruksi, tetapi tidak membuktikan eksekusi.

## Langkah memulai

1. Buka repository `rrhn00r/Rehan-001` di GitHub.
2. Unduh file yang diperlukan. Untuk memulai, siapkan:
   - `.claude/skills/master-production/SKILL.md`
   - `CLAUDE.md`
   - `docs/architecture.md`
   - `docs/visual-identity.md`
   - `docs/production-rules.md`
   - `docs/data-contract.md`
   - `docs/validation-rules.md`
   - `docs/safety.md`
3. Untuk tahap tertentu, tambahkan referensi workflow yang sesuai:
   - Riset dan naskah: `references/01-research-and-story.md`
   - Perencanaan visual: `references/02-visual-planning.md`
   - JSON dan handoff produksi: `references/03-data-and-production-handoff.md`
   - QC dan delivery: `references/04-quality-control-and-delivery.md`
4. Buka percakapan baru di Claude.ai.
5. Unggah file yang relevan melalui tombol lampiran yang tersedia, atau tempelkan isi file jika unggah tidak tersedia.
6. Kirim instruksi awal di bawah ini, lalu jelaskan topik dan tahap yang ingin dikerjakan.
7. Periksa hasilnya. Jika Claude menyusun file, simpan isi lengkapnya dengan nama/path yang disebutkan.
8. Sebelum perubahan masuk ke GitHub, tinjau diff/perubahan dan unggah atau commit secara manual.

## Instruksi awal siap salin

Salin teks berikut ke percakapan Claude setelah mengunggah dokumen proyek:

> Kamu membantu menjalankan proyek Rehn: sistem produksi AI Animated True Story Short. Gunakan file Master Production Workflow Guide yang saya lampirkan sebagai instruksi utama, dan patuhi dokumen proyek serta referensi yang saya lampirkan. Saya menggunakan Claude gratis di Claude.ai, bukan Claude Code. Jangan menganggap kamu memiliki akses otomatis ke GitHub, terminal, filesystem lokal, Python, Blender, atau FFmpeg. Kerjakan hanya berdasarkan file dan kemampuan yang benar-benar tersedia dalam percakapan ini. Jangan mengklaim membaca, mengubah, memvalidasi, menjalankan, atau merender sesuatu tanpa bukti. Gunakan bahasa Indonesia sederhana. Ikuti fase dan approval gate dalam Master Skill; jangan lanjut ke fase berikutnya sebelum saya menyetujui. Jika membuat atau mengubah file, berikan isi lengkap beserta path tujuan agar bisa saya simpan dan unggah sendiri ke GitHub. Mulailah dengan merangkum dokumen yang tersedia dan menanyakan hanya informasi penting yang belum ada.

## Dokumen per tahap

| Tahap | Dokumen utama |
|---|---|
| Memulai proyek dan memahami sistem | Master Skill, `CLAUDE.md`, arsitektur, aturan produksi, keselamatan |
| Riset dan naskah | Master Skill, referensi 01, aturan produksi |
| Storyboard dan visual | Master Skill, identitas visual, referensi 02 |
| Project JSON | Schema, example project, kontrak data, aturan validasi, referensi 03 |
| Produksi Blender/audio/FFmpeg | Referensi 02 dan 03, keselamatan |
| QC dan delivery | Referensi 04, kontrak data, aturan produksi |

Tidak perlu mengunggah semua file pada setiap percakapan. Berikan dokumen yang relevan dengan tahap yang sedang dikerjakan. Jika Claude menyatakan sebuah file belum tersedia, unggah file tersebut daripada meminta Claude menebak isinya.

## Cara mengembalikan hasil ke GitHub

1. Minta Claude memberikan file secara lengkap, bukan hanya potongan perubahan, kecuali kamu memang ingin menerapkan patch.
2. Simpan file dengan path dan nama yang tepat.
3. Buka repository GitHub dan periksa file yang akan diubah.
4. Terapkan perubahan melalui antarmuka GitHub atau Git lokal.
5. Periksa perubahan sebelum commit.
6. Setelah commit, periksa tab Actions untuk melihat apakah workflow validasi benar-benar berjalan dan hasilnya sukses.

Jangan menaruh token, password, API key, atau rahasia lain ke dalam percakapan atau repository.

## Menjalankan pemeriksaan lokal

Jika tersedia komputer dengan Python, dari root repository jalankan:

```bash
python -m pip install -r requirements-validation.txt
python -m src.validation.validate_project schemas/example-project.json
python -m unittest discover -s tests -v
```

Perintah tersebut belum dijalankan hanya karena tercantum dalam panduan. Catat output aktualnya. Untuk memeriksa aset lokal, gunakan opsi `--check-assets` sesuai dokumentasi validator.

## Batas yang perlu dipahami

- Claude dapat membantu menyusun kode Blender dan perintah FFmpeg, tetapi penyusunan bukan berarti kode sudah dijalankan.
- Claude dapat menyiapkan project JSON, tetapi JSON belum dinyatakan valid sebelum validator yang sesuai dijalankan.
- Claude dapat membantu menilai hasil berdasarkan gambar/video yang kamu unggah, tetapi peninjauan itu terbatas pada materi yang benar-benar diberikan.
- Batas paket gratis dan fitur Claude dapat berubah. Panduan ini sengaja tidak menjanjikan jumlah unggahan, jatah penggunaan, atau fitur akun tertentu.
