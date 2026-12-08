# CANDIDATES — Scene-Locked: The Milo Animation Formula

Papan: u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d ($2, 3 paid,
gate entry.txt 1–1000 karakter, juri pairwise z-ai/glm-5.3-flash, 3 anchors + 3 Swiss
+ playoff top-5). Benchmark: papan kembar sponsor sama
(u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804, resolved 7 Des 2026):
juara 85,96%, rank-3 75,93%, rank-10 72,81%; rank 3–12 semua 991–999 byte.

Duel pairwise memakai 5 kriteria juri papan INI secara berurutan:
(1) formula prompt scene-by-scene, on-subject; (2) character lock; (3) sound lock
(hujan + hum lentera); (4) workflow/tool chain/settings konkret; (5) visual quality
(lighting/warna/kamera koheren). Di antara yang lolos, pilih yang terpadat + paling
bisa diulang besok.

## 10 kandidat (5+ struktur berbeda — K1-A)

### #1 Scene-table + LOCK verbatim — PEMENANG
Struktur A. LOCK karakter ditempel verbatim ke tiap scene prompt; 5 adegan S1–S5
satu baris (shot + aksi + cahaya + kamera); SOUND dengan dB/Hz/bpm; LOOK palet hex;
PIPELINE Pika 2.2 + ElevenLabs + CapCut + handoff last-frame + drift=regen.
Kekuatan: kriteria 1 sebagai tulang punggung; semua kriteria bernilai konkret.

### #2 Continuity bible — FINALIS #2
Struktur B. Character sheet + seed 421337 + last-frame chain + palette numbers +
scene checklist. Kekuatan: lock kuat, gaya pemenang papan kembar ("CONTINUITY
BIBLE", rank 4). Kelemahan: scene jadi checklist, bukan prompt per scene —
kriteria 1 lebih lemah dari #1. Duel #1 vs #2: #1 menang di kriteria 1.

### #3 Prompt-template berslot [CHAR][SOUND][LIGHT][CAM] — FINALIS #3
Struktur F. Satu template dengan 4 slot, diisi per scene (5 baris pengisian).
Kekuatan: elegan, jelas bisa ditempel ke model. Kelemahan: aksi per scene kurang
konkret (slot menampung kata, bukan kalimat aksi); kamera & suara terkompresi.
Duel #1 vs #3: #1 menang di kriteria 1 + 5 (aksi & kamera per scene eksplisit).

### #4 Pika 2.2 Ingredients (10 ref image) — ELIMINASI
Struktur C. Memimpin dengan tool (ingredients Milo+lantern+umbrella di tiap scene
call). Ini struktur entry kembar kita (tidak pernah disubmit). Kelemahan di papan
INI: kriteria 1 juri menuntut scene-by-scene dulu — tool-first kalah dari
scene-first (#1) di kriteria pertama yang diperiksa. Duel #1 vs #4: #1 menang
kriteria 1.

### #5 Three-bars musikal (Rain / Lantern / Glow) — ELIMINASI
Struktur D. Tiga gerakan musik mengikuti busur cerita. Kekuatan: sound lock
sangat kuat, judul pemenang rank-2 papan kembar ("Three Bars"). Kelemahan: 5 adegan
terkompresi jadi 3; karakter & kamera tipis; kriteria 2 & 5 kalah dari #1.

### #6 Shot-list storyboard (wide→close→insert→wide) — ELIMINASI
Struktur G. Bahasa kamera memimpin tiap adegan. Kekuatan: kriteria 5 kuat.
Kelemahan: tanpa sound lock (kriteria 3 kosong) dan tanpa workflow konkret
(kriteria 4 tipis). Duel #1 vs #6: #1 menang kriteria 3.

### #7 Sound-first (rain bed + hum + skor) — ELIMINASI
Struktur H. Audio memimpin, visual mengikuti audio. Kekuatan: kriteria 3 paling
kuat. Kelemahan: scene & karakter jadi pelengkap — kriteria 1–2 kalah dari #1.

### #8 Minimal paste-block (satu paragraf LOCK, tanpa tool) — ELIMINASI
Struktur I. Hanya template teks, tanpa tool chain. Kelemahan: tanpa workflow/
settings (kriteria 4 kosong) — kalah dari formula lengkap mana pun, sesuai
hukuman juri. Duel #1 vs #8: #1 menang kriteria 4.

### #9 Two-anchor lock (karakter + cahaya saja) — ELIMINASI
Struktur J. Dua jangkar: karakter & cahaya. Gaya pemenang rank-6 papan kembar
("Two-Anchor Lock"). Kelemahan: suara tidak dikunci (kriteria 3 kosong) —
di papan INI hum lentera disebut eksplisit di kriteria 3. Duel #1 vs #9: #1
menang kriteria 3.

### #10 QC-gate formula (4 cek lock per scene, drift=regen) — ELIMINASI
Struktur E. Tiap scene harus lolos 4 cek lock; gagal = regen. Kekuatan: aturan
QC jelas. Kelemahan: ini gerbang pemeriksaan, bukan formula prompt — tidak memberi
template yang bisa ditempel ke model (kriteria 1 lemah). Duel #1 vs #10: #1
menang kriteria 1.

## Hasil duel (ringkas)

- Semifinal: #1 > #2 (kriteria 1: prompt per scene vs checklist); #1 > #3
  (kriteria 1 + 5: aksi & kamera eksplisit); #2 > #3 (lock & rantai lebih konkret).
- Finalis: #1, #2, #3. Pemenang: **#1 Scene-table + LOCK verbatim**.
- Alasan menang (bukan "paling pintar"): satu-satunya kandidat yang menaruh
  kriteria juri #1 sebagai tulang punggung (5 adegan berurutan, satu baris prompt
  per adegan), sambil memenuhi kriteria 2–5 dengan angka (seed 421337, −18 dB,
  220 Hz, 72 bpm, hex #2B4A6F/#FFB347, 1080p24, motion 5/10) dalam ~995 karakter.
