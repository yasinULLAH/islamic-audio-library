# Verification & Publishing Checklist

The library mixes **machine-imported canonical text** with **curated
supplications**. Before shipping a public app, review the following.

## Imported from canonical datasets (low risk)

- Quran 1–114 Arabic — `api.alquran.cloud`, `quran-uthmani` edition.
- 40 Nawawi and 40 Qudsi Arabic/English — `fawazahmed0/hadith-api`.
- Hisn al-Muslim Arabic — `rn0x/Adhkar-json`.

These still benefit from a spot-check against a printed Mushaf / published
Hisn al-Muslim edition, especially where the source dataset may use a different
recension or verse numbering.

## Curated by the project (review recommended)

Review these files in `data/expansion/` with a qualified scholar before broad
publication:

- `durood.json` — Salawat forms. The last four are marked as popular/devotional
  and have no direct hadith narration.
- `tasbih.json` — dhikr wordings and repeat counts.
- `aqeedah.json` — creed statements.
- `phrases.json` — everyday expressions.
- `seasonal.json` — Ramadan/Eid/Hajj/Friday supplications.
- `ruqyah.json` — healing supplications.

## Audio-specific checks

- **All audio is generated automatically by Python scripts (`edge-tts`)**, so errors, mispronunciations, mis-audio, or unexpected pauses can happen. Always watch out for errors and spot-check before publishing.
- Listen to at least one track per category and every long surah (Al-Kahf,
  Yasin, Ar-Rahman, Al-Waqi'ah, Al-Mulk) for pronunciation and pauses.
- The TTS engine reads Arabic without tajweed rules. Do not market these files
  as a substitute for a qualified qari for Quran memorisation.
- The generator strips Quranic annotation marks before synthesis. Re-check
  any track whose text contains unusual Uthmani symbols.
- If you find any broken, mispronounced, or incorrect audio or text, **please open a Pull Request** with the fix so everyone benefits.

## License & Public Domain Note

This repository is released into the **Public Domain under CC0 1.0 Universal** (see [`LICENSE`](../LICENSE)) — completely free for all kinds of uses for all users, with **no copyright, no restrictions, and no attribution required**. Note that the MP3 files were generated using Microsoft Edge's neural TTS service via `edge-tts`; if you want recordings by a human reciter or another TTS engine, you can regenerate them anytime using `scripts/generate_audio.py`.

*May Allah ﷻ accept this work on behalf of Yasin Ullah with 'afiyah. Ameen.*

## Regeneration commands

```bash
python scripts/import_sources.py
python scripts/build_expansion.py --pack all
python scripts/generate_audio.py --concurrency 8
node scripts/rebuild_catalog.mjs
python scripts/build_readme.py
```
