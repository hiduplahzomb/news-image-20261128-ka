# The World in One Page — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/hiduplahzomb/news-image-20261128-ka/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/hiduplahzomb/news-image-20261128-ka/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

**news-image-20261128 · KA account @hiduplahzomb-2 · GitHub hiduplahzomb**

Satu halaman koran 1024×1024 berisi **38 berita** dari **10 wilayah**,
semuanya terjadi atau pertama kali dilaporkan pada
**Sabtu 28 November 2026 (UTC)**. Revisi 2 (29 Nov, pasca judge round 2):
10 brief carryover 26/27 Nov diganti cerita segar 28 Nov (masing-masing
terverifikasi 2 outlet), fakta Aljazair diperbaiki, ITLOS dikutip langsung,
semua ikon dirender 4× supersampling, pin peta diurai.

## Isi

- **3 lead:** Coalition wins Victoria, ends 12 years of Labor; Falklands tribunal
  rejects Argentina's drilling bid; Kunar school blast kills 10, hurts 100+.
  Dua lead CONFIRMED, satu OFFICIAL (ITLOS, sumbernya institusi itu sendiri) —
  peristiwa segar 28 Nov dari 3 bidang dan 3 wilayah berbeda — tanpa badge
  CLAIM di hero.
- **9 kartu sekunder** bernomor 4–12 dalam grid 3×3 (bukan 2×5), masing-masing
  dengan ilustrasi vektor di header (menara pendingin, palang medis, drone,
  balon parade, kotak suara, dll.), angka besar, sumber, dan badge kepastian
  yang kini duduk di header — tidak lagi menabrak dek.
- **26 brief satu baris** bernomor 13–38 — tiap brief punya bold lead + mini badge.
- **Linimasa UTC** 6 stempel (10:34 → 19:00), **bar distribusi wilayah**,
  **peta dunia** dengan pin bernomor 1–12 yang sinkron dengan nomor kartu
  (proyeksi lat/lon terkalibrasi; Jepang, Indonesia, Inggris, Selandia Baru,
  Taiwan tergambar; pin Eropa/Med diurai dengan leader line, pin 4 digeser
  supaya Taiwan terlihat), kotak **DATE CHECK** (4 baris IN/OUT yang ketat
  di dalam kotak), dan legenda badge HOW SURE (hanya 3 baris yang terpakai).
- **6 KPI:** 48 · 18–3 · 10 · 62.0% · 44,500 · 305.31 — setiap angka muncul
  juga di kartu/brief dengan nilai yang sama persis.
- **Kepastian:** OFFICIAL 3, CONFIRMED 21, REPORTED 14, CLAIM 0 —
  24 dari 38 berita (63%) OFFICIAL/CONFIRMED.

## File

- `draw.py` — render `entry.png` dengan PIL/Pillow (deterministik, tanpa
  timestamp/random). Jalankan: `python3 draw.py`
- `qa.py` — 9 gate QA (render/ukuran, downscale 300px, hitung wilayah,
  badge, rekonsiliasi footer vs sumber, geometri pin, tabrakan label
  linimasa, lebar brief, ghost scan). Jalankan: `python3 qa.py`
- `main.py` — **stdlib only** (tanpa PIL): menyalin `entry.png` ke
  `$MAKEFUN_OUTPUT_DIR/entry.png` (atau `/output/entry.png`), lalu verifikasi
  byte-identik. Jalankan: `python3 main.py`
- `entry.png` — hasil render 1024×1024, ≤ 1 MiB
- `entry-300.png` — pratinjau downscale 300×300 untuk uji keterbacaan
- `news-2026-11-28.md` — riset lengkap: tiap berita + sumber + jam UTC + kepastian

## Catatan kurasi

- Berita 27 Nov (deadlock anggaran UE / pinjaman Ukraina €45 miliar, badai
  Thanksgiving, CPI inti Tokyo 2,9%, penutupan United Fidelity, vonis
  Mackenzie, gugatan OpenAI, serangan Pacific Archer) **tidak tampil sama
  sekali** di revisi 1 — tiga panel lama (United Fidelity, OpenAI, Mackenzie)
  diganti cerita segar 28 Nov (Ukraina, Tirana, Aljazair); kotak DATE CHECK
  hanya mencatatnya sebagai OUT.
- Angka Taiwan memakai hitungan CEC (KMT 11, DPP 10, independen 1 dari 22
  jabatan); ringkasan lain yang menulis KMT 12 / DPP 9 menghitung wali kota
  Hsinchu Kao Hung-an — yang bertahan sebagai independen — sebagai kubu KMT.
- Korban ledakan Kunar: AP sempat menulis 7 tewas / 90+ luka, lalu diperbarui
  ke 10 tewas / 110 luka; gambar memakai "10 killed, 100+ hurt" sesuai
  judul BBC dan update AP. Badge Kunar OFFICIAL → CONFIRMED (sumbernya
  AP · BBC, bukan institusi itu sendiri).
- Gaza (kartu 6): IDF menuduh kedua penjaga MSF itu anggota Hamas; MSF
  menolak tuduhan. Dek ditulis netral sesuai itu; badge CONFIRMED untuk
  dua kematian yang dikonfirmasi kedua pihak. Serangan terjadi Jumat malam
  27 Nov, dilaporkan Sabtu 28 Nov.
- Skor Jia Shin (brief 25): AP/AFP/GoldenSkate menulis 219.02 (75.31 + 143.71);
  satu sumber Korea (AJU Press) menulis 220.84 (75.31 + 145.53). Gambar
  memakai 219.02.
- Riset dikunci 21:00 UTC 28 Nov 2026 (gelombang cek ulang 20:30 dan 21:00 UTC
  untuk berita larut AS/Eropa); revisi 1 diverifikasi ulang 29 Nov ~04:30 WIB,
  revisi 2 diverifikasi ulang 29 Nov ~05:30 WIB (lihat bagian REVISION 2 di
  news-2026-11-28.md). Pengganti brief yang sempat dipertimbangkan tapi
  DITOLAK karena tanggalnya 27 Nov: tabrakan sayap American Airlines di
  Reagan, rugbi Irlandia 38-14 Australia, pencarian tambang Indonesia
  dihentikan.

## Lisensi

MIT — lihat `LICENSE`.
