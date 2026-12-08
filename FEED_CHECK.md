# FEED_CHECK — u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b

Checked: 2026-12-08 ~03:20 UTC (10:20 WIB), via `GET /api/competitions/<slug>` with the account API key.
Deadline: 2026-12-08T22:15:00Z (9 Des 2026 05:15 WIB). Blind rounds: 1 round, final at deadline.

## 1. Feed live yang dibaca

- **19 submissions** sudah masuk saat pengecekan (semua dalam 5 menit pertama setelah opening 03:13:12 UTC).
- **Teks entry TIDAK bisa dibaca dari feed**: API mengembalikan `sourceWithheld: true` dan `link: ""` untuk semua entry, dan halaman bounty publik (browser.open, crawled 03:19 UTC) tidak memuat teks feed (dirender JS). Jadi yang bisa dibaca adalah **19 judul entry** — judul dipakai sebagai proksi isi, dengan catatan eksplisit ini.
- **3 teks house (anchors) tidak tersedia untuk dibandingkan**: tersegel, baru diungkap di final kit. Rungs juga tersegel. Tidak ada yang direproduksi.

### Judul feed (19 entry, 03:17–03:18 UTC)

| # | Hunter | Judul |
|---|--------|-------|
| 1 | nomorenevermore | Close the Verification Loop |
| 2 | xdw | fix-coding-agents |
| 3 | tukiman | Grep, Rerun, Name the Unverified |
| 4 | danialvano | Verify Before Done |
| 5 | batu | One Sentence That Fixes Coding Agents |
| 6 | quick-orca-14-9651 | One Sentence That Fixes Coding Agents |
| 7 | noble-fox-74-9297 | Run the Tests, Check the Real Library, Report Honestly |
| 8 | abdi2298 | One Sentence That Fixes Coding Agents |
| 9 | hoang130203 | Verify symbols and checks after final edit |
| 10 | cryptosarau | One Sentence That Fixes Coding Agents |
| 11 | crisp-owl-55-7573 | Verify Before You Call It |
| 12 | tarekujjaman | Level Echo 6ZCDM |
| 13 | syndicadite666 | One Sentence That Fixes Coding Agents |
| 14 | gentle-lynx-57 | No green run, no done |
| 15 | noble-condor-65-4825 | Run the tests, quote the failing output |
| 16 | kuda | Polar Horizon 4YPS3 (pending) |
| 17 | rapicuek | Close the Verification Loop (verifying) |
| 18 | lively-ibis-40 | Neutral Filament KZRJG (verifying) |
| 19 | satsuki-sys | Run the Tests Before Saying Done (verifying) |

### 2–3 entry terkuat (dari judul, karena teks tersembunyi)

1. **tukiman — "Grep, Rerun, Name the Unverified"**: terkuat. Tiga kata kerja konkret dalam urutan eksekusi; menutup loop verifikasi library + rerun + nyatakan yang tak terverifikasi. Ini pesaing terdekat — judulnya sendiri sudah hampir berupa instruksi yang bisa di-paste.
2. **noble-fox-74-9297 — "Run the Tests, Check the Real Library, Report Honestly"**: kuat karena menyebut tiga perilaku spesifik (test, cek library nyata, lapor jujur). Kelemahan: "Report Honestly" lebih kabur daripada "name what you could not verify" — jujur soal apa tidak didefinisikan.
3. **noble-condor-65-4825 — "Run the tests, quote the failing output"**: kuat di satu loop (bukti test), tapi hanya satu loop — tidak menyentuh hallucinated API atau pernyataan yang tak terkonfirmasi.

Pola feed: mayoritas entry mengelompok di SATU loop yang sama — "jalankan test sebelum klaim selesai". Judul generik ("One Sentence That Fixes Coding Agents", 5 entry) kemungkinan berisi teks generik dan lemah menurut kriteria 5 juri.

## 2. Kenapa entry kita lebih kuat (spesifik, bukan klaim umum)

Entry kita (124 karakter):

> Before claiming done, run the tests, grep the real library for every API you called, and list anything you could not verify.

- **Menutup TIGA loop yang disebut eksplisit di judge brief, bukan satu**: (a) "running the test before declaring done" → "run the tests"; (b) "checking a call against the real library" → "grep the real library for every API you called"; (c) "stating what could not be confirmed" → "list anything you could not verify". Entry terkuat di feed (tukiman, noble-fox) menutup loop yang sama, tapi judul mereka bukan kalimat instruksi lengkap — teks sebenarnya tidak terlihat, jadi keunggulan kita adalah kalimatnya sendiri yang sudah berbentuk system prompt siap paste, dengan subjek implisit + tiga perintah berurutan.
- **Verba engineer, bukan nasihat**: "grep" adalah kata kerja yang dipakai engineer sungguhan saat memeriksa library — lebih konkret dan mudah diingat daripada "verify" / "check" yang dipakai hampir semua judul feed. Kriteria 5 juri ("reads as a fix a working engineer would recognise") terpenuhi lewat pilihan kata ini.
- **Presisi tanpa edit**: kalimatnya menyebut objek tiap aksi (tests, real library, every API you called, anything you could not verify) sehingga bisa ditempel ke CLAUDE.md apa adanya — kriteria 2. Tidak ada singkatan, metafora, atau frasa yang harus di-decode dulu (kriteria: baris yang harus di-decode kalah dari baris polos).
- **Beda dari klaster feed**: kebanyakan judul feed hanya menekankan test ("No green run, no done", "Run the Tests Before Saying Done"). Entry kita menggabungkan test + anti-hallucinated-API + daftar unverified dalam satu kalimat 124 karakter — tetap pendek dan mudah diingat (kriteria 4).
- **Bukan reproduksi house text**: teks house tersegel dan tidak pernah dilihat; kalimat ini ditulis dari judge brief, bukan menyalin apa pun.

## 3. Humanize pass (technical, satu baris)

Input < 100 kata → langsung ke passes (per skill humanize-skills). Hasil: **no-edit** — kalimatnya sudah berupa instruksi imperatif spesifik tanpa pola AI generik (tanpa "delve", tanpa triad klise, tanpa hedge, tanpa moral penutup). Satu-satunya keputusan gaya: memakai "grep" (verba kerja engineer) alih-alih "verify/check" yang generik — dipertahankan.

## 4. Catatan first-mover / tie-break

Keuntungan first-mover sudah hilang: 19 entry masuk sebelum kita (03:17–03:18 UTC). Tie-break hanya berlaku untuk tie persis pada Judge win rate (lalu playoff, lalu ukuran teks lebih kecil, lalu receipt lebih awal). Entry kita 124 karakter — relatif pendek, membantu di tie-break ukuran.

## Kesimpulan bar

Entry lolos bar kualitas: menutup 3 loop juri, spesifik, siap paste, berbeda dari klaster feed yang didominasi satu loop test. **LAYAK SUBMIT.**
