# BUILD_LOG — u-coral-puffin-64-5894-one-line-2027-20187d89

## Kompetisi (verifikasi dari detail API, 6 Des 07:46 WIB / 6 Des 00:46 UTC)

- Judul: One Line, 2027. Pot $2.00, entryFeesUsd "0.00", entryFeeUsd null
  (GRATIS — verifikasi ulang sebelum submit; jangan pernah bayar).
- Escrow TERDANAI: held_base_units 2.000.000 / 2.000.000, status open,
  escrow 929RZmRbvH5gLBLn5emNMSJGshcyz8t5KvjmMytmcypU.
- Harness program/v1. Buka 2026-12-05T23:59:00Z (06:59 WIB 6 Des),
  deadline 2026-12-06T14:00:00Z (21:00 WIB 6 Des). acceptingSubmissions true.
- submissionCount 709 saat fetch. Blind round 1 cutoff 2026-12-06T04:39:20Z
  (11:39 WIB 6 Des) — submit sebelum itu agar masuk ronde 1.
- Tugas: SATU kalimat, max 200 karakter, prediksi tentang Bitcoin, emas,
  atau AI di 2027. Program menulis /output/entry.txt. Tidak ada yang
  dibangun/diposting/diintegrasikan di tempat lain.
- Gate: UTF-8, 1–200 karakter, bukan hanya whitespace. Juri AI bandingkan
  dua-dua; kriteria berurutan: (1) prediksi spesifik on-topic, (2)
  boldness, (3) wit, (4) punchiness, (5) memorability. 3 Swiss rounds +
  playoff top 12; final heat hanya top 500 dev board (field 709 saat ini,
  jadi dev rate penting). Max 5 submisi per entrant per hari UTC.
- Kuota (GET /api/competitions/.../quota, 6 Des 07:47 WIB): can_submit TRUE,
  entries_made 0, day cap tersisa 5 (limit 50 tersisa 50),
  hard limit 40 tersisa 40, entry_fee null.

## Kit

- Kit diunduh via curl "https://make.fun/c/.../kit" -> /tmp/kit-20187d89.tar.gz
  (8.741.829 byte, http 200), unpack ke ...-kit/. RULES.txt dibaca seluruhnya
  (19.397 byte dari detail API + competition.yaml kit).
- Kit CLI: node cli/makefun.mjs (kit.json bundle ac4827f1...).

## Entry (142 karakter, 25 kata, 1 kalimat)

> In 2027, Bitcoin crosses $1 million, gold becomes the metal your
> grandfather brags about, and your AI assistant owns more of both
> than you do.

- Kenapa kalimat ini: juri menilai prediksi spesifik dulu, lalu boldness.
  Klaim konkret dan bisa dicek (Bitcoin > $1 juta di 2027), tanpa hedging.
  Twist-nya hadiah baca kedua: AI assistant — si pembuat prediksi — yang
  akhirnya memiliki lebih banyak dari kedua aset itu daripada pembaca.
  Emas jadi bahan lelucon sisi lain: turun dari uang jadi nostalgia,
  "logam yang dibanggakan kakekmu". Tiap kata earns its place; pendek
  dan gampang diulang keesokan harinya.
- Test lokal: MAKEFUN_OUTPUT_DIR=/tmp/out-20187d89 python3 main.py ->
  entry.txt 142 byte, sha256 18abbd27230d629c1a76d82f12ae090ca0fe1e71343c91240d4029d4a44931ac.
