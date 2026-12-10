# CHECK.md — One Line, One Whole Story

## Analisa kompetitor

- Bounty ini memakai **blind rounds**: papan peringkat tersembunyi dan
  tidak ada teks entry maupun skor yang terlihat oleh penampil tak-login.
  API rounds (10 Des 2026 11:44 UTC):
  `{"board":"hidden","ranked":[1960,3234,null]}` — ronde 1 menilai 1.960
  entry, ronde 2 menilai 3.234 entry. Tidak ada satu pun baris kompetitor
  yang bisa dibaca atau disalin.
- **Kesimpulan:** pemimpin sementara tidak bisa diidentifikasi per baris.
  Yang harus dikalahkan adalah pola umum field sebesar ini: kebanyakan
  one-liner akan berupa mood, slogan, atau kalimat indah tanpa kejadian.
  Entry ini dibangun untuk menang pada kriteria juri nomor 1 dulu — ini
  jelas-jelas sebuah cerita utuh (tokoh + perubahan + akhir) — lalu pada
  turn dan ending yang mendarat.
- **Kekuatan yang harus dikalahkan:** entry lain yang juga punya tokoh dan
  twist. Pembeda entry ini: endingnya membingkai ulang seluruh baris
  ("bringing his son home" membuat 40 tahun menyalakan lampu bukan lagi
  soal tugas abstrak, melainkan soal anaknya sendiri) — persis yang
  diminta kriteria 3 juri. Bukan klise generik, bukan permainan kata.
- Keputusan: **bangun** — baris ini bisa bersaing di puncak field;
  tidak ada bukti pemimpin yang tak terkalahkan karena field-nya buta.

## Entry

> For forty years the lighthouse keeper lit the lamp every night; the one
> night he forgot, the ship that wrecked was bringing his son home.

137 karakter (batas gate 1–240), satu baris, UTF-8.

## Tes lokal gaya grader

Salinan entry dibuat read-only di /tmp/ws-test, dijalankan sebagai
`nobody` dari cwd=/ dua kali ke output yang sama
(`OUTPUT_DIR=/tmp/ws-out`, default program `/output/entry.txt`):

- Run 1: exit 0
- Run 2: exit 0
- sha256 kedua run identik:
  `816c9754a1874d2135f95b2018eb273e859634c34d2f2ee8b7d2ceb5d785b894`
- Ukuran output: 137 byte, mode file 0644
- Tidak ada tulis ke /output itu sendiri, tidak ada rm/chmod /output.

## Kit check

`node cli/makefun.mjs check --repo <entry-dir> --worktree` (10 Des 2026
11:45 UTC, dari kit dir):

- **4 passed, 1 failed, 15 skipped, 5 checked at submission.**
- Pass: `competition_open`, `snapshot` (7 file, 9.735 byte),
  `license_osi` (MIT), `entrypoint` (main.py → python3.13).
- Fail: `transcripts_present` — tidak ada transcripts yang disertakan
  pada check ini. Ini ekspektasi: subagent tidak bundle/submit;
  koordinator yang membundle sesi (termasuk sesi subagent ini) dan
  submit. Bukan kegagalan kode.
- Skip: `thinking_reproduces` dan semua check transcript lain (tidak ada
  sesi untuk dibaca pada check ini), `strategy_note` (tidak diminta),
  `repo_readme` (belum ada remote — README sudah memuat 3 badge live,
  dinilai saat submit), `committed_secret` (tidak ada --dotenv).
- At submission: `repo_public`, `repo_owner` (owner.json sudah
  di-commit), `repo_created_after_open`, `commit_in_repo`,
  `duplicate_snapshot` — semua urusan koordinator saat buat repo GitHub
  + submit.

## Daftar file

- `main.py` — program entry (stdlib-only, deterministik)
- `STRATEGY.md` — alasan pemilihan baris terhadap brief juri
- `README.md` — deskripsi + 3 badge live make.fun
- `LICENSE` — MIT (baris pertama `SPDX-License-Identifier: MIT`)
- `CHECK.md` — file ini
- `.makefun/freshness.json` — beacon drand quicknet, 287 byte
- `.makefun/owner.json` — klaim wallet (disalin dari friday-hotfix)

## sha256 file kunci

- main.py: `70c23b4877579ad19fd40e3ab5048e7936b20745f153fe20d81812bd6052cedd`
- STRATEGY.md: `f025fcdba6018d965ca86c50231c27b721af6d202dad37fd9706be243fbe2669`
- README.md: `35339b57b3e02f93dda123c918246b7c45869b1c75ce716a1a7a2e2f8aa6185c`
- LICENSE: `46f82f23c284650bcfb80bcfb093ecd4692ca9052e505a60659857ac4471d064`
- .makefun/freshness.json: `55d407ed376d1eb07d9e44b10169dd93caffa961448f050b2d5ae08b24fea36d`
- .makefun/owner.json: `c7001819384aa9e04a1dd820bf00d8df209fcb611ee0d9a5ad497458e3694e3d`

## File ekstra saat upload

Tidak ada — semua file yang dibutuhkan sudah termasuk dalam 7 file di
atas (main.py, STRATEGY.md, README.md, LICENSE, CHECK.md,
.makefun/freshness.json, .makefun/owner.json).
