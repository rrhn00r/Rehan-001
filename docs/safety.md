# Keselamatan dan Keamanan Eksekusi

## Prinsip
Semua kode yang dihasilkan AI dianggap tidak tepercaya sampai ditinjau dan divalidasi. Keamanan lebih penting daripada kecepatan.

## Lingkungan eksekusi
Jika memungkinkan, jalankan Blender, Python, dan FFmpeg di lingkungan terisolasi dengan:
- Direktori kerja sementara dan akses file terbatas.
- Akses jaringan dinonaktifkan secara default.
- Tanpa akses ke secrets, token, atau kredensial.
- Batas waktu eksekusi.
- Batas CPU dan memori.
- Validasi ketat terhadap input dan output.
- Artefak hasil yang diperiksa sebelum dipindahkan ke lokasi permanen.

Jangan mengklaim isolasi tersedia jika host tidak menyediakan kontrol tersebut. Jika tidak tersedia, jangan menjalankan kode berisiko; jelaskan batasannya.

## GitHub dan CI
- Jangan mengekspos secrets ke kode atau workflow yang tidak tepercaya.
- Hindari izin workflow yang lebih luas daripada kebutuhan.
- Jangan menjalankan skrip hasil kontribusi eksternal dengan hak tulis repositori.
- Gunakan pemeriksaan statis dan validasi data sebelum pengujian eksekusi.
- Jangan membuat commit, merge, publish, atau deployment tanpa persetujuan yang sesuai.

## Aset dan dependensi
Periksa sumber, lisensi, batas penggunaan, dan atribusi aset serta dependensi. Jangan menyatakan aman untuk penggunaan komersial tanpa bukti lisensi yang memadai.

## Penanganan kegagalan
Jika validasi gagal, hentikan tahapan yang bergantung pada hasil tersebut. Simpan log yang tidak mengandung rahasia, jelaskan penyebab yang diketahui, dan jangan menandai produksi berhasil.
