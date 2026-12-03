# news-image-20261203 — Build + Verifikasi

**File:** `news-image-20261203.png` (1600×2250 px, PNG, 286 KB)
**Skrip build:** `build_news_image.py` (reproducible) + `worldmap.py` (grid peta dunia)
**Render 300px:** `news-image-20261203_300px.png`
**Status:** SELESAI + TERVERIFIKASI SYE — KOREKSI #5 DITERAPKAN (24→25, rebuild 3 Des ~09:27 WIB; gambar revisi siap dikirim ke Sye untuk verifikasi ulang) — BELUM SUBMIT (persetujuan Boss "y submit" 09:19 WIB sudah ada; submit diurus Sye setelah verifikasi ulang lolos)

## Standar (dari email Sye 3 Des 09:01 WIB)
- 34 stories (rentang 29–35 ✅) · 2 kolom (17+17 ✅) · map selebar penuh (100% ≥ 35% ✅)
- Panel date-check ✅ (footer) · color chips ✅ (legenda 6 kategori + jumlah)
- Uji 300px WAJIB ✅ (lihat bawah)

## Isi — 34 stories
Kategori: Politics 13 · War & Security 8 · Tech & AI 4 · Business 4 · Culture 2 · Disaster 3.
Tanggal: 27 bertanggal 3 Des 2026 · 7 bertanggal 1–2 Des (Buffett 1 Des; Kim, Trump-drugs,
Schumer, Pentagon, Yen, Cape Town 2 Des) — semuanya peristiwa yang masih memimpin liputan 3 Des.

1. Warren Buffett, 96, dies — tributes pour in (Business, 1 Dec)
2. Michael Caine dies at 93, Oscar winner (Culture, 3 Dec)
3. Kim's first state visit to China in 15 years (Politics, 2 Dec)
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
29. Senegal: TikTok must pull migrant-boat clips (Disaster, 3 Dec)
30. 122 bodies found in Cape Town funeral probe (Disaster, 2 Dec)
31. PNG rejects Bougainville independence bid (Politics, 3 Dec)
32. Peru candidate survives shooting in car (Politics, 3 Dec)
33. Paraguay ex-first lady charged in bank crash (Politics, 3 Dec)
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
1. **Korban serangan Rusia di Ukraina: 24 vs 25 — TERJAWAB 3 Des 09:24 WIB (verifikasi Sye).** Angka benar = **25** (BBC memperbarui artikelnya 2 Des 21:44 UTC jadi "25 killed in Russian attacks across Ukraine"; rincian wilayah Kyiv 10 + Kharkiv 6 + Zaporizhzhia 4 + Odesa 3 + Poltava 1 + Slovyansk 1 = 25; 24 adalah angka resmi awal Mendagri Ukraina). Gambar sudah diperbaiki 24→25 + rebuild (~09:27 WIB), terverifikasi visual. Sisa: kirim gambar revisi ke Sye → verifikasi ulang (minimal headline #5) → submit.
2. **Michael Caine wafat di 93** — dilaporkan 2 sumber agregator 3 Des (JagranJosh +
   hasil pencarian sports/tech); bukan dari BBC/Reuters langsung. Perlu cek Sye
   sebelum submit bila ragu.
3. **Kim Jong Un**: kunjungan dimulai 2 Des, dilaporkan berakhir 3 Des — tanggal
   di gambar: 2 Dec (kelompok 1–2 Des). Akurat sebagai "2–3 Des".
4. **Peta**: grid dot equirectangular buatan sendiri (bukan shapefile resmi) —
   bentuk benua dikenali (dicek visual), tapi ini peta bergaya, bukan peta presisi.
   Marker Washington DC (7 story) ditaruh melingkar di sekitar DC + dijelaskan
   di caption; marker Delhi #25 sedikit terdorong ke selatan India.
5. **Deadline submit: Sabtu 5 Des 2026 07:00 WIB** (dari email Sye). Hadiah pot $100,
   50 tempat dibayar. Submissions ~2.516 (cek 08:57 WIB).
6. TIDAK dilakukan: submit, kirim ke Sye, hubungi Boss/Sye — laporan ini untuk Moni.
