[Home](../README.md) / `scripts/`

# Generation & Maintenance Scripts (`scripts/`)

Full reproducible Python & Node.js pipeline used to build, generate, audit, and document the library.

| Script | Purpose |
|---|---|
| [`requirements.txt`](requirements.txt) | Python dependency (`edge-tts`) |
| [`import_sources.py`](import_sources.py) | Downloads & caches canonical Quran (Uthmani), Nawawi/Qudsi Hadith, and Hisn al-Muslim texts in `data/cache/` |
| [`build_expansion.py`](build_expansion.py) | Idempotently builds all v2.0 expansion pack entries into `catalog.json` |
| [`generate_audio.py`](generate_audio.py) | Async studio male Arabic MP3 generator (`ar-SA-HamedNeural`) |
| [`rebuild_catalog.mjs`](rebuild_catalog.mjs) | Validates MP3s on disk, adds `sha256` & `ffprobe` metadata, rebuilds `catalog.json` and `catalog.min.json` |
| [`audit_audio.py`](audit_audio.py) | Audits every track for missing, unreadable, too-small, or suspiciously fast/truncated audio |
| [`build_readme.py`](build_readme.py) | Regenerates the root `README.md`, `llms.txt`, and all folder `README.md` indexes |

---

> **Notice**: All audio tracks are generated automatically using Python scripts (`edge-tts`), so errors, mispronunciations, or mis-audio can happen. Please verify carefully and **create a Pull Request** for any fixes.

**License**: Public Domain ([CC0 1.0 Universal](../LICENSE)) — 100% free for all uses and all users, no copyright.  
*May Allah ﷻ accept this work on behalf of Yasin Ullah with 'afiyah. Ameen.*
