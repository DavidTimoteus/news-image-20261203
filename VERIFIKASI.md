# news-image-20261203 — Build + Verifikasi

**File:** `news-image-20261203.png` (1600×2250 px, PNG, 294.431 B)
**Skrip build:** `build_news_image.py` (reproducible) + `worldmap.py` (grid peta dunia)
**Render 300px:** `news-image-20261203_300px.png`
**Status:** v2.1 SELESAI + TERVERIFIKASI VISUAL (3 Des ~14:38 WIB, md5 `b7053a7d…`) — v2 dikirim ke Sye 14:26 WIB; verifikasi ulang Sye 14:36 WIB TIDAK LOLOS (2 perbaikan kecil + koreksi dokumen, lihat bawah); v2.1 sudah diperbaiki + re-render. BELUM SUBMIT (v1 DITAHAN per email Sye 13:33 WIB; submit v2 diurus Sye setelah verifikasi ulang lolos + persetujuan Boss). v1 tersimpan di `news-image-20261203_v1.png` + folder `news-image-20261203-submit/`.

## Standar (dari email Sye 3 Des 09:01 WIB)
- 34 stories (rentang 29–35 ✅) · 2 kolom (17+17 ✅) · map selebar penuh (100% ≥ 35% ✅)
- Panel date-check ✅ (footer) · color chips ✅ (legenda 6 kategori + jumlah)
- Uji 300px WAJIB ✅ (lihat bawah)

## v2 — perbaikan mock-judge (email Sye 3 Des 13:33 WIB, verdict: PERBAIKI DULU, submit v2; v1 DITAHAN)
- **#1 — Bingkai ulang #1/#2/#3 + footer hitung ulang:** #1 "Tributes pour in for Buffett, 96" (1 Dec, tetap); #2 "Caine, 93, mourned by film world" (3 Dec → **1 Dec**); #3 "Kim heads home as China visit ends" (2 Dec → **3 Dec**). Footer baru: "27 stories dated 3 Dec 2026 · 7 dated 1–2 Dec — Buffett + Caine died 1 Dec (today: tributes); Kim's visit ends 3 Dec (today: heads home)" — dihitung dari data akhir (27/7, net tidak berubah: −1 #2, +1 #3, −1 #29, +1 #30); lebar footer 1477px dari 1488px tersedia pada 23px — muat, mepet 11px, dicek visual tidak overflow.
- **#2 — Tukar 3 cerita (tetap 34):** #29 "Storm floods 20,000 Gaza tents" (Disaster, **2 Dec**, 34.5/31.5 — ganti TikTok Senegal); #30 "Europa Clipper flies by Earth tonight" (Tech, **3 Dec**, 0.0/0.0 — **TANPA marker**, filter di loop marker; dicek piksel: 0 px ungu di titik (0,0)); #33 "S. Korea upholds Kim Keon Hee 5-year term" (Politics, **3 Dec**, 126.97/37.55 — ganti bank crash Paraguay). Semua headline baru ≤46 karakter (maks 41). Kategori jadi: Politics 13 · War 8 · Tech 5 · Business 4 · Culture 2 · Disaster 2.
- **#3 (opsional) — Strip angka di bawah peta:** map_h 540→440; caption y756→y692; strip y704–788 lima sel: 25 killed across Ukraine · 224 dead off Mauritania · $96 Brent a barrel · 850 India house seats · 160 yen per dollar (angka dari data entry sendiri; semua sel muat 20px bold, dicek visual tidak tumpang tindih).
- **Verifikasi visual v2 (3 Des ~13:50 WIB):** gambar penuh dibaca langsung — #1/#2/#3, #29/#30/#33 benar; strip 5 sel rapi; footer satu baris penuh; legenda cocok; peta lebih pendek tapi marker tetap terbaca. Uji 300px: hierarki bertahan (judul–34–peta–strip–legenda–2 kolom); catatan jujur sama seperti v1 (headline individual ~5px).
- **File v2:** `news-image-20261203.png` 1600×2250, md5 `4c5a3c542c9a5f5e9b6ecbc40ef94661`; `news-image-20261203_300px.png` md5 `45b3e1aa372d1c22274bd08c5c0a8e94`; skrip `build_news_image.py` (v1 disimpan sbg `build_news_image_v1.py`); file sesi v1 `session-files/news-image-build-5183d01c.jsonl` (sesi dibuat 3 Des 02:04 UTC — dalam window kompetisi) + `muse-usage-03.jsonl`.
- **v2.1 — koreksi verifikasi ulang Sye (email 3 Des 14:36 WIB, v2 TIDAK LOLOS — 2 perbaikan kecil + koreksi dokumen):** (a) footer "ended 2 Dec" → **"ends 3 Dec"** (kunjungan Kim 1–3 Des, pulang 3 Des; cerita #3 di entry bertanggal 3 Des); (b) strip sel ke-5 "161 yen per dollar" → **"160 yen per dollar"** (angka 161 tidak ada di data cerita mana pun; headline #27 cuma "breaks 160/$"); (c) VERIFIKASI.md: ukuran file 294.434 B (bukan 286 KB — itu v1), hapus "BELUM DIKIRIM ke Sye", perbaiki "Hal yang belum pasti" #1/#2/#3. Yang lain semua PASS (3 cerita baru benar, total 34, Clipper tanpa marker terverifikasi dua lapis, determinisme byte-identik, 300px lolos, layout + chips benar). **File v2.1:** `news-image-20261203.png` 1600×2250, **294.431 B**, md5 `b7053a7dc1ae7e01e210ab7b1003e96c`; `news-image-20261203_300px.png` md5 `bf3966d194239030dcca06bf9db51cec`; footer + strip dicek visual langsung (footer "ends 3 Dec" ✅, strip "160 yen per dollar" ✅).
- **Sisa:** kirim paket v2.1 ke Sye (PNG baru + skrip + VERIFIKASI.md ini + file sesi) → verifikasi ulang Sye (visual footer + strip) → submit v2 sebelum **cutoff Round 1 19:00 WIB 3 Des** (submit tetap butuh persetujuan Boss — jangan biarkan Sye submit atas inisiatif sendiri). Deadline submit bounty sendiri: Sabtu 5 Des 2026 07:00 WIB.

## Isi — 34 stories
Kategori: Politics 13 · War & Security 8 · Tech & AI 5 · Business 4 · Culture 2 · Disaster 2.
Tanggal: 27 bertanggal 3 Des 2026 · 7 bertanggal 1–2 Des (Buffett + Caine 1 Des; Trump-drugs,
Schumer, Pentagon, Yen, Gaza 2 Des) — semuanya peristiwa yang masih memimpin liputan 3 Des.

1. Tributes pour in for Buffett, 96 (Business, 1 Dec)
2. Caine, 93, mourned by film world (Culture, 1 Dec)
3. Kim heads home as China visit ends (Politics, 3 Dec)
4. Putin, US envoys hold 5-hour Ukraine talks (War, 3 Dec)
5. Russian strikes kill 25; Kyiv embassy hit (War, 3 Dec) — diperbaiki 24→25 per verifikasi Sye 09:24 WIB (BBC update 2 Des 21:44 UTC: "25 killed in Russian attacks across Ukraine"; rincian wilayah = 25)
6. Rubio warns of 'unimaginable' spillover (War, 3 Dec)
7. NATO allies split on shooting down missiles (War, 3 Dec)
8. Germany plans €6.7bn space defence package (War, 3 Dec)
9. Estonia shuts Russia border indefinitely (War, 3 Dec)
10. Israel razes 6 settler outposts in West Bank (War, 3 Dec)
11. UN: grounds to believe war crimes in Lebanon (War, 3 Dec)
12. Trump clears Syria for US military aid (Politics, 3 Dec)
13. Hezbollah protests in Beirut, 2nd night (Politics, 3 Dec)
14. Trump: strike nations smuggling drugs to US (Politics, 2 Dec)
15. US war-powers vote looms over Venezuela (Politics, 3 Dec)
16. Senate passes Epstein files bill unanimously (Politics, 3 Dec)
17. Judge OKs $35m Epstein estate settlement (Politics, 3 Dec)
18. Schumer survives challenge, re-elected 38–12 (Politics, 2 Dec)
19. US funding expires 11 Dec; shutdown talks (Politics, 3 Dec)
20. Pentagon: China tested a space weapon (Tech, 2 Dec)
21. Nvidia chips reached China; Huang grilled (Tech, 3 Dec)
22. Lutnick to testify after subpoena threat (Tech, 3 Dec)
23. Dutch PM: ASML curbs 'extremely unwise' (Tech, 3 Dec)
24. India passes Delimitation Bill; 850 seats (Politics, 3 Dec)
25. India's GDP grows 7.9% in Q2 (Business, 3 Dec)
26. Brent tops $96 on Hormuz shipping fears (Business, 3 Dec)
27. Yen breaks 160/$ — weakest since July (Business, 2 Dec)
28. 224+ dead in Mauritania boat disaster (Disaster, 3 Dec)
29. Storm floods 20,000 Gaza tents (Disaster, 2 Dec)
30. Europa Clipper flies by Earth tonight (Tech, 3 Dec — tanpa marker)
31. PNG rejects Bougainville independence bid (Politics, 3 Dec)
32. Peru candidate survives shooting in car (Politics, 3 Dec)
33. S. Korea upholds Kim Keon Hee 5-year term (Politics, 3 Dec)
34. Oxford names 'slopaganda' Word of the Year (Culture, 3 Dec)

Sumber: Reuters (world news summary 3 Des), AP (via Night Watch), BBC (via Newsmriti),
USA TODAY (Lutnick/Nvidia), Financial Times (Buffett), JagranJosh/Education Times
(headline 3 Des), PINA (Bougainville). Semua dicek tanggal publikasi 3 Des 2026 (WIB).

## Uji 300px (WAJIB) — LOLOS dengan catatan jujur
Render 300×422 px dilihat langsung: judul "THE WORLD IN ONE IMAGE", tanggal,
angka "34", peta + marker warna, legenda color chips, dan struktur 2 kolom
**tetap terbaca/teridentifikasi**; baris-baris story tetap tegas (bukan blur).
Catatan jujur: tiap kata headline pada 300px berukuran ~5px — headline individual
hanya terbaca sekilas untuk yang terpendek; ini batas wajar infografik 34 story
di 300px. Hierarki (judul–peta–legenda–struktur) bertahan penuh.

## Hal yang belum pasti (jujur)
1. **Korban serangan Rusia di Ukraina: 24 vs 25 — TERJAWAB + SELESAI (verifikasi Sye 3 Des 09:24 WIB).** Angka benar = **25** (BBC memperbarui artikelnya 2 Des 21:44 UTC jadi "25 killed in Russian attacks across Ukraine"; rincian wilayah Kyiv 10 + Kharkiv 6 + Zaporizhzhia 4 + Odesa 3 + Poltava 1 + Slovyansk 1 = 25; 24 adalah angka resmi awal Mendagri Ukraina). Gambar sudah diperbaiki 24→25 + rebuild (~09:27 WIB), terverifikasi visual, dan Sye memverifikasi 25 di v1. Tidak ada sisa.
2. **Michael Caine wafat di 93 — TERJAWAB (Sye sudah memverifikasi di v1).** Tidak perlu cek ulang sebelum submit.
3. **Kim Jong Un — TERJAWAB.** Kunjungan 1–3 Des, pulang 3 Des; tanggal di gambar: **3 Des** (kelompok 3 Des). Footer diperbaiki "ends 3 Dec" per koreksi Sye 14:36 WIB.
4. **Peta**: grid dot equirectangular buatan sendiri (bukan shapefile resmi) —
   bentuk benua dikenali (dicek visual), tapi ini peta bergaya, bukan peta presisi.
   Marker Washington DC (7 story) ditaruh melingkar di sekitar DC + dijelaskan
   di caption; marker Delhi #25 sedikit terdorong ke selatan India.
5. **Deadline submit: Sabtu 5 Des 2026 07:00 WIB** (dari email Sye). Hadiah pot $100,
   50 tempat dibayar. Submissions ~2.516 (cek 08:57 WIB).
6. TIDAK dilakukan: submit, kirim ke Sye, hubungi Boss/Sye — laporan ini untuk Moni.
