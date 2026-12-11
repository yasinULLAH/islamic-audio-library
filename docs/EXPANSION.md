# v2.0 Expansion Packs

This document describes how the library grew from **340** to **986+ tracks** and
how every new track is produced. The full machine-readable index lives in
`catalog.json`; this file explains provenance and regeneration.

## Pack summary

| Pack | Category | New tracks | Text source |
|---|---|---:|---|
| Quran & Juz Amma | `quran-short` | 43 | AlQuran Cloud, Uthmani edition |
| 40 Rabbana | `duas` | 40 | AlQuran Cloud (Arabic + EN/UR/ID) |
| Ruqyah & healing | `ruqyah` | 12 | Curated authentic supplications |
| Hisn al-Muslim | `adhkar` | 251 | `rn0x/Adhkar-json` (Hisn al-Muslim corpus) |
| Nawawi 40 | `hadith` | 42 | `fawazahmed0/hadith-api` (`ara-nawawi`) |
| Qudsi 40 | `hadith` | 40 | `fawazahmed0/hadith-api` (`ara-qudsi`) |
| Durood & Salawat | `durood` | 12 | Bukhari/Muslim + labelled popular forms |
| Tasbihat | `tasbih` | 18 | Bukhari/Muslim and standard dhikr |
| Aqeedah basics | `aqeedah` | 6 | Sahih Muslim / Ahl al-Sunnah creed |
| Everyday phrases | `phrases` | 18 | Quran and authentic hadith |
| Names with meanings | `asma-ul-husna` | 99 | Derived from the existing 99 name records |
| Kids 3× editions | `kids` | 50 | Derived from short existing tracks |
| Seasonal duas | `seasonal` | 15 | Curated authentic supplications |

## Canonical text pipeline

1. `scripts/import_sources.py` downloads and caches:
   - all 114 Uthmani surahs plus multilingual editions from `api.alquran.cloud`
   - `ara-nawawi` / `eng-nawawi` and `ara-qudsi` / `eng-qudsi` from
     `fawazahmed0/hadith-api`
   - the complete Hisn al-Muslim JSON from `rn0x/Adhkar-json`
2. `scripts/build_expansion.py --pack all` builds catalog entries. It is
   idempotent: existing ids and files are never duplicated.
3. `scripts/generate_audio.py` renders every missing MP3 with
   `ar-SA-HamedNeural` at `-8%` (kids tracks use `-20%`).
4. `scripts/rebuild_catalog.mjs` validates the files, adds `sha256`,
   `durationSeconds`, bitrate and sample-rate metadata, and rebuilds
   `catalog.json` + `catalog.min.json`.
5. `scripts/build_readme.py` regenerates the README index and `llms.txt`.

## Faithfulness rules

- Quranic Arabic is never typed by hand; it comes from the Uthmani edition.
- Hadith Arabic and English come from the cached dataset. The narrator chain and
  takhrij are removed from the **recited** text (`arabic`) and preserved in
  `fullText`.
- Hisn al-Muslim text is used as provided, with instructional brackets removed.
- Popular Salawat that have no direct narration are explicitly labelled
  `Popular Salawat — widely recited, no direct hadith narration`.
- **Automated audio disclaimer**: All MP3s are generated with automated Python
  scripts (`edge-tts`), so audio errors or mispronunciations can occur. Please
  verify tracks carefully and **open a Pull Request** for any fixes.
- **License**: Released into the Public Domain under **CC0 1.0 Universal**
  (completely free for all uses and all users, no copyright).
- See `docs/VERIFICATION.md` before publishing a derived app.

*May Allah ﷻ accept this work on behalf of Yasin Ullah with 'afiyah. Ameen.*
