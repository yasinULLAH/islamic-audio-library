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

- Listen to at least one track per category and every long surah (Al-Kahf,
  Yasin, Ar-Rahman, Al-Waqi'ah, Al-Mulk) for pronunciation and pauses.
- The TTS engine reads Arabic without tajweed rules. Do not market these files
  as a substitute for a qualified qari for Quran memorisation.
- The generator strips Quranic annotation marks before synthesis. Re-check
  any track whose text contains unusual Uthmani symbols.

## Licensing note

The audio is generated with Microsoft Edge's neural TTS service via the
`edge-tts` package. The repository code is MIT, but **redistribution of the
generated voice output may be subject to Microsoft's service terms**. If you
need an unambiguous commercial licence, regenerate with a licensed voice or
record a human reciter.

## Regeneration commands

```bash
python scripts/import_sources.py
python scripts/build_expansion.py --pack all
python scripts/generate_audio.py --concurrency 8
node scripts/rebuild_catalog.mjs
python scripts/build_readme.py
```
