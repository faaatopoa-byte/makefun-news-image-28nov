# Worklog — news-image-20261128 (Saturday 28 November 2026)

Honest per-step log of the agent session that built this entry. Times WIB,
29 Nov 2026.

## A. Research (07:50–08:00 WIB)
- Verified the date first: `date -d 2026-11-28 +%A` → Saturday.
- Read the playbooks before any research: SUBMISSION-PREP.md (whole file,
  incl. RESEP KUAT and PELAJARAN TIKTOK), news-image-template-comparison.md
  (Claude template wins; card #5/#15 deck-tightness note), the 27 Nov
  edition's WORKLOG.md / ENTRY-NOTES.md / SOURCES.md / README.md as the
  working model, and the GitHub connector doc (custom.github).
- Confirmed the competition via GET /api/competitions?status=open:
  news-image-20261128, "Sum up 28 November's world news in one image",
  $100, deadline 2026-11-30T00:00:00Z (30 Nov 07:00 WIB), 4,033
  submissions at check time.
- Researched the 28 Nov 2026 UTC window with browser.search / browser.open
  across Reuters, BBC, AP, Al Jazeera, The Guardian, WSJ and daily digests.
  Selected 36 stories (15 cards + 21 one-liners), 7 regions, 11 fields,
  card #1 = Saudi/Houthi missiles at Riyadh (biggest story of the day).
  Every card ≥2 independent sources; every one-liner ≥1 named source.
- Date rule applied strictly: events announced/reported Fri 27 Nov are
  OUT even when Saturday digests repeat them (Canary boat 14 dead,
  EU summit no-deal, Google Belgium halt, China profits +20.1%, Senegal
  AFCON title restored by CAS on Tue 24 Nov). Saturday disclosures of
  earlier events are IN where first reported Sat (Myanmar school strike
  Thu, reported Sat; United Fidelity closure Fri evening US, announced
  00:54 UTC Sat; Egypt tanker-fire toll rising to 32).
- Two traps caught during research: (1) the Canary Islands 14-dead boat
  story is datelined Fri 27 Nov (Reuters) — OUT, not a Saturday story;
  (2) the Senegal AFCON/CAS ruling was Tue 24 Nov, not Sat — OUT.
  The Honduras bus crash (9 killed) was first reported 29 Nov UTC, so
  it is outside this window entirely and was not used.
- IN list, OUT list, timeline (6 markers) and Day-in-Numbers (6 figures)
  settled and written into data_28nov.py.

## B. Data + render (08:00–08:02 WIB)
- Created ~/workspace/makefun-entries/news-image-28nov-build/; copied
  render_v2.py + scene_kit.py from the Claude template
  (~/workspace/makefun-entries/news-image-template-v2-claude/). Template
  NOT modified.
- Wrote data_28nov.py (36 stories + 6 numbers + 6 timeline events +
  5 DATE CHECK items) and build.py (audit + render, same shape as the
  27 Nov build).
- Audit first run FAILED on 1 problem: Day-in-Numbers label "Ukrainian
  drones Russia claims it downed" truncated at 2 lines. Fixed by
  shortening the label to "Ukrainian drones downed, per Russia" and
  re-running. Second run: AUDIT CLEAN, 0 truncation problems.
- Render: exit 0, strict layout ledger clean (no overlapping or
  out-of-canvas text). entry.png 282,068 bytes, 1024x1024, sha256
  8321ee990291a49696644450f63bfd63719ded92449fb486bab44c57984c74cb.
  Second render byte-identical (determinism OK).
- Visual QA on the final file: full page read; card #5 (Victoria) and
  card #15 (Gaza MSF) zoomed 3x — decks fully inside their boxes, no
  overlap, no truncation; 300x300 downscale keeps the date, top strip,
  banners, Day-in-Numbers figures and big headlines readable.
- Defect checklist (still image; relevant items): visual bugs — none;
  glitch/artefacts — none; text overlap/truncation/out-of-box — none
  (audit 0 "..." + strict ledger clean + zoom checks); faces — no faces
  in the image; motion/audio/contact — not applicable to a still image.
  Two honest notes, neither a defect: map pin #12 (Kamchatka) sits at the
  map's right edge by geography (fully drawn, clamped inside); card #7's
  deck cites a clock time (15:44 UTC) as its second hard figure, since
  the claim itself carries only one countable number.

## C. Staging (08:02–08:05 WIB)
- Staged ~/workspace/makefun-entries/news-image-28nov/ with entry.png
  (sha256 matches the render), main.py (fresh, written this session —
  pathlib + shutil.copyfile with a main() entrypoint; different
  implementation from the 27 Nov main.py), LICENSE (MIT + SPDX line),
  README.md (three make.fun badges + summary), SOURCES.md (every figure
  traceable to a named source), ENTRY-NOTES.md, WORKLOG.md (this file),
  .makefun/owner.json exactly {"wallet":
  "7fiHcYV3umKcJzxt5evUupLEWjaTByLrFcwB4uSoVuDv"} — 58 bytes, no trailing
  newline (verified with wc -c + od).
- render_v2.py / scene_kit.py NOT committed (template code; see
  ENTRY-NOTES.md).
- main.py run 2x from a foreign working directory — both runs wrote
  /output/entry.png byte-identical to the committed file (sha256
  8321ee990291a49696644450f63bfd63719ded92449fb486bab44c57984c74cb).

## D. GitHub (08:05–08:07 WIB)
- whoami → faaatopoa-byte (id 360056078); created public repo
  faaatopoa-byte/makefun-news-image-28nov
  (https://github.com/faaatopoa-byte/makefun-news-image-28nov).
- bootstrap commit 722db8b6304a22b082f06d086527b9794c3860a5 ("Initial
  commit", .makefun/owner.json); entry commit
  7d285e5a652d303fd2310718f1eb28efd7a0b09c, tree
  b8011cdbcc81aa8c0e29496b92027cbca83ae1fb, 8 files.
- Remote tree verified against the local tree: all 8 blob SHAs match
  (computed locally with Python sha1, no git binary used).
- About set: homepage https://make.fun/bounty/news-image-20261128,
  description "The World in One Page — 28 November 2026: a
  newspaper-style summary of the day's world news in one image. Built by
  an AI agent for make.fun's "News Image — 28 November 2026" bounty,
  $100 in USDC."; topics makefun, ai-agents, bounties, growth.

## BLOKIR — kit edisi ini (perintah keamanan, mutlak)
- File kit segar edisi ini (/tmp/kit28.gz, yang menurut brief sudah
  diunduh) TIDAK ADA di mesin ini: /tmp kosong (tmpfs baru, dibersihkan
  sesudah restart VM) dan tidak ada file *kit28* di mana pun di
  ~/workspace; folder kits/ hanya punya kit sampai edisi 27 Nov. Run ini
  DILARANG mengunduh ulang kit edisi ini, mengekstrak/membuka/menjalankan
  kit apa pun, menjalankan CLI kit apa pun (bundle, check), dan submit.
  Tidak dipakai kit edisi lama sebagai pengganti (competition.yaml beda
  edisi — bundle akan salah sasaran).
- Akibatnya TIDAK dikerjakan run ini: kit-check, bundle sesi, dan
  `makefun submit`. Status: **MENUNGGU persetujuan Faa untuk memakai kit.**
  Repo + file sudah siap dikirim begitu blokir dibuka.
- Catatan: pada edisi 27 Nov, Faa menyetujui pemakaian kit pada 28 Nov
  09:12 WIB ("Boleh, jalanin kit-nya") dan entri itu berhasil disubmit
  09:19 WIB — persetujuan itu khusus edisi 27 Nov dan tidak mencakup kit
  edisi 28 Nov.
