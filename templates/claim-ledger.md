# Template Claim Ledger

Satu baris untuk satu pernyataan faktual yang dapat diperiksa.

| Claim ID | Pernyataan netral | Status | Source ID pendukung/penyangkal | Catatan bukti/konflik | Ketidakpastian |
|---|---|---|---|---|---|
| claim-001 | | unknown | | | |

## Aturan
- ID stabil dan unik.
- Status hanya `verified`, `disputed`, `unknown`, atau `reconstructed`.
- `verified` harus didukung sumber yang secara langsung mendukung pernyataan.
- `disputed` wajib menjelaskan perbedaan sumber.
- `unknown` tidak boleh diisi dengan dugaan.
- `reconstructed` menandai detail visualisasi, bukan fakta sejarah.
- Catat sumber yang menyangkal/memberi batasan, bukan hanya yang mendukung.
- Jangan finalisasi status sebelum sumber diperiksa.
