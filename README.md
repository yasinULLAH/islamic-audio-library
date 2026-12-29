# 🎙️ Islamic Audio Library

**An open, offline-ready collection of 986 studio-quality male Arabic MP3 recitations (71.99 MB total, ~210 minutes) with full multilingual metadata — built for the Muslim ummah, web & mobile developers, PWAs, and AI chatbots.**

<p>
  <img alt="Tracks" src="https://img.shields.io/badge/tracks-986%20MP3s-0F766E?style=flat-square">
  <img alt="Size" src="https://img.shields.io/badge/total%20size-71.99%20MB-15803D?style=flat-square">
  <img alt="Voice" src="https://img.shields.io/badge/voice-ar--SA--HamedNeural%20(Male)-B45309?style=flat-square">
  <img alt="AI Ready" src="https://img.shields.io/badge/AI%20%26%20Chatbots-catalog.json%20%2B%20llms.txt-0F172A?style=flat-square">
  <a href="LICENSE"><img alt="License: CC0 1.0 Public Domain" src="https://img.shields.io/badge/license-CC0%201.0%20Public%20Domain-2563EB?style=flat-square"></a>
</p>

> [!WARNING]
> **Automated Python Audio Generation — Please Watch Out for Errors & Submit PRs**  
> All MP3 recitations in this library are generated automatically using Python TTS scripts (`scripts/generate_audio.py` via `edge-tts`). Because this is automated speech synthesis rather than a human Qari, **audio errors, mispronunciations, missing pauses, skipped/mismatched text, or non-tajweed Quran recitations can happen**. Please review tracks carefully before relying on them or publishing them in production apps.  
> **Found an error, wrong audio, or better text/recitation?** Please **create a Pull Request** (or open an Issue) with the fix so everyone in the ummah can benefit!

**Created & Curated by:** Yasin Ullah — Bannu Software Solutions, Pakistan  
**Originating Open Projects:** [Prophet Muhammad ﷺ Islamic Hub](https://github.com/yasinULLAH/prophet-birth) · [AnUmmati (NoorZikr)](https://github.com/yasinULLAH/AnUmmati)

---

## Why This Library Exists

Browser SpeechSynthesis (TTS) frequently fails silently on Arabic text or falls back to robotic non-Arabic voices on Windows, Android, and iOS. This repository solves that permanently by providing **clean, consistently named, pre-generated male Saudi Arabic studio MP3 files** paired with a **machine-readable multilingual catalog (`catalog.json`)** and **AI discovery manifest (`llms.txt`)**.

- **100% Male Saudi Arabic Studio Voice** (`ar-SA-HamedNeural`, calm respectful pacing)
- **Human-Readable Semantic Filenames** (e.g., `audio/asma-ul-husna/001-ar-rahman.mp3`, `audio/kalimas/01-tayyibah-purity.mp3`)
- **Zero Duplicate Bloat** — shared tracks (such as Ayat al-Kursi and the 3 Quls) are stored once canonically and cross-referenced via `legacyIds`
- **4-Language Metadata** — vocalized Arabic, transliteration, English, Urdu, and Indonesian, plus authentic Hadith narrators, authenticity grades, and Adhkar virtues
- **Ready for Chatbots, Voice Assistants, RAG & MCP Servers** via `catalog.json`, `catalog.min.json`, and `llms.txt`

---

## Collection Overview

| Folder | Category | Tracks | Highlights |
|---|---|---:|---|
| [`audio/quran-short/`](audio/quran-short/) | [Short Quran & Juz Amma](audio/quran-short/) | 47 | Al-Fatiha, Juz Amma (78–111), Yasin, Al-Mulk, Ar-Rahman, Al-Waqi'ah, Al-Kahf and key verses |
| [`audio/asma-ul-husna/`](audio/asma-ul-husna/) | [99 Names of Allah](audio/asma-ul-husna/) | 198 | 99 names + 99 long-form name-and-meaning tracks |
| [`audio/asma-un-nabi/`](audio/asma-un-nabi/) | [99 Names of Prophet ﷺ](audio/asma-un-nabi/) | 99 | Complete 001–099 noble titles |
| [`audio/kalimas/`](audio/kalimas/) | [Six Kalimas of Islam](audio/kalimas/) | 6 | All 6 Kalimas with transliteration and translations |
| [`audio/durood/`](audio/durood/) | [Durood & Salawat](audio/durood/) | 16 | Ibrahimi plus 15 authentic and popular Salawat forms |
| [`audio/tasbih/`](audio/tasbih/) | [Daily Tasbihat & Invocations](audio/tasbih/) | 30 | 30 core dhikr, tasbih and takbir tracks |
| [`audio/adhkar/`](audio/adhkar/) | [Hisn al-Muslim Adhkar](audio/adhkar/) | 283 | Complete Hisn al-Muslim corpus by occasion |
| [`audio/duas/`](audio/duas/) | [Masnoon & Quranic Duas](audio/duas/) | 59 | 19 daily duas + all 40 Rabbana supplications |
| [`audio/hadith/`](audio/hadith/) | [Authentic Hadiths](audio/hadith/) | 147 | 65 core hadiths + 42 Nawawi + 40 Qudsi |
| [`audio/ruqyah/`](audio/ruqyah/) | [Ruqyah & Healing](audio/ruqyah/) | 12 | Unique healing supplications; Quranic portions cross-referenced |
| [`audio/aqeedah/`](audio/aqeedah/) | [Aqeedah & Worship Basics](audio/aqeedah/) | 6 | Iman Mufassal/Mujmal, pillars of Islam and Iman, Ihsan |
| [`audio/phrases/`](audio/phrases/) | [Everyday Islamic Phrases](audio/phrases/) | 18 | Greetings, replies and daily expressions |
| [`audio/kids/`](audio/kids/) | [Kids 3× Repeat Editions](audio/kids/) | 50 | Short adhkar repeated three times with pauses |
| [`audio/seasonal/`](audio/seasonal/) | [Seasonal & Occasion Duas](audio/seasonal/) | 15 | Ramadan, Eid, Hajj, Friday and general occasions |
| **[`audio/`](audio/)** | **All Categories** | **986** | **71.99 MB · ~210 min** |

### Direct Folder & Subcategory Links

- **Repository Folders**: [`audio/`](audio/) · [`data/`](data/) ([`data/expansion/`](data/expansion/), [`data/cache/`](data/cache/)) · [`docs/`](docs/) ([`EXPANSION.md`](docs/EXPANSION.md), [`VERIFICATION.md`](docs/VERIFICATION.md)) · [`scripts/`](scripts/)
- **[Short Quran & Juz Amma](audio/quran-short/)**: [Daily &amp; Friday Recitations](audio/quran-short/daily/) (6) · [Juz Amma (Surah 78–111)](audio/quran-short/juz-amma/) (34) · [Key Quranic Verses](audio/quran-short/verses/) (3)
- **[99 Names of Allah](audio/asma-ul-husna/)**: [Name + Meaning (Long Form)](audio/asma-ul-husna/meanings/) (99)
- **[99 Names of Prophet ﷺ](audio/asma-un-nabi/)** (99 tracks)
- **[Six Kalimas of Islam](audio/kalimas/)** (6 tracks)
- **[Durood & Salawat](audio/durood/)** (16 tracks)
- **[Daily Tasbihat & Invocations](audio/tasbih/)** (30 tracks)
- **[Hisn al-Muslim Adhkar](audio/adhkar/)**: [Adhan &amp; Iqamah](audio/adhkar/adhan/) (5) · [After Salah](audio/adhkar/after-salah/) (10) · [Anger](audio/adhkar/anger/) (1) · [Animals](audio/adhkar/animals/) (3) · [Clothing](audio/adhkar/clothing/) (4) · [Death](audio/adhkar/death/) (3) · [Debt](audio/adhkar/debt/) (2) · [Distress &amp; Anxiety](audio/adhkar/distress/) (10) · [Salawat](audio/adhkar/durood/) (5) · [Etiquette](audio/adhkar/etiquette/) (1) · [Evening](audio/adhkar/evening/) (7) · [Fasting &amp; Ramadan](audio/adhkar/fasting/) (5) · [Fear &amp; Protection](audio/adhkar/fear/) (8) · [Food &amp; Drink](audio/adhkar/food/) (7) · [Funeral &amp; Graves](audio/adhkar/funeral/) (10) · [Gatherings](audio/adhkar/gatherings/) (1) · [Hajj &amp; Umrah](audio/adhkar/hajj/) (7) · [Home](audio/adhkar/home/) (3) · [Illness &amp; Healing](audio/adhkar/illness/) (7) · [Market](audio/adhkar/market/) (1) · [Marriage &amp; Family](audio/adhkar/marriage/) (3) · [Moon](audio/adhkar/moon/) (1) · [Morning](audio/adhkar/morning/) (13) · [Morning &amp; Evening](audio/adhkar/morning-evening/) (22) · [Mosque](audio/adhkar/mosque/) (3) · [Newborn &amp; Children](audio/adhkar/newborn/) (2) · [Praise &amp; Joy](audio/adhkar/praise/) (3) · [Prayer](audio/adhkar/prayer/) (40) · [Protection](audio/adhkar/protection/) (4) · [Repentance](audio/adhkar/repentance/) (7) · [Shaytan &amp; Whisperings](audio/adhkar/shaytan/) (7) · [Sleep](audio/adhkar/sleep/) (16) · [Sneezing](audio/adhkar/sneezing/) (2) · [Social Etiquette](audio/adhkar/social/) (12) · [Tasbih](audio/adhkar/tasbih/) (13) · [Toilet &amp; Wudu](audio/adhkar/toilet/) (2) · [Travel](audio/adhkar/travel/) (10) · [Waking](audio/adhkar/waking/) (10) · [Weather](audio/adhkar/weather/) (9) · [Wudu](audio/adhkar/wudu/) (4)
- **[Masnoon & Quranic Duas](audio/duas/)**: [40 Rabbana from the Quran](audio/duas/rabbana/) (40)
- **[Authentic Hadiths](audio/hadith/)**: [40 Hadith of An-Nawawi](audio/hadith/nawawi/) (42) · [40 Hadith Qudsi](audio/hadith/qudsi/) (40)
- **[Ruqyah & Healing](audio/ruqyah/)** (12 tracks)
- **[Aqeedah & Worship Basics](audio/aqeedah/)** (6 tracks)
- **[Everyday Islamic Phrases](audio/phrases/)** (18 tracks)
- **[Kids 3× Repeat Editions](audio/kids/)**: [Repeated 3× for Children](audio/kids/3x/) (50)
- **[Seasonal & Occasion Duas](audio/seasonal/)**: [Eid](audio/seasonal/eid/) (3) · [Friday](audio/seasonal/friday/) (2) · [General](audio/seasonal/general/) (1) · [Hajj &amp; Umrah](audio/seasonal/hajj/) (3) · [Ramadan](audio/seasonal/ramadan/) (6)

---

## Quick Usage

### 1. Direct HTML5 / Web / PWA Playback
```html
<audio controls src="https://raw.githubusercontent.com/yasinULLAH/islamic-audio-library/main/audio/quran-short/01-ayat-al-kursi.mp3"></audio>
```

### 2. JavaScript / Node.js Lookup via `catalog.min.json`
```js
const res = await fetch('https://raw.githubusercontent.com/yasinULLAH/islamic-audio-library/main/catalog.min.json');
const { tracks } = await res.json();

const sayyidul = tracks.find(t => t.legacyIds.includes('sayyidul_istighfar'));
console.log(sayyidul.title.en, sayyidul.rawUrl);
new Audio(sayyidul.rawUrl).play();
```

### 3. Python / AI Chatbot / RAG Integration
```python
import requests

catalog = requests.get(
    'https://raw.githubusercontent.com/yasinULLAH/islamic-audio-library/main/catalog.min.json',
    timeout=15
).json()

def find_islamic_audio(query: str, category: str | None = None):
    q = query.lower().strip()
    matches = []
    for t in catalog['tracks']:
        if category and t['category'] != category:
            continue
        haystack = ' '.join(filter(None, [
            t['title'].get('en', ''),
            t['title'].get('ur', ''),
            t['arabic'],
            t.get('transliteration') or '',
            (t.get('translation') or {}).get('en', ''),
            ' '.join(t.get('legacyIds', []))
        ])).lower()
        if q in haystack:
            matches.append(t)
    return matches
```

---

## Complete Track Index

### [Short Quran & Juz Amma](audio/quran-short/) ([`audio/quran-short/`](audio/quran-short/) — 47 Tracks)

<details>
<summary>Short Quran &amp; Juz Amma — 4 tracks</summary>

Folder: [`audio/quran-short/`](audio/quran-short/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/quran-short/01-ayat-al-kursi.mp3`](audio/quran-short/01-ayat-al-kursi.mp3) | Ayat al-Kursi (2:255) | اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ… | Al-Baqarah 2:255 |
| 2 | [`audio/quran-short/02-surah-al-ikhlas.mp3`](audio/quran-short/02-surah-al-ikhlas.mp3) | Surah Al-Ikhlas (Pure Monotheism) | قُلْ هُوَ اللَّهُ أَحَدٌ ۝ اللَّهُ الصَّمَدُ ۝ لَمْ… | Al-Ikhlas 112:1-4 |
| 3 | [`audio/quran-short/03-surah-al-falaq.mp3`](audio/quran-short/03-surah-al-falaq.mp3) | Surah Al-Falaq (The Daybreak) | قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ ۝ مِن شَرِّ مَا خَلَق… | Al-Falaq 113:1-5 |
| 4 | [`audio/quran-short/04-surah-an-nas.mp3`](audio/quran-short/04-surah-an-nas.mp3) | Surah An-Nas (Mankind) | قُلْ أَعُوذُ بِرَبِّ النَّاسِ ۝ مَلِكِ النَّاسِ ۝ إِ… | An-Nas 114:1-6 |

</details>

<details>
<summary>Daily &amp; Friday Recitations — 6 tracks</summary>

Folder: [`audio/quran-short/daily/`](audio/quran-short/daily/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/quran-short/daily/001-al-faatiha.mp3`](audio/quran-short/daily/001-al-faatiha.mp3) | Surah Al-Faatiha (The Opening) | ﻿بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱلْحَمْدُ لِ… | Quran 1:1-7 |
| 2 | [`audio/quran-short/daily/018-al-kahf.mp3`](audio/quran-short/daily/018-al-kahf.mp3) | Surah Al-Kahf (The Cave) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱلْحَمْدُ لِل… | Quran 18:1-110 |
| 3 | [`audio/quran-short/daily/036-yaseen.mp3`](audio/quran-short/daily/036-yaseen.mp3) | Surah Yaseen (Yaseen) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ يسٓ وَٱلْقُرْ… | Quran 36:1-83 |
| 4 | [`audio/quran-short/daily/055-ar-rahmaan.mp3`](audio/quran-short/daily/055-ar-rahmaan.mp3) | Surah Ar-Rahmaan (The Beneficent) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱلرَّحْمَٰنُ… | Quran 55:1-78 |
| 5 | [`audio/quran-short/daily/056-al-waaqia.mp3`](audio/quran-short/daily/056-al-waaqia.mp3) | Surah Al-Waaqia (The Inevitable) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا وَقَعَت… | Quran 56:1-96 |
| 6 | [`audio/quran-short/daily/067-al-mulk.mp3`](audio/quran-short/daily/067-al-mulk.mp3) | Surah Al-Mulk (The Sovereignty) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ تَبَٰرَكَ ٱلّ… | Quran 67:1-30 |

</details>

<details>
<summary>Juz Amma (Surah 78–111) — 34 tracks</summary>

Folder: [`audio/quran-short/juz-amma/`](audio/quran-short/juz-amma/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/quran-short/juz-amma/078-an-naba.mp3`](audio/quran-short/juz-amma/078-an-naba.mp3) | Surah An-Naba (The Announcement) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ عَمَّ يَتَسَا… | Quran 78:1-40 |
| 2 | [`audio/quran-short/juz-amma/079-an-naaziaat.mp3`](audio/quran-short/juz-amma/079-an-naaziaat.mp3) | Surah An-Naazi'aat (Those who drag forth) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلنَّٰزِعَٰ… | Quran 79:1-46 |
| 3 | [`audio/quran-short/juz-amma/080-abasa.mp3`](audio/quran-short/juz-amma/080-abasa.mp3) | Surah Abasa (He frowned) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ عَبَسَ وَتَوَ… | Quran 80:1-42 |
| 4 | [`audio/quran-short/juz-amma/081-at-takwir.mp3`](audio/quran-short/juz-amma/081-at-takwir.mp3) | Surah At-Takwir (The Overthrowing) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا ٱلشَّمْ… | Quran 81:1-29 |
| 5 | [`audio/quran-short/juz-amma/082-al-infitaar.mp3`](audio/quran-short/juz-amma/082-al-infitaar.mp3) | Surah Al-Infitaar (The Cleaving) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا ٱلسَّمَ… | Quran 82:1-19 |
| 6 | [`audio/quran-short/juz-amma/083-al-mutaffifin.mp3`](audio/quran-short/juz-amma/083-al-mutaffifin.mp3) | Surah Al-Mutaffifin (Defrauding) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَيْلٌۭ لِّلْ… | Quran 83:1-36 |
| 7 | [`audio/quran-short/juz-amma/084-al-inshiqaaq.mp3`](audio/quran-short/juz-amma/084-al-inshiqaaq.mp3) | Surah Al-Inshiqaaq (The Splitting Open) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا ٱلسَّمَ… | Quran 84:1-25 |
| 8 | [`audio/quran-short/juz-amma/085-al-burooj.mp3`](audio/quran-short/juz-amma/085-al-burooj.mp3) | Surah Al-Burooj (The Constellations) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلسَّمَآءِ… | Quran 85:1-22 |
| 9 | [`audio/quran-short/juz-amma/086-at-taariq.mp3`](audio/quran-short/juz-amma/086-at-taariq.mp3) | Surah At-Taariq (The Morning Star) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلسَّمَآءِ… | Quran 86:1-17 |
| 10 | [`audio/quran-short/juz-amma/087-al-alaa.mp3`](audio/quran-short/juz-amma/087-al-alaa.mp3) | Surah Al-A'laa (The Most High) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ سَبِّحِ ٱسْمَ… | Quran 87:1-19 |
| 11 | [`audio/quran-short/juz-amma/088-al-ghaashiya.mp3`](audio/quran-short/juz-amma/088-al-ghaashiya.mp3) | Surah Al-Ghaashiya (The Overwhelming) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ هَلْ أَتَىٰكَ… | Quran 88:1-26 |
| 12 | [`audio/quran-short/juz-amma/089-al-fajr.mp3`](audio/quran-short/juz-amma/089-al-fajr.mp3) | Surah Al-Fajr (The Dawn) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلْفَجْرِ و… | Quran 89:1-30 |
| 13 | [`audio/quran-short/juz-amma/090-al-balad.mp3`](audio/quran-short/juz-amma/090-al-balad.mp3) | Surah Al-Balad (The City) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ لَآ أُقْسِمُ… | Quran 90:1-20 |
| 14 | [`audio/quran-short/juz-amma/091-ash-shams.mp3`](audio/quran-short/juz-amma/091-ash-shams.mp3) | Surah Ash-Shams (The Sun) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلشَّمْسِ و… | Quran 91:1-15 |
| 15 | [`audio/quran-short/juz-amma/092-al-lail.mp3`](audio/quran-short/juz-amma/092-al-lail.mp3) | Surah Al-Lail (The Night) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلَّيْلِ إِ… | Quran 92:1-21 |
| 16 | [`audio/quran-short/juz-amma/093-ad-dhuhaa.mp3`](audio/quran-short/juz-amma/093-ad-dhuhaa.mp3) | Surah Ad-Dhuhaa (The Morning Hours) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلضُّحَىٰ و… | Quran 93:1-11 |
| 17 | [`audio/quran-short/juz-amma/094-ash-sharh.mp3`](audio/quran-short/juz-amma/094-ash-sharh.mp3) | Surah Ash-Sharh (The Consolation) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَلَمْ نَشْرَ… | Quran 94:1-8 |
| 18 | [`audio/quran-short/juz-amma/095-at-tin.mp3`](audio/quran-short/juz-amma/095-at-tin.mp3) | Surah At-Tin (The Fig) | بِّسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلتِّينِ و… | Quran 95:1-8 |
| 19 | [`audio/quran-short/juz-amma/096-al-alaq.mp3`](audio/quran-short/juz-amma/096-al-alaq.mp3) | Surah Al-Alaq (The Clot) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱقْرَأْ بِٱسْ… | Quran 96:1-19 |
| 20 | [`audio/quran-short/juz-amma/097-al-qadr.mp3`](audio/quran-short/juz-amma/097-al-qadr.mp3) | Surah Al-Qadr (The Power, Fate) | بِّسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِنَّآ أَنز… | Quran 97:1-5 |
| 21 | [`audio/quran-short/juz-amma/098-al-bayyina.mp3`](audio/quran-short/juz-amma/098-al-bayyina.mp3) | Surah Al-Bayyina (The Evidence) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ لَمْ يَكُنِ ٱ… | Quran 98:1-8 |
| 22 | [`audio/quran-short/juz-amma/099-az-zalzala.mp3`](audio/quran-short/juz-amma/099-az-zalzala.mp3) | Surah Az-Zalzala (The Earthquake) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا زُلْزِل… | Quran 99:1-8 |
| 23 | [`audio/quran-short/juz-amma/100-al-aadiyaat.mp3`](audio/quran-short/juz-amma/100-al-aadiyaat.mp3) | Surah Al-Aadiyaat (The Chargers) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلْعَٰدِيَٰ… | Quran 100:1-11 |
| 24 | [`audio/quran-short/juz-amma/101-al-qaaria.mp3`](audio/quran-short/juz-amma/101-al-qaaria.mp3) | Surah Al-Qaari'a (The Calamity) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱلْقَارِعَةُ… | Quran 101:1-11 |
| 25 | [`audio/quran-short/juz-amma/102-at-takaathur.mp3`](audio/quran-short/juz-amma/102-at-takaathur.mp3) | Surah At-Takaathur (Competition) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَلْهَىٰكُمُ… | Quran 102:1-8 |
| 26 | [`audio/quran-short/juz-amma/103-al-asr.mp3`](audio/quran-short/juz-amma/103-al-asr.mp3) | Surah Al-Asr (The Declining Day, Epoch) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلْعَصْرِ إ… | Quran 103:1-3 |
| 27 | [`audio/quran-short/juz-amma/104-al-humaza.mp3`](audio/quran-short/juz-amma/104-al-humaza.mp3) | Surah Al-Humaza (The Traducer) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَيْلٌۭ لِّكُ… | Quran 104:1-9 |
| 28 | [`audio/quran-short/juz-amma/105-al-fil.mp3`](audio/quran-short/juz-amma/105-al-fil.mp3) | Surah Al-Fil (The Elephant) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَلَمْ تَرَ ك… | Quran 105:1-5 |
| 29 | [`audio/quran-short/juz-amma/106-quraish.mp3`](audio/quran-short/juz-amma/106-quraish.mp3) | Surah Quraish (Quraysh) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ لِإِيلَٰفِ قُ… | Quran 106:1-4 |
| 30 | [`audio/quran-short/juz-amma/107-al-maaun.mp3`](audio/quran-short/juz-amma/107-al-maaun.mp3) | Surah Al-Maa'un (Almsgiving) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَرَءَيْتَ ٱل… | Quran 107:1-7 |
| 31 | [`audio/quran-short/juz-amma/108-al-kawthar.mp3`](audio/quran-short/juz-amma/108-al-kawthar.mp3) | Surah Al-Kawthar (Abundance) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِنَّآ أَعْط… | Quran 108:1-3 |
| 32 | [`audio/quran-short/juz-amma/109-al-kaafiroon.mp3`](audio/quran-short/juz-amma/109-al-kaafiroon.mp3) | Surah Al-Kaafiroon (The Disbelievers) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ قُلْ يَٰٓأَيّ… | Quran 109:1-6 |
| 33 | [`audio/quran-short/juz-amma/110-an-nasr.mp3`](audio/quran-short/juz-amma/110-an-nasr.mp3) | Surah An-Nasr (Divine Support) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا جَآءَ… | Quran 110:1-3 |
| 34 | [`audio/quran-short/juz-amma/111-al-masad.mp3`](audio/quran-short/juz-amma/111-al-masad.mp3) | Surah Al-Masad (The Palm Fibre) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ تَبَّتْ يَدَا… | Quran 111:1-5 |

</details>

<details>
<summary>Key Quranic Verses — 3 tracks</summary>

Folder: [`audio/quran-short/verses/`](audio/quran-short/verses/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/quran-short/verses/002-285-286-last-two-verses-of-al-baqarah.mp3`](audio/quran-short/verses/002-285-286-last-two-verses-of-al-baqarah.mp3) | Last Two Verses of Al-Baqarah | ءَامَنَ ٱلرَّسُولُ بِمَآ أُنزِلَ إِلَيْهِ مِن رَّبّ… | Quran 2:285-2:286 |
| 2 | [`audio/quran-short/verses/059-022-024-last-three-verses-of-al-hashr.mp3`](audio/quran-short/verses/059-022-024-last-three-verses-of-al-hashr.mp3) | Last Three Verses of Al-Hashr | هُوَ ٱللَّهُ ٱلَّذِى لَآ إِلَٰهَ إِلَّا هُوَ ۖ عَٰل… | Quran 59:22-59:24 |
| 3 | [`audio/quran-short/verses/002-001-005-opening-of-al-baqarah.mp3`](audio/quran-short/verses/002-001-005-opening-of-al-baqarah.mp3) | Opening of Al-Baqarah | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ الٓمٓ ذَٰلِكَ… | Quran 2:1-2:5 |

</details>

### [99 Names of Allah](audio/asma-ul-husna/) ([`audio/asma-ul-husna/`](audio/asma-ul-husna/) — 198 Tracks)

<details>
<summary>99 Names of Allah — 99 tracks</summary>

Folder: [`audio/asma-ul-husna/`](audio/asma-ul-husna/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/asma-ul-husna/001-ar-rahman.mp3`](audio/asma-ul-husna/001-ar-rahman.mp3) | Ar-Rahman | الرَّحْمَنُ | Al-Asma al-Husna (99 Names of Allah) |
| 2 | [`audio/asma-ul-husna/002-ar-rahim.mp3`](audio/asma-ul-husna/002-ar-rahim.mp3) | Ar-Rahim | الرَّحِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 3 | [`audio/asma-ul-husna/003-al-malik.mp3`](audio/asma-ul-husna/003-al-malik.mp3) | Al-Malik | الْمَلِكُ | Al-Asma al-Husna (99 Names of Allah) |
| 4 | [`audio/asma-ul-husna/004-al-quddus.mp3`](audio/asma-ul-husna/004-al-quddus.mp3) | Al-Quddus | الْقُدُّوسُ | Al-Asma al-Husna (99 Names of Allah) |
| 5 | [`audio/asma-ul-husna/005-as-salam.mp3`](audio/asma-ul-husna/005-as-salam.mp3) | As-Salam | السَّلَامُ | Al-Asma al-Husna (99 Names of Allah) |
| 6 | [`audio/asma-ul-husna/006-al-mumin.mp3`](audio/asma-ul-husna/006-al-mumin.mp3) | Al-Mu'min | الْمُؤْمِنُ | Al-Asma al-Husna (99 Names of Allah) |
| 7 | [`audio/asma-ul-husna/007-al-muhaymin.mp3`](audio/asma-ul-husna/007-al-muhaymin.mp3) | Al-Muhaymin | الْمُهَيْمِنُ | Al-Asma al-Husna (99 Names of Allah) |
| 8 | [`audio/asma-ul-husna/008-al-aziz.mp3`](audio/asma-ul-husna/008-al-aziz.mp3) | Al-Aziz | الْعَزِيزُ | Al-Asma al-Husna (99 Names of Allah) |
| 9 | [`audio/asma-ul-husna/009-al-jabbar.mp3`](audio/asma-ul-husna/009-al-jabbar.mp3) | Al-Jabbar | الْجَبَّارُ | Al-Asma al-Husna (99 Names of Allah) |
| 10 | [`audio/asma-ul-husna/010-al-mutakabbir.mp3`](audio/asma-ul-husna/010-al-mutakabbir.mp3) | Al-Mutakabbir | الْمُتَكَبِّرُ | Al-Asma al-Husna (99 Names of Allah) |
| 11 | [`audio/asma-ul-husna/011-al-khaliq.mp3`](audio/asma-ul-husna/011-al-khaliq.mp3) | Al-Khaliq | الْخَالِقُ | Al-Asma al-Husna (99 Names of Allah) |
| 12 | [`audio/asma-ul-husna/012-al-bari.mp3`](audio/asma-ul-husna/012-al-bari.mp3) | Al-Bari | الْبَارِئُ | Al-Asma al-Husna (99 Names of Allah) |
| 13 | [`audio/asma-ul-husna/013-al-musawwir.mp3`](audio/asma-ul-husna/013-al-musawwir.mp3) | Al-Musawwir | الْمُصَوِّرُ | Al-Asma al-Husna (99 Names of Allah) |
| 14 | [`audio/asma-ul-husna/014-al-ghaffar.mp3`](audio/asma-ul-husna/014-al-ghaffar.mp3) | Al-Ghaffar | الْغَفَّارُ | Al-Asma al-Husna (99 Names of Allah) |
| 15 | [`audio/asma-ul-husna/015-al-qahhar.mp3`](audio/asma-ul-husna/015-al-qahhar.mp3) | Al-Qahhar | الْقَهَّارُ | Al-Asma al-Husna (99 Names of Allah) |
| 16 | [`audio/asma-ul-husna/016-al-wahhab.mp3`](audio/asma-ul-husna/016-al-wahhab.mp3) | Al-Wahhab | الْوَهَّابُ | Al-Asma al-Husna (99 Names of Allah) |
| 17 | [`audio/asma-ul-husna/017-ar-razzaq.mp3`](audio/asma-ul-husna/017-ar-razzaq.mp3) | Ar-Razzaq | الرَّزَّاقُ | Al-Asma al-Husna (99 Names of Allah) |
| 18 | [`audio/asma-ul-husna/018-al-fattah.mp3`](audio/asma-ul-husna/018-al-fattah.mp3) | Al-Fattah | الْفَتَّاحُ | Al-Asma al-Husna (99 Names of Allah) |
| 19 | [`audio/asma-ul-husna/019-al-alim.mp3`](audio/asma-ul-husna/019-al-alim.mp3) | Al-Alim | الْعَلِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 20 | [`audio/asma-ul-husna/020-al-qabid.mp3`](audio/asma-ul-husna/020-al-qabid.mp3) | Al-Qabid | الْقَابِضُ | Al-Asma al-Husna (99 Names of Allah) |
| 21 | [`audio/asma-ul-husna/021-al-basit.mp3`](audio/asma-ul-husna/021-al-basit.mp3) | Al-Basit | الْبَاسِطُ | Al-Asma al-Husna (99 Names of Allah) |
| 22 | [`audio/asma-ul-husna/022-al-khafid.mp3`](audio/asma-ul-husna/022-al-khafid.mp3) | Al-Khafid | الْخَافِضُ | Al-Asma al-Husna (99 Names of Allah) |
| 23 | [`audio/asma-ul-husna/023-ar-rafi.mp3`](audio/asma-ul-husna/023-ar-rafi.mp3) | Ar-Rafi | الرَّافِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 24 | [`audio/asma-ul-husna/024-al-muizz.mp3`](audio/asma-ul-husna/024-al-muizz.mp3) | Al-Mu'izz | الْمُعِزُّ | Al-Asma al-Husna (99 Names of Allah) |
| 25 | [`audio/asma-ul-husna/025-al-mudhill.mp3`](audio/asma-ul-husna/025-al-mudhill.mp3) | Al-Mudhill | الْمُذِلُّ | Al-Asma al-Husna (99 Names of Allah) |
| 26 | [`audio/asma-ul-husna/026-as-sami.mp3`](audio/asma-ul-husna/026-as-sami.mp3) | As-Sami | السَّمِيعُ | Al-Asma al-Husna (99 Names of Allah) |
| 27 | [`audio/asma-ul-husna/027-al-basir.mp3`](audio/asma-ul-husna/027-al-basir.mp3) | Al-Basir | الْبَصِيرُ | Al-Asma al-Husna (99 Names of Allah) |
| 28 | [`audio/asma-ul-husna/028-al-hakam.mp3`](audio/asma-ul-husna/028-al-hakam.mp3) | Al-Hakam | الْحَكَمُ | Al-Asma al-Husna (99 Names of Allah) |
| 29 | [`audio/asma-ul-husna/029-al-adl.mp3`](audio/asma-ul-husna/029-al-adl.mp3) | Al-Adl | الْعَدْلُ | Al-Asma al-Husna (99 Names of Allah) |
| 30 | [`audio/asma-ul-husna/030-al-latif.mp3`](audio/asma-ul-husna/030-al-latif.mp3) | Al-Latif | اللَّطِيفُ | Al-Asma al-Husna (99 Names of Allah) |
| 31 | [`audio/asma-ul-husna/031-al-khabir.mp3`](audio/asma-ul-husna/031-al-khabir.mp3) | Al-Khabir | الْخَبِيرُ | Al-Asma al-Husna (99 Names of Allah) |
| 32 | [`audio/asma-ul-husna/032-al-halim.mp3`](audio/asma-ul-husna/032-al-halim.mp3) | Al-Halim | الْحَلِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 33 | [`audio/asma-ul-husna/033-al-azim.mp3`](audio/asma-ul-husna/033-al-azim.mp3) | Al-Azim | الْعَظِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 34 | [`audio/asma-ul-husna/034-al-ghafur.mp3`](audio/asma-ul-husna/034-al-ghafur.mp3) | Al-Ghafur | الْغَفُورُ | Al-Asma al-Husna (99 Names of Allah) |
| 35 | [`audio/asma-ul-husna/035-ash-shakur.mp3`](audio/asma-ul-husna/035-ash-shakur.mp3) | Ash-Shakur | الشَّكُورُ | Al-Asma al-Husna (99 Names of Allah) |
| 36 | [`audio/asma-ul-husna/036-al-ali.mp3`](audio/asma-ul-husna/036-al-ali.mp3) | Al-Ali | الْعَلِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 37 | [`audio/asma-ul-husna/037-al-kabir.mp3`](audio/asma-ul-husna/037-al-kabir.mp3) | Al-Kabir | الْكَبِيرُ | Al-Asma al-Husna (99 Names of Allah) |
| 38 | [`audio/asma-ul-husna/038-al-hafiz.mp3`](audio/asma-ul-husna/038-al-hafiz.mp3) | Al-Hafiz | الْحَفِيظُ | Al-Asma al-Husna (99 Names of Allah) |
| 39 | [`audio/asma-ul-husna/039-al-muqit.mp3`](audio/asma-ul-husna/039-al-muqit.mp3) | Al-Muqit | الْمُقِيتُ | Al-Asma al-Husna (99 Names of Allah) |
| 40 | [`audio/asma-ul-husna/040-al-hasib.mp3`](audio/asma-ul-husna/040-al-hasib.mp3) | Al-Hasib | الْحَسِيبُ | Al-Asma al-Husna (99 Names of Allah) |
| 41 | [`audio/asma-ul-husna/041-al-jalil.mp3`](audio/asma-ul-husna/041-al-jalil.mp3) | Al-Jalil | الْجَلِيلُ | Al-Asma al-Husna (99 Names of Allah) |
| 42 | [`audio/asma-ul-husna/042-al-karim.mp3`](audio/asma-ul-husna/042-al-karim.mp3) | Al-Karim | الْكَرِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 43 | [`audio/asma-ul-husna/043-ar-raqib.mp3`](audio/asma-ul-husna/043-ar-raqib.mp3) | Ar-Raqib | الرَّقِيبُ | Al-Asma al-Husna (99 Names of Allah) |
| 44 | [`audio/asma-ul-husna/044-al-mujib.mp3`](audio/asma-ul-husna/044-al-mujib.mp3) | Al-Mujib | الْمُجِيبُ | Al-Asma al-Husna (99 Names of Allah) |
| 45 | [`audio/asma-ul-husna/045-al-wasi.mp3`](audio/asma-ul-husna/045-al-wasi.mp3) | Al-Wasi | الْوَاسِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 46 | [`audio/asma-ul-husna/046-al-hakim.mp3`](audio/asma-ul-husna/046-al-hakim.mp3) | Al-Hakim | الْحَكِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 47 | [`audio/asma-ul-husna/047-al-wadud.mp3`](audio/asma-ul-husna/047-al-wadud.mp3) | Al-Wadud | الْوَدُودُ | Al-Asma al-Husna (99 Names of Allah) |
| 48 | [`audio/asma-ul-husna/048-al-majid.mp3`](audio/asma-ul-husna/048-al-majid.mp3) | Al-Majid | الْمَجِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 49 | [`audio/asma-ul-husna/049-al-baith.mp3`](audio/asma-ul-husna/049-al-baith.mp3) | Al-Ba'ith | الْبَاعِثُ | Al-Asma al-Husna (99 Names of Allah) |
| 50 | [`audio/asma-ul-husna/050-ash-shahid.mp3`](audio/asma-ul-husna/050-ash-shahid.mp3) | Ash-Shahid | الشَّهِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 51 | [`audio/asma-ul-husna/051-al-haqq.mp3`](audio/asma-ul-husna/051-al-haqq.mp3) | Al-Haqq | الْحَقُّ | Al-Asma al-Husna (99 Names of Allah) |
| 52 | [`audio/asma-ul-husna/052-al-wakil.mp3`](audio/asma-ul-husna/052-al-wakil.mp3) | Al-Wakil | الْوَكِيلُ | Al-Asma al-Husna (99 Names of Allah) |
| 53 | [`audio/asma-ul-husna/053-al-qawiyy.mp3`](audio/asma-ul-husna/053-al-qawiyy.mp3) | Al-Qawiyy | الْقَوِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 54 | [`audio/asma-ul-husna/054-al-matin.mp3`](audio/asma-ul-husna/054-al-matin.mp3) | Al-Matin | الْمَتِينُ | Al-Asma al-Husna (99 Names of Allah) |
| 55 | [`audio/asma-ul-husna/055-al-waliyy.mp3`](audio/asma-ul-husna/055-al-waliyy.mp3) | Al-Waliyy | الْوَلِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 56 | [`audio/asma-ul-husna/056-al-hamid.mp3`](audio/asma-ul-husna/056-al-hamid.mp3) | Al-Hamid | الْحَمِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 57 | [`audio/asma-ul-husna/057-al-muhsi.mp3`](audio/asma-ul-husna/057-al-muhsi.mp3) | Al-Muhsi | الْمُحْصِي | Al-Asma al-Husna (99 Names of Allah) |
| 58 | [`audio/asma-ul-husna/058-al-mubdi.mp3`](audio/asma-ul-husna/058-al-mubdi.mp3) | Al-Mubdi | الْمُبْدِئُ | Al-Asma al-Husna (99 Names of Allah) |
| 59 | [`audio/asma-ul-husna/059-al-muid.mp3`](audio/asma-ul-husna/059-al-muid.mp3) | Al-Mu'id | الْمُعِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 60 | [`audio/asma-ul-husna/060-al-muhyi.mp3`](audio/asma-ul-husna/060-al-muhyi.mp3) | Al-Muhyi | الْمُحْيِي | Al-Asma al-Husna (99 Names of Allah) |
| 61 | [`audio/asma-ul-husna/061-al-mumit.mp3`](audio/asma-ul-husna/061-al-mumit.mp3) | Al-Mumit | الْمُمِيتُ | Al-Asma al-Husna (99 Names of Allah) |
| 62 | [`audio/asma-ul-husna/062-al-hayy.mp3`](audio/asma-ul-husna/062-al-hayy.mp3) | Al-Hayy | الْحَيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 63 | [`audio/asma-ul-husna/063-al-qayyum.mp3`](audio/asma-ul-husna/063-al-qayyum.mp3) | Al-Qayyum | الْقَيُّومُ | Al-Asma al-Husna (99 Names of Allah) |
| 64 | [`audio/asma-ul-husna/064-al-wajid.mp3`](audio/asma-ul-husna/064-al-wajid.mp3) | Al-Wajid | الْوَاجِدُ | Al-Asma al-Husna (99 Names of Allah) |
| 65 | [`audio/asma-ul-husna/065-al-majid.mp3`](audio/asma-ul-husna/065-al-majid.mp3) | Al-Majid | الْمَاجِدُ | Al-Asma al-Husna (99 Names of Allah) |
| 66 | [`audio/asma-ul-husna/066-al-wahid.mp3`](audio/asma-ul-husna/066-al-wahid.mp3) | Al-Wahid | الْوَاحِدُ | Al-Asma al-Husna (99 Names of Allah) |
| 67 | [`audio/asma-ul-husna/067-al-ahad.mp3`](audio/asma-ul-husna/067-al-ahad.mp3) | Al-Ahad | الْأَحَدُ | Al-Asma al-Husna (99 Names of Allah) |
| 68 | [`audio/asma-ul-husna/068-as-samad.mp3`](audio/asma-ul-husna/068-as-samad.mp3) | As-Samad | الصَّمَدُ | Al-Asma al-Husna (99 Names of Allah) |
| 69 | [`audio/asma-ul-husna/069-al-qadir.mp3`](audio/asma-ul-husna/069-al-qadir.mp3) | Al-Qadir | الْقَادِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 70 | [`audio/asma-ul-husna/070-al-muqtadir.mp3`](audio/asma-ul-husna/070-al-muqtadir.mp3) | Al-Muqtadir | الْمُقْتَدِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 71 | [`audio/asma-ul-husna/071-al-muqaddim.mp3`](audio/asma-ul-husna/071-al-muqaddim.mp3) | Al-Muqaddim | الْمُقَدِّمُ | Al-Asma al-Husna (99 Names of Allah) |
| 72 | [`audio/asma-ul-husna/072-al-muakhkhir.mp3`](audio/asma-ul-husna/072-al-muakhkhir.mp3) | Al-Mu'akhkhir | الْمُؤَخِّرُ | Al-Asma al-Husna (99 Names of Allah) |
| 73 | [`audio/asma-ul-husna/073-al-awwal.mp3`](audio/asma-ul-husna/073-al-awwal.mp3) | Al-Awwal | الْأَوَّلُ | Al-Asma al-Husna (99 Names of Allah) |
| 74 | [`audio/asma-ul-husna/074-al-akhir.mp3`](audio/asma-ul-husna/074-al-akhir.mp3) | Al-Akhir | الْآخِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 75 | [`audio/asma-ul-husna/075-az-zahir.mp3`](audio/asma-ul-husna/075-az-zahir.mp3) | Az-Zahir | الظَّاهِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 76 | [`audio/asma-ul-husna/076-al-batin.mp3`](audio/asma-ul-husna/076-al-batin.mp3) | Al-Batin | الْبَاطِنُ | Al-Asma al-Husna (99 Names of Allah) |
| 77 | [`audio/asma-ul-husna/077-al-wali.mp3`](audio/asma-ul-husna/077-al-wali.mp3) | Al-Wali | الْوَالِي | Al-Asma al-Husna (99 Names of Allah) |
| 78 | [`audio/asma-ul-husna/078-al-mutaali.mp3`](audio/asma-ul-husna/078-al-mutaali.mp3) | Al-Muta'ali | الْمُتَعَالِي | Al-Asma al-Husna (99 Names of Allah) |
| 79 | [`audio/asma-ul-husna/079-al-barr.mp3`](audio/asma-ul-husna/079-al-barr.mp3) | Al-Barr | الْبَرُّ | Al-Asma al-Husna (99 Names of Allah) |
| 80 | [`audio/asma-ul-husna/080-at-tawwab.mp3`](audio/asma-ul-husna/080-at-tawwab.mp3) | At-Tawwab | التَّوَّابُ | Al-Asma al-Husna (99 Names of Allah) |
| 81 | [`audio/asma-ul-husna/081-al-muntaqim.mp3`](audio/asma-ul-husna/081-al-muntaqim.mp3) | Al-Muntaqim | الْمُنْتَقِمُ | Al-Asma al-Husna (99 Names of Allah) |
| 82 | [`audio/asma-ul-husna/082-al-afuww.mp3`](audio/asma-ul-husna/082-al-afuww.mp3) | Al-Afuww | الْعَفُوُّ | Al-Asma al-Husna (99 Names of Allah) |
| 83 | [`audio/asma-ul-husna/083-ar-rauf.mp3`](audio/asma-ul-husna/083-ar-rauf.mp3) | Ar-Ra'uf | الرَّءُوفُ | Al-Asma al-Husna (99 Names of Allah) |
| 84 | [`audio/asma-ul-husna/084-malik-ul-mulk.mp3`](audio/asma-ul-husna/084-malik-ul-mulk.mp3) | Malik-ul-Mulk | مَالِكُ الْمُلْكِ | Al-Asma al-Husna (99 Names of Allah) |
| 85 | [`audio/asma-ul-husna/085-dhul-jalali-wal-ikram.mp3`](audio/asma-ul-husna/085-dhul-jalali-wal-ikram.mp3) | Dhul-Jalali wal-Ikram | ذُو الْجَلَالِ وَالْإِكْرَامِ | Al-Asma al-Husna (99 Names of Allah) |
| 86 | [`audio/asma-ul-husna/086-al-muqsit.mp3`](audio/asma-ul-husna/086-al-muqsit.mp3) | Al-Muqsit | الْمُقْسِطُ | Al-Asma al-Husna (99 Names of Allah) |
| 87 | [`audio/asma-ul-husna/087-al-jami.mp3`](audio/asma-ul-husna/087-al-jami.mp3) | Al-Jami | الْجَامِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 88 | [`audio/asma-ul-husna/088-al-ghaniyy.mp3`](audio/asma-ul-husna/088-al-ghaniyy.mp3) | Al-Ghaniyy | الْغَنِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 89 | [`audio/asma-ul-husna/089-al-mughni.mp3`](audio/asma-ul-husna/089-al-mughni.mp3) | Al-Mughni | الْمُغْنِي | Al-Asma al-Husna (99 Names of Allah) |
| 90 | [`audio/asma-ul-husna/090-al-mani.mp3`](audio/asma-ul-husna/090-al-mani.mp3) | Al-Mani | الْمَانِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 91 | [`audio/asma-ul-husna/091-ad-darr.mp3`](audio/asma-ul-husna/091-ad-darr.mp3) | Ad-Darr | الضَّارُّ | Al-Asma al-Husna (99 Names of Allah) |
| 92 | [`audio/asma-ul-husna/092-an-nafi.mp3`](audio/asma-ul-husna/092-an-nafi.mp3) | An-Nafi | النَّافِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 93 | [`audio/asma-ul-husna/093-an-nur.mp3`](audio/asma-ul-husna/093-an-nur.mp3) | An-Nur | النُّورُ | Al-Asma al-Husna (99 Names of Allah) |
| 94 | [`audio/asma-ul-husna/094-al-hadi.mp3`](audio/asma-ul-husna/094-al-hadi.mp3) | Al-Hadi | الْهَادِي | Al-Asma al-Husna (99 Names of Allah) |
| 95 | [`audio/asma-ul-husna/095-al-badi.mp3`](audio/asma-ul-husna/095-al-badi.mp3) | Al-Badi | الْبَدِيعُ | Al-Asma al-Husna (99 Names of Allah) |
| 96 | [`audio/asma-ul-husna/096-al-baqi.mp3`](audio/asma-ul-husna/096-al-baqi.mp3) | Al-Baqi | الْبَاقِي | Al-Asma al-Husna (99 Names of Allah) |
| 97 | [`audio/asma-ul-husna/097-al-warith.mp3`](audio/asma-ul-husna/097-al-warith.mp3) | Al-Warith | الْوَارِثُ | Al-Asma al-Husna (99 Names of Allah) |
| 98 | [`audio/asma-ul-husna/098-ar-rashid.mp3`](audio/asma-ul-husna/098-ar-rashid.mp3) | Ar-Rashid | الرَّشِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 99 | [`audio/asma-ul-husna/099-as-sabur.mp3`](audio/asma-ul-husna/099-as-sabur.mp3) | As-Sabur | الصَّبُورُ | Al-Asma al-Husna (99 Names of Allah) |

</details>

<details>
<summary>Name + Meaning (Long Form) — 99 tracks</summary>

Folder: [`audio/asma-ul-husna/meanings/`](audio/asma-ul-husna/meanings/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/asma-ul-husna/meanings/001-ar-rahman-meaning.mp3`](audio/asma-ul-husna/meanings/001-ar-rahman-meaning.mp3) | Ar-Rahman — The Entirely Merciful | الرَّحْمَنُ، ذو الرحمة الشاملة لجميع الخلق | Al-Asma al-Husna (99 Names of Allah) |
| 2 | [`audio/asma-ul-husna/meanings/002-ar-rahim-meaning.mp3`](audio/asma-ul-husna/meanings/002-ar-rahim-meaning.mp3) | Ar-Rahim — The Especially Merciful | الرَّحِيمُ، الرحيم بالمؤمنين في الدنيا والآخرة | Al-Asma al-Husna (99 Names of Allah) |
| 3 | [`audio/asma-ul-husna/meanings/003-al-malik-meaning.mp3`](audio/asma-ul-husna/meanings/003-al-malik-meaning.mp3) | Al-Malik — The King and Owner of Dominion | الْمَلِكُ، المالك المتصرف في الكون كله | Al-Asma al-Husna (99 Names of Allah) |
| 4 | [`audio/asma-ul-husna/meanings/004-al-quddus-meaning.mp3`](audio/asma-ul-husna/meanings/004-al-quddus-meaning.mp3) | Al-Quddus — The Absolutely Pure | الْقُدُّوسُ، المنزه عن كل نقص وعيب | Al-Asma al-Husna (99 Names of Allah) |
| 5 | [`audio/asma-ul-husna/meanings/005-as-salam-meaning.mp3`](audio/asma-ul-husna/meanings/005-as-salam-meaning.mp3) | As-Salam — The Source of Peace | السَّلَامُ، السالم من كل آفة ومانح السلام | Al-Asma al-Husna (99 Names of Allah) |
| 6 | [`audio/asma-ul-husna/meanings/006-al-mumin-meaning.mp3`](audio/asma-ul-husna/meanings/006-al-mumin-meaning.mp3) | Al-Mu'min — The Giver of Security | الْمُؤْمِنُ، الذي يمنح الأمن ويصدق رسله | Al-Asma al-Husna (99 Names of Allah) |
| 7 | [`audio/asma-ul-husna/meanings/007-al-muhaymin-meaning.mp3`](audio/asma-ul-husna/meanings/007-al-muhaymin-meaning.mp3) | Al-Muhaymin — The Guardian, The Overseer | الْمُهَيْمِنُ، الرقيب الحافظ لكل شيء | Al-Asma al-Husna (99 Names of Allah) |
| 8 | [`audio/asma-ul-husna/meanings/008-al-aziz-meaning.mp3`](audio/asma-ul-husna/meanings/008-al-aziz-meaning.mp3) | Al-Aziz — The All-Mighty | الْعَزِيزُ، القوي الغالب الذي لا يُقهر | Al-Asma al-Husna (99 Names of Allah) |
| 9 | [`audio/asma-ul-husna/meanings/009-al-jabbar-meaning.mp3`](audio/asma-ul-husna/meanings/009-al-jabbar-meaning.mp3) | Al-Jabbar — The Compeller, The Restorer | الْجَبَّارُ، العالي الذي يجبر المنكسرين | Al-Asma al-Husna (99 Names of Allah) |
| 10 | [`audio/asma-ul-husna/meanings/010-al-mutakabbir-meaning.mp3`](audio/asma-ul-husna/meanings/010-al-mutakabbir-meaning.mp3) | Al-Mutakabbir — The Supreme, The Majestic | الْمُتَكَبِّرُ، المتفرد بالعظمة والكبرياء | Al-Asma al-Husna (99 Names of Allah) |
| 11 | [`audio/asma-ul-husna/meanings/011-al-khaliq-meaning.mp3`](audio/asma-ul-husna/meanings/011-al-khaliq-meaning.mp3) | Al-Khaliq — The Creator | الْخَالِقُ، المبدع لكل شيء من العدم | Al-Asma al-Husna (99 Names of Allah) |
| 12 | [`audio/asma-ul-husna/meanings/012-al-bari-meaning.mp3`](audio/asma-ul-husna/meanings/012-al-bari-meaning.mp3) | Al-Bari — The Evolver, The Maker | الْبَارِئُ، المنشئ للخلق بقدرته | Al-Asma al-Husna (99 Names of Allah) |
| 13 | [`audio/asma-ul-husna/meanings/013-al-musawwir-meaning.mp3`](audio/asma-ul-husna/meanings/013-al-musawwir-meaning.mp3) | Al-Musawwir — The Fashioner | الْمُصَوِّرُ، الذي صور المخلوقات فأحسن صورها | Al-Asma al-Husna (99 Names of Allah) |
| 14 | [`audio/asma-ul-husna/meanings/014-al-ghaffar-meaning.mp3`](audio/asma-ul-husna/meanings/014-al-ghaffar-meaning.mp3) | Al-Ghaffar — The Ever-Forgiving | الْغَفَّارُ، كثير المغفرة والستر للذنوب | Al-Asma al-Husna (99 Names of Allah) |
| 15 | [`audio/asma-ul-husna/meanings/015-al-qahhar-meaning.mp3`](audio/asma-ul-husna/meanings/015-al-qahhar-meaning.mp3) | Al-Qahhar — The All-Prevailing One | الْقَهَّارُ، الذي خضع له كل شيء | Al-Asma al-Husna (99 Names of Allah) |
| 16 | [`audio/asma-ul-husna/meanings/016-al-wahhab-meaning.mp3`](audio/asma-ul-husna/meanings/016-al-wahhab-meaning.mp3) | Al-Wahhab — The Supreme Bestower | الْوَهَّابُ، كثير العطاء بلا عوض | Al-Asma al-Husna (99 Names of Allah) |
| 17 | [`audio/asma-ul-husna/meanings/017-ar-razzaq-meaning.mp3`](audio/asma-ul-husna/meanings/017-ar-razzaq-meaning.mp3) | Ar-Razzaq — The Provider | الرَّزَّاقُ، المتكفل بأرزاق جميع الخلائق | Al-Asma al-Husna (99 Names of Allah) |
| 18 | [`audio/asma-ul-husna/meanings/018-al-fattah-meaning.mp3`](audio/asma-ul-husna/meanings/018-al-fattah-meaning.mp3) | Al-Fattah — The Opener, The Judge | الْفَتَّاحُ، الذي يفتح أبواب الرحمة والرزق | Al-Asma al-Husna (99 Names of Allah) |
| 19 | [`audio/asma-ul-husna/meanings/019-al-alim-meaning.mp3`](audio/asma-ul-husna/meanings/019-al-alim-meaning.mp3) | Al-Alim — The All-Knowing | الْعَلِيمُ، المحيط علمه بكل شيء | Al-Asma al-Husna (99 Names of Allah) |
| 20 | [`audio/asma-ul-husna/meanings/020-al-qabid-meaning.mp3`](audio/asma-ul-husna/meanings/020-al-qabid-meaning.mp3) | Al-Qabid — The Withholder | الْقَابِضُ، الذي يقبض الرزق بحكمته | Al-Asma al-Husna (99 Names of Allah) |
| 21 | [`audio/asma-ul-husna/meanings/021-al-basit-meaning.mp3`](audio/asma-ul-husna/meanings/021-al-basit-meaning.mp3) | Al-Basit — The Extender | الْبَاسِطُ، الذي يبسط الرزق والرحمة | Al-Asma al-Husna (99 Names of Allah) |
| 22 | [`audio/asma-ul-husna/meanings/022-al-khafid-meaning.mp3`](audio/asma-ul-husna/meanings/022-al-khafid-meaning.mp3) | Al-Khafid — The Reducer, The Abaser | الْخَافِضُ، الذي يخفض الجبارين بعدله | Al-Asma al-Husna (99 Names of Allah) |
| 23 | [`audio/asma-ul-husna/meanings/023-ar-rafi-meaning.mp3`](audio/asma-ul-husna/meanings/023-ar-rafi-meaning.mp3) | Ar-Rafi — The Exalter, The Elevator | الرَّافِعُ، الذي يرفع المؤمنين والصالحين | Al-Asma al-Husna (99 Names of Allah) |
| 24 | [`audio/asma-ul-husna/meanings/024-al-muizz-meaning.mp3`](audio/asma-ul-husna/meanings/024-al-muizz-meaning.mp3) | Al-Mu'izz — The Honourer, The Bestower | الْمُعِزُّ، الذي يهب العزة لمن يشاء | Al-Asma al-Husna (99 Names of Allah) |
| 25 | [`audio/asma-ul-husna/meanings/025-al-mudhill-meaning.mp3`](audio/asma-ul-husna/meanings/025-al-mudhill-meaning.mp3) | Al-Mudhill — The Dishonourer | الْمُذِلُّ، الذي يذل المتكبرين والظالمين | Al-Asma al-Husna (99 Names of Allah) |
| 26 | [`audio/asma-ul-husna/meanings/026-as-sami-meaning.mp3`](audio/asma-ul-husna/meanings/026-as-sami-meaning.mp3) | As-Sami — The All-Hearing | السَّمِيعُ، الذي يسمع كل صوت ونجوى | Al-Asma al-Husna (99 Names of Allah) |
| 27 | [`audio/asma-ul-husna/meanings/027-al-basir-meaning.mp3`](audio/asma-ul-husna/meanings/027-al-basir-meaning.mp3) | Al-Basir — The All-Seeing | الْبَصِيرُ، الذي يرى كل شيء مهما دقّ | Al-Asma al-Husna (99 Names of Allah) |
| 28 | [`audio/asma-ul-husna/meanings/028-al-hakam-meaning.mp3`](audio/asma-ul-husna/meanings/028-al-hakam-meaning.mp3) | Al-Hakam — The Impartial Judge | الْحَكَمُ، الحاكم العدل الذي لا راد لحكمه | Al-Asma al-Husna (99 Names of Allah) |
| 29 | [`audio/asma-ul-husna/meanings/029-al-adl-meaning.mp3`](audio/asma-ul-husna/meanings/029-al-adl-meaning.mp3) | Al-Adl — The Utterly Just | الْعَدْلُ، المنزه عن الظلم في كل أمر | Al-Asma al-Husna (99 Names of Allah) |
| 30 | [`audio/asma-ul-husna/meanings/030-al-latif-meaning.mp3`](audio/asma-ul-husna/meanings/030-al-latif-meaning.mp3) | Al-Latif — The Subtle One, Most Gentle | اللَّطِيفُ، البر الرحيم بعباده بلطف خفي | Al-Asma al-Husna (99 Names of Allah) |
| 31 | [`audio/asma-ul-husna/meanings/031-al-khabir-meaning.mp3`](audio/asma-ul-husna/meanings/031-al-khabir-meaning.mp3) | Al-Khabir — The All-Aware | الْخَبِيرُ، العالم ببواطن الأمور وخفاياها | Al-Asma al-Husna (99 Names of Allah) |
| 32 | [`audio/asma-ul-husna/meanings/032-al-halim-meaning.mp3`](audio/asma-ul-husna/meanings/032-al-halim-meaning.mp3) | Al-Halim — The Most Forbearing | الْحَلِيمُ، الذي لا يعاجل بالعقوبة مع القدرة | Al-Asma al-Husna (99 Names of Allah) |
| 33 | [`audio/asma-ul-husna/meanings/033-al-azim-meaning.mp3`](audio/asma-ul-husna/meanings/033-al-azim-meaning.mp3) | Al-Azim — The Magnificent, Supreme | الْعَظِيمُ، ذو العظمة المطلقة والجلال | Al-Asma al-Husna (99 Names of Allah) |
| 34 | [`audio/asma-ul-husna/meanings/034-al-ghafur-meaning.mp3`](audio/asma-ul-husna/meanings/034-al-ghafur-meaning.mp3) | Al-Ghafur — The Forgiving, Exceedingly Merciful | الْغَفُورُ، الواسع المغفرة لعباده التائبين | Al-Asma al-Husna (99 Names of Allah) |
| 35 | [`audio/asma-ul-husna/meanings/035-ash-shakur-meaning.mp3`](audio/asma-ul-husna/meanings/035-ash-shakur-meaning.mp3) | Ash-Shakur — The Most Appreciative | الشَّكُورُ، الذي يضاعف الأجر على القليل | Al-Asma al-Husna (99 Names of Allah) |
| 36 | [`audio/asma-ul-husna/meanings/036-al-ali-meaning.mp3`](audio/asma-ul-husna/meanings/036-al-ali-meaning.mp3) | Al-Ali — The Most High | الْعَلِيُّ، المتعالي فوق خلقه قدراً وقهراً | Al-Asma al-Husna (99 Names of Allah) |
| 37 | [`audio/asma-ul-husna/meanings/037-al-kabir-meaning.mp3`](audio/asma-ul-husna/meanings/037-al-kabir-meaning.mp3) | Al-Kabir — The Greatest | الْكَبِيرُ، الأعظم من كل شيء في الوجود | Al-Asma al-Husna (99 Names of Allah) |
| 38 | [`audio/asma-ul-husna/meanings/038-al-hafiz-meaning.mp3`](audio/asma-ul-husna/meanings/038-al-hafiz-meaning.mp3) | Al-Hafiz — The Preserver | الْحَفِيظُ، الحافظ للكون ولعباده من السوء | Al-Asma al-Husna (99 Names of Allah) |
| 39 | [`audio/asma-ul-husna/meanings/039-al-muqit-meaning.mp3`](audio/asma-ul-husna/meanings/039-al-muqit-meaning.mp3) | Al-Muqit — The Sustainer | الْمُقِيتُ، الذي يوصل الأقوات لكل مخلوق | Al-Asma al-Husna (99 Names of Allah) |
| 40 | [`audio/asma-ul-husna/meanings/040-al-hasib-meaning.mp3`](audio/asma-ul-husna/meanings/040-al-hasib-meaning.mp3) | Al-Hasib — The Reckoner | الْحَسِيبُ، الكافي لعباده والمحاسب على الأعمال | Al-Asma al-Husna (99 Names of Allah) |
| 41 | [`audio/asma-ul-husna/meanings/041-al-jalil-meaning.mp3`](audio/asma-ul-husna/meanings/041-al-jalil-meaning.mp3) | Al-Jalil — The Majestic | الْجَلِيلُ، المتصف بصفات الجلال والكمال | Al-Asma al-Husna (99 Names of Allah) |
| 42 | [`audio/asma-ul-husna/meanings/042-al-karim-meaning.mp3`](audio/asma-ul-husna/meanings/042-al-karim-meaning.mp3) | Al-Karim — The Most Generous | الْكَرِيمُ، كثير الخير والعطاء والصفح | Al-Asma al-Husna (99 Names of Allah) |
| 43 | [`audio/asma-ul-husna/meanings/043-ar-raqib-meaning.mp3`](audio/asma-ul-husna/meanings/043-ar-raqib-meaning.mp3) | Ar-Raqib — The Watchful | الرَّقِيبُ، المطلع الحافظ الذي لا يغيب عنه شيء | Al-Asma al-Husna (99 Names of Allah) |
| 44 | [`audio/asma-ul-husna/meanings/044-al-mujib-meaning.mp3`](audio/asma-ul-husna/meanings/044-al-mujib-meaning.mp3) | Al-Mujib — The Responsive One | الْمُجِيبُ، الذي يجيب دعوة الداعي والمضطر | Al-Asma al-Husna (99 Names of Allah) |
| 45 | [`audio/asma-ul-husna/meanings/045-al-wasi-meaning.mp3`](audio/asma-ul-husna/meanings/045-al-wasi-meaning.mp3) | Al-Wasi — The All-Encompassing | الْوَاسِعُ، واسع الرحمة والفضل والعلم | Al-Asma al-Husna (99 Names of Allah) |
| 46 | [`audio/asma-ul-husna/meanings/046-al-hakim-meaning.mp3`](audio/asma-ul-husna/meanings/046-al-hakim-meaning.mp3) | Al-Hakim — The All-Wise | الْحَكِيمُ، الذي يضع كل شيء في موضعه | Al-Asma al-Husna (99 Names of Allah) |
| 47 | [`audio/asma-ul-husna/meanings/047-al-wadud-meaning.mp3`](audio/asma-ul-husna/meanings/047-al-wadud-meaning.mp3) | Al-Wadud — The Most Loving | الْوَدُودُ، المحب لعباده الصالحين والمحبوب لهم | Al-Asma al-Husna (99 Names of Allah) |
| 48 | [`audio/asma-ul-husna/meanings/048-al-majid-meaning.mp3`](audio/asma-ul-husna/meanings/048-al-majid-meaning.mp3) | Al-Majid — The Glorious, Most Honorable | الْمَجِيدُ، العظيم الشأن والكرم | Al-Asma al-Husna (99 Names of Allah) |
| 49 | [`audio/asma-ul-husna/meanings/049-al-baith-meaning.mp3`](audio/asma-ul-husna/meanings/049-al-baith-meaning.mp3) | Al-Ba'ith — The Resurrector | الْبَاعِثُ، الذي يبعث الخلق يوم القيامة | Al-Asma al-Husna (99 Names of Allah) |
| 50 | [`audio/asma-ul-husna/meanings/050-ash-shahid-meaning.mp3`](audio/asma-ul-husna/meanings/050-ash-shahid-meaning.mp3) | Ash-Shahid — The All-Witnessing | الشَّهِيدُ، الحاضر المطلع على كل شيء | Al-Asma al-Husna (99 Names of Allah) |
| 51 | [`audio/asma-ul-husna/meanings/051-al-haqq-meaning.mp3`](audio/asma-ul-husna/meanings/051-al-haqq-meaning.mp3) | Al-Haqq — The Absolute Truth | الْحَقُّ، الثابت وجوده وقوله ووعده | Al-Asma al-Husna (99 Names of Allah) |
| 52 | [`audio/asma-ul-husna/meanings/052-al-wakil-meaning.mp3`](audio/asma-ul-husna/meanings/052-al-wakil-meaning.mp3) | Al-Wakil — The Trustee, Disposer of Affairs | الْوَكِيلُ، القائم بأمور عباده المتوكلين عليه | Al-Asma al-Husna (99 Names of Allah) |
| 53 | [`audio/asma-ul-husna/meanings/053-al-qawiyy-meaning.mp3`](audio/asma-ul-husna/meanings/053-al-qawiyy-meaning.mp3) | Al-Qawiyy — The All-Strong | الْقَوِيُّ، ذو القوة التامة التي لا تضعف | Al-Asma al-Husna (99 Names of Allah) |
| 54 | [`audio/asma-ul-husna/meanings/054-al-matin-meaning.mp3`](audio/asma-ul-husna/meanings/054-al-matin-meaning.mp3) | Al-Matin — The Firm, Steadfast | الْمَتِينُ، شديد القوة والقدرة بلا مشقة | Al-Asma al-Husna (99 Names of Allah) |
| 55 | [`audio/asma-ul-husna/meanings/055-al-waliyy-meaning.mp3`](audio/asma-ul-husna/meanings/055-al-waliyy-meaning.mp3) | Al-Waliyy — The Protecting Associate | الْوَلِيُّ، الناصر والمتولي لأمر المؤمنين | Al-Asma al-Husna (99 Names of Allah) |
| 56 | [`audio/asma-ul-husna/meanings/056-al-hamid-meaning.mp3`](audio/asma-ul-husna/meanings/056-al-hamid-meaning.mp3) | Al-Hamid — The Praiseworthy | الْحَمِيدُ، المستحق لكل حمد وثناء | Al-Asma al-Husna (99 Names of Allah) |
| 57 | [`audio/asma-ul-husna/meanings/057-al-muhsi-meaning.mp3`](audio/asma-ul-husna/meanings/057-al-muhsi-meaning.mp3) | Al-Muhsi — The All-Enumerating | الْمُحْصِي، الذي أحصى كل شيء عدداً | Al-Asma al-Husna (99 Names of Allah) |
| 58 | [`audio/asma-ul-husna/meanings/058-al-mubdi-meaning.mp3`](audio/asma-ul-husna/meanings/058-al-mubdi-meaning.mp3) | Al-Mubdi — The Originator | الْمُبْدِئُ، الذي أنشأ الخلق أول مرة | Al-Asma al-Husna (99 Names of Allah) |
| 59 | [`audio/asma-ul-husna/meanings/059-al-muid-meaning.mp3`](audio/asma-ul-husna/meanings/059-al-muid-meaning.mp3) | Al-Mu'id — The Restorer | الْمُعِيدُ، الذي يعيد الخلق بعد الفناء | Al-Asma al-Husna (99 Names of Allah) |
| 60 | [`audio/asma-ul-husna/meanings/060-al-muhyi-meaning.mp3`](audio/asma-ul-husna/meanings/060-al-muhyi-meaning.mp3) | Al-Muhyi — The Giver of Life | الْمُحْيِي، واهب الحياة لكل حي | Al-Asma al-Husna (99 Names of Allah) |
| 61 | [`audio/asma-ul-husna/meanings/061-al-mumit-meaning.mp3`](audio/asma-ul-husna/meanings/061-al-mumit-meaning.mp3) | Al-Mumit — The Bringer of Death | الْمُمِيتُ، مقدر الموت على كل مخلوق | Al-Asma al-Husna (99 Names of Allah) |
| 62 | [`audio/asma-ul-husna/meanings/062-al-hayy-meaning.mp3`](audio/asma-ul-husna/meanings/062-al-hayy-meaning.mp3) | Al-Hayy — The Ever-Living | الْحَيُّ، ذو الحياة الكاملة الأزلية الأبدية | Al-Asma al-Husna (99 Names of Allah) |
| 63 | [`audio/asma-ul-husna/meanings/063-al-qayyum-meaning.mp3`](audio/asma-ul-husna/meanings/063-al-qayyum-meaning.mp3) | Al-Qayyum — The Sustainer, Self-Subsisting | الْقَيُّومُ، القائم بنفسه والمقيم لكل شيء | Al-Asma al-Husna (99 Names of Allah) |
| 64 | [`audio/asma-ul-husna/meanings/064-al-wajid-meaning.mp3`](audio/asma-ul-husna/meanings/064-al-wajid-meaning.mp3) | Al-Wajid — The Perceiver, Finder | الْوَاجِدُ، الغني الذي لا يعوزه شيء | Al-Asma al-Husna (99 Names of Allah) |
| 65 | [`audio/asma-ul-husna/meanings/065-al-majid-meaning.mp3`](audio/asma-ul-husna/meanings/065-al-majid-meaning.mp3) | Al-Majid — The Illustrious, Noble | الْمَاجِدُ، ذو الشرف والكرم الواسع | Al-Asma al-Husna (99 Names of Allah) |
| 66 | [`audio/asma-ul-husna/meanings/066-al-wahid-meaning.mp3`](audio/asma-ul-husna/meanings/066-al-wahid-meaning.mp3) | Al-Wahid — The One | الْوَاحِدُ، المتفرد في ذاته وصفاته | Al-Asma al-Husna (99 Names of Allah) |
| 67 | [`audio/asma-ul-husna/meanings/067-al-ahad-meaning.mp3`](audio/asma-ul-husna/meanings/067-al-ahad-meaning.mp3) | Al-Ahad — The Unique, Only One | الْأَحَدُ، الواحد الذي لا شريك له ولا مثيل | Al-Asma al-Husna (99 Names of Allah) |
| 68 | [`audio/asma-ul-husna/meanings/068-as-samad-meaning.mp3`](audio/asma-ul-husna/meanings/068-as-samad-meaning.mp3) | As-Samad — The Eternal Refuge | الصَّمَدُ، السيد المقصود في جميع الحوائج | Al-Asma al-Husna (99 Names of Allah) |
| 69 | [`audio/asma-ul-husna/meanings/069-al-qadir-meaning.mp3`](audio/asma-ul-husna/meanings/069-al-qadir-meaning.mp3) | Al-Qadir — The Omnipotent | الْقَادِرُ، المتمكن من فعل كل ما يشاء | Al-Asma al-Husna (99 Names of Allah) |
| 70 | [`audio/asma-ul-husna/meanings/070-al-muqtadir-meaning.mp3`](audio/asma-ul-husna/meanings/070-al-muqtadir-meaning.mp3) | Al-Muqtadir — The All-Authoritative | الْمُقْتَدِرُ، عظيم القدرة والسلطان | Al-Asma al-Husna (99 Names of Allah) |
| 71 | [`audio/asma-ul-husna/meanings/071-al-muqaddim-meaning.mp3`](audio/asma-ul-husna/meanings/071-al-muqaddim-meaning.mp3) | Al-Muqaddim — The Expediter | الْمُقَدِّمُ، الذي يقدم ما يشاء بحكمته | Al-Asma al-Husna (99 Names of Allah) |
| 72 | [`audio/asma-ul-husna/meanings/072-al-muakhkhir-meaning.mp3`](audio/asma-ul-husna/meanings/072-al-muakhkhir-meaning.mp3) | Al-Mu'akhkhir — The Delayer | الْمُؤَخِّرُ، الذي يؤخر ما يشاء بحكمته | Al-Asma al-Husna (99 Names of Allah) |
| 73 | [`audio/asma-ul-husna/meanings/073-al-awwal-meaning.mp3`](audio/asma-ul-husna/meanings/073-al-awwal-meaning.mp3) | Al-Awwal — The First | الْأَوَّلُ، السابق لكل شيء بلا بداية | Al-Asma al-Husna (99 Names of Allah) |
| 74 | [`audio/asma-ul-husna/meanings/074-al-akhir-meaning.mp3`](audio/asma-ul-husna/meanings/074-al-akhir-meaning.mp3) | Al-Akhir — The Last | الْآخِرُ، الباقي بعد فناء كل شيء بلا نهاية | Al-Asma al-Husna (99 Names of Allah) |
| 75 | [`audio/asma-ul-husna/meanings/075-az-zahir-meaning.mp3`](audio/asma-ul-husna/meanings/075-az-zahir-meaning.mp3) | Az-Zahir — The Manifest | الظَّاهِرُ، العالي فوق كل شيء بآياته | Al-Asma al-Husna (99 Names of Allah) |
| 76 | [`audio/asma-ul-husna/meanings/076-al-batin-meaning.mp3`](audio/asma-ul-husna/meanings/076-al-batin-meaning.mp3) | Al-Batin — The Hidden One | الْبَاطِنُ، العالم بكل خفي ودقيق | Al-Asma al-Husna (99 Names of Allah) |
| 77 | [`audio/asma-ul-husna/meanings/077-al-wali-meaning.mp3`](audio/asma-ul-husna/meanings/077-al-wali-meaning.mp3) | Al-Wali — The Governor, Patron | الْوَالِي، المالك المدبر لجميع شؤون الخلق | Al-Asma al-Husna (99 Names of Allah) |
| 78 | [`audio/asma-ul-husna/meanings/078-al-mutaali-meaning.mp3`](audio/asma-ul-husna/meanings/078-al-mutaali-meaning.mp3) | Al-Muta'ali — The Self-Exalted | الْمُتَعَالِي، المتنزه عن صفات المخلوقين | Al-Asma al-Husna (99 Names of Allah) |
| 79 | [`audio/asma-ul-husna/meanings/079-al-barr-meaning.mp3`](audio/asma-ul-husna/meanings/079-al-barr-meaning.mp3) | Al-Barr — The Source of Goodness | الْبَرُّ، كثير الإحسان واللطف بعباده | Al-Asma al-Husna (99 Names of Allah) |
| 80 | [`audio/asma-ul-husna/meanings/080-at-tawwab-meaning.mp3`](audio/asma-ul-husna/meanings/080-at-tawwab-meaning.mp3) | At-Tawwab — The Ever-Pardoning | التَّوَّابُ، الذي يوفق للتوبة ويقبلها | Al-Asma al-Husna (99 Names of Allah) |
| 81 | [`audio/asma-ul-husna/meanings/081-al-muntaqim-meaning.mp3`](audio/asma-ul-husna/meanings/081-al-muntaqim-meaning.mp3) | Al-Muntaqim — The Avenger | الْمُنْتَقِمُ، المعاقب للظالمين بعدله | Al-Asma al-Husna (99 Names of Allah) |
| 82 | [`audio/asma-ul-husna/meanings/082-al-afuww-meaning.mp3`](audio/asma-ul-husna/meanings/082-al-afuww-meaning.mp3) | Al-Afuww — The Pardoner | الْعَفُوُّ، الذي يمحو الذنوب ويتجاوز عنها | Al-Asma al-Husna (99 Names of Allah) |
| 83 | [`audio/asma-ul-husna/meanings/083-ar-rauf-meaning.mp3`](audio/asma-ul-husna/meanings/083-ar-rauf-meaning.mp3) | Ar-Ra'uf — The Most Kind | الرَّءُوفُ، شديد الرحمة والشفقة بالعباد | Al-Asma al-Husna (99 Names of Allah) |
| 84 | [`audio/asma-ul-husna/meanings/084-malik-ul-mulk-meaning.mp3`](audio/asma-ul-husna/meanings/084-malik-ul-mulk-meaning.mp3) | Malik-ul-Mulk — Master of the Kingdom | مَالِكُ الْمُلْكِ، الذي يؤتي الملك من يشاء | Al-Asma al-Husna (99 Names of Allah) |
| 85 | [`audio/asma-ul-husna/meanings/085-dhul-jalali-wal-ikram-meaning.mp3`](audio/asma-ul-husna/meanings/085-dhul-jalali-wal-ikram-meaning.mp3) | Dhul-Jalali wal-Ikram — Possessor of Glory and Honor | ذُو الْجَلَالِ وَالْإِكْرَامِ، أهل الإجلال والتعظيم… | Al-Asma al-Husna (99 Names of Allah) |
| 86 | [`audio/asma-ul-husna/meanings/086-al-muqsit-meaning.mp3`](audio/asma-ul-husna/meanings/086-al-muqsit-meaning.mp3) | Al-Muqsit — The Equitable | الْمُقْسِطُ، العادل الذي ينصف المظلوم | Al-Asma al-Husna (99 Names of Allah) |
| 87 | [`audio/asma-ul-husna/meanings/087-al-jami-meaning.mp3`](audio/asma-ul-husna/meanings/087-al-jami-meaning.mp3) | Al-Jami — The Gatherer | الْجَامِعُ، الجامع للخلق يوم لا ريب فيه | Al-Asma al-Husna (99 Names of Allah) |
| 88 | [`audio/asma-ul-husna/meanings/088-al-ghaniyy-meaning.mp3`](audio/asma-ul-husna/meanings/088-al-ghaniyy-meaning.mp3) | Al-Ghaniyy — The Self-Sufficient | الْغَنِيُّ، المستغني عن كل ما سواه | Al-Asma al-Husna (99 Names of Allah) |
| 89 | [`audio/asma-ul-husna/meanings/089-al-mughni-meaning.mp3`](audio/asma-ul-husna/meanings/089-al-mughni-meaning.mp3) | Al-Mughni — The Enricher | الْمُغْنِي، الذي يغني عباده من فضله | Al-Asma al-Husna (99 Names of Allah) |
| 90 | [`audio/asma-ul-husna/meanings/090-al-mani-meaning.mp3`](audio/asma-ul-husna/meanings/090-al-mani-meaning.mp3) | Al-Mani — The Withholder, Preventer | الْمَانِعُ، الذي يمنع الضرر عن أوليائه | Al-Asma al-Husna (99 Names of Allah) |
| 91 | [`audio/asma-ul-husna/meanings/091-ad-darr-meaning.mp3`](audio/asma-ul-husna/meanings/091-ad-darr-meaning.mp3) | Ad-Darr — The Distresser | الضَّارُّ، المقدر للابتلاء بحكمته | Al-Asma al-Husna (99 Names of Allah) |
| 92 | [`audio/asma-ul-husna/meanings/092-an-nafi-meaning.mp3`](audio/asma-ul-husna/meanings/092-an-nafi-meaning.mp3) | An-Nafi — The Propitious, Benefactor | النَّافِعُ، الموصل للنفع والخير لمن يشاء | Al-Asma al-Husna (99 Names of Allah) |
| 93 | [`audio/asma-ul-husna/meanings/093-an-nur-meaning.mp3`](audio/asma-ul-husna/meanings/093-an-nur-meaning.mp3) | An-Nur — The Light | النُّورُ، منور السماوات والأرض والقلوب | Al-Asma al-Husna (99 Names of Allah) |
| 94 | [`audio/asma-ul-husna/meanings/094-al-hadi-meaning.mp3`](audio/asma-ul-husna/meanings/094-al-hadi-meaning.mp3) | Al-Hadi — The Guide | الْهَادِي، المرشد إلى الصراط المستقيم | Al-Asma al-Husna (99 Names of Allah) |
| 95 | [`audio/asma-ul-husna/meanings/095-al-badi-meaning.mp3`](audio/asma-ul-husna/meanings/095-al-badi-meaning.mp3) | Al-Badi — The Incomparable Originator | الْبَدِيعُ، خالق الكون على غير مثال سابق | Al-Asma al-Husna (99 Names of Allah) |
| 96 | [`audio/asma-ul-husna/meanings/096-al-baqi-meaning.mp3`](audio/asma-ul-husna/meanings/096-al-baqi-meaning.mp3) | Al-Baqi — The Everlasting | الْبَاقِي، الدائم الذي لا يزول ولا يفنى | Al-Asma al-Husna (99 Names of Allah) |
| 97 | [`audio/asma-ul-husna/meanings/097-al-warith-meaning.mp3`](audio/asma-ul-husna/meanings/097-al-warith-meaning.mp3) | Al-Warith — The Inheritor | الْوَارِثُ، الباقي بعد فناء الخلق أجمعين | Al-Asma al-Husna (99 Names of Allah) |
| 98 | [`audio/asma-ul-husna/meanings/098-ar-rashid-meaning.mp3`](audio/asma-ul-husna/meanings/098-ar-rashid-meaning.mp3) | Ar-Rashid — The Guide to the Right Path | الرَّشِيدُ، المرشد للخير بحكمته التامة | Al-Asma al-Husna (99 Names of Allah) |
| 99 | [`audio/asma-ul-husna/meanings/099-as-sabur-meaning.mp3`](audio/asma-ul-husna/meanings/099-as-sabur-meaning.mp3) | As-Sabur — The Most Patient | الصَّبُورُ، الحليم الذي يمهل العصاة ليتوبوا | Al-Asma al-Husna (99 Names of Allah) |

</details>

### [99 Names of Prophet ﷺ](audio/asma-un-nabi/) ([`audio/asma-un-nabi/`](audio/asma-un-nabi/) — 99 Tracks)

<details>
<summary>99 Names of Prophet ﷺ — 99 tracks</summary>

Folder: [`audio/asma-un-nabi/`](audio/asma-un-nabi/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/asma-un-nabi/001-muhammad.mp3`](audio/asma-un-nabi/001-muhammad.mp3) | Muhammad | مُحَمَّدٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 2 | [`audio/asma-un-nabi/002-ahmad.mp3`](audio/asma-un-nabi/002-ahmad.mp3) | Ahmad | أَحْمَدُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 3 | [`audio/asma-un-nabi/003-al-mustafa.mp3`](audio/asma-un-nabi/003-al-mustafa.mp3) | Al-Mustafa | الْمُصْطَفَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 4 | [`audio/asma-un-nabi/004-al-amin.mp3`](audio/asma-un-nabi/004-al-amin.mp3) | Al-Amin | الْأَمِينُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 5 | [`audio/asma-un-nabi/005-as-sadiq.mp3`](audio/asma-un-nabi/005-as-sadiq.mp3) | As-Sadiq | الصَّادِقُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 6 | [`audio/asma-un-nabi/006-rasulullah.mp3`](audio/asma-un-nabi/006-rasulullah.mp3) | Rasulullah | رَسُولُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 7 | [`audio/asma-un-nabi/007-nabiyyur-rahmah.mp3`](audio/asma-un-nabi/007-nabiyyur-rahmah.mp3) | Nabiyyur-Rahmah | نَبِيُّ الرَّحْمَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 8 | [`audio/asma-un-nabi/008-rahmatul-lil-alamin.mp3`](audio/asma-un-nabi/008-rahmatul-lil-alamin.mp3) | Rahmatul-lil-'Alamin | رَحْمَةٌ لِّلْعَالَمِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 9 | [`audio/asma-un-nabi/009-khatamun-nabiyyin.mp3`](audio/asma-un-nabi/009-khatamun-nabiyyin.mp3) | Khatamun-Nabiyyin | خَاتَمُ النَّبِيِّينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 10 | [`audio/asma-un-nabi/010-al-mahi.mp3`](audio/asma-un-nabi/010-al-mahi.mp3) | Al-Mahi | الْمَاحِي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 11 | [`audio/asma-un-nabi/011-al-hashir.mp3`](audio/asma-un-nabi/011-al-hashir.mp3) | Al-Hashir | الْحَاشِرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 12 | [`audio/asma-un-nabi/012-al-aqib.mp3`](audio/asma-un-nabi/012-al-aqib.mp3) | Al-Aqib | الْعَاقِبُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 13 | [`audio/asma-un-nabi/013-as-sirajul-munir.mp3`](audio/asma-un-nabi/013-as-sirajul-munir.mp3) | As-Sirajul-Munir | السِّرَاجُ الْمُنِيرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 14 | [`audio/asma-un-nabi/014-al-bashir.mp3`](audio/asma-un-nabi/014-al-bashir.mp3) | Al-Bashir | الْبَشِيرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 15 | [`audio/asma-un-nabi/015-an-nadhir.mp3`](audio/asma-un-nabi/015-an-nadhir.mp3) | An-Nadhir | النَّذِيرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 16 | [`audio/asma-un-nabi/016-ash-shahid.mp3`](audio/asma-un-nabi/016-ash-shahid.mp3) | Ash-Shahid | الشَّاهِدُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 17 | [`audio/asma-un-nabi/017-ash-shafi.mp3`](audio/asma-un-nabi/017-ash-shafi.mp3) | Ash-Shafi | الشَّافِعُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 18 | [`audio/asma-un-nabi/018-al-mushaffa.mp3`](audio/asma-un-nabi/018-al-mushaffa.mp3) | Al-Mushaffa | الْمُشَفَّعُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 19 | [`audio/asma-un-nabi/019-ar-rauf.mp3`](audio/asma-un-nabi/019-ar-rauf.mp3) | Ar-Ra'uf | الرَّءُوفُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 20 | [`audio/asma-un-nabi/020-ar-rahim.mp3`](audio/asma-un-nabi/020-ar-rahim.mp3) | Ar-Rahim | الرَّحِيمُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 21 | [`audio/asma-un-nabi/021-al-mujtaba.mp3`](audio/asma-un-nabi/021-al-mujtaba.mp3) | Al-Mujtaba | الْمُجْتَبَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 22 | [`audio/asma-un-nabi/022-al-murtada.mp3`](audio/asma-un-nabi/022-al-murtada.mp3) | Al-Murtada | الْمُرْتَضَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 23 | [`audio/asma-un-nabi/023-habibullah.mp3`](audio/asma-un-nabi/023-habibullah.mp3) | Habibullah | حَبِيبُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 24 | [`audio/asma-un-nabi/024-khalilullah.mp3`](audio/asma-un-nabi/024-khalilullah.mp3) | Khalilullah | خَلِيلُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 25 | [`audio/asma-un-nabi/025-safiyyullah.mp3`](audio/asma-un-nabi/025-safiyyullah.mp3) | Safiyyullah | صَفِيُّ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 26 | [`audio/asma-un-nabi/026-abdullah.mp3`](audio/asma-un-nabi/026-abdullah.mp3) | Abdullah | عَبْدُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 27 | [`audio/asma-un-nabi/027-an-nabiyyul-ummi.mp3`](audio/asma-un-nabi/027-an-nabiyyul-ummi.mp3) | An-Nabiyyul-Ummi | النَّبِيُّ الْأُمِّيُّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 28 | [`audio/asma-un-nabi/028-sayyidul-mursalin.mp3`](audio/asma-un-nabi/028-sayyidul-mursalin.mp3) | Sayyidul-Mursalin | سَيِّدُ الْمُرْسَلِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 29 | [`audio/asma-un-nabi/029-imamul-muttaqin.mp3`](audio/asma-un-nabi/029-imamul-muttaqin.mp3) | Imamul-Muttaqin | إِمَامُ الْمُتَّقِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 30 | [`audio/asma-un-nabi/030-qaidul-ghurril-muhajjalin.mp3`](audio/asma-un-nabi/030-qaidul-ghurril-muhajjalin.mp3) | Qa'idul-Ghurril-Muhajjalin | قَائِدُ الْغُرِّ الْمُحَجَّلِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 31 | [`audio/asma-un-nabi/031-al-muzzammil.mp3`](audio/asma-un-nabi/031-al-muzzammil.mp3) | Al-Muzzammil | الْمُزَّمِّلُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 32 | [`audio/asma-un-nabi/032-al-muddaththir.mp3`](audio/asma-un-nabi/032-al-muddaththir.mp3) | Al-Muddaththir | الْمُدَّثِّرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 33 | [`audio/asma-un-nabi/033-ta-ha.mp3`](audio/asma-un-nabi/033-ta-ha.mp3) | Ta-Ha | طٰهٰ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 34 | [`audio/asma-un-nabi/034-ya-sin.mp3`](audio/asma-un-nabi/034-ya-sin.mp3) | Ya-Sin | يٰسٓ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 35 | [`audio/asma-un-nabi/035-ad-dai-ilallah.mp3`](audio/asma-un-nabi/035-ad-dai-ilallah.mp3) | Ad-Da'i ilallah | الدَّاعِي إِلَى اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 36 | [`audio/asma-un-nabi/036-al-hadi.mp3`](audio/asma-un-nabi/036-al-hadi.mp3) | Al-Hadi | الْهَادِي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 37 | [`audio/asma-un-nabi/037-al-mahdi.mp3`](audio/asma-un-nabi/037-al-mahdi.mp3) | Al-Mahdi | الْمَهْدِيُّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 38 | [`audio/asma-un-nabi/038-an-nur.mp3`](audio/asma-un-nabi/038-an-nur.mp3) | An-Nur | النُّورُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 39 | [`audio/asma-un-nabi/039-nabiyyut-tawbah.mp3`](audio/asma-un-nabi/039-nabiyyut-tawbah.mp3) | Nabiyyut-Tawbah | نَبِيُّ التَّوْبَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 40 | [`audio/asma-un-nabi/040-sahibush-shafaah.mp3`](audio/asma-un-nabi/040-sahibush-shafaah.mp3) | Sahibush-Shafa'ah | صَاحِبُ الشَّفَاعَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 41 | [`audio/asma-un-nabi/041-sahibul-kawthar.mp3`](audio/asma-un-nabi/041-sahibul-kawthar.mp3) | Sahibul-Kawthar | صَاحِبُ الْكَوْثَرِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 42 | [`audio/asma-un-nabi/042-sahibul-maqamil-mahmud.mp3`](audio/asma-un-nabi/042-sahibul-maqamil-mahmud.mp3) | Sahibul-Maqamil-Mahmud | صَاحِبُ الْمَقَامِ الْمَحْمُودِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 43 | [`audio/asma-un-nabi/043-sahibul-liwa.mp3`](audio/asma-un-nabi/043-sahibul-liwa.mp3) | Sahibul-Liwa | صَاحِبُ اللِّوَاءِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 44 | [`audio/asma-un-nabi/044-al-mansur.mp3`](audio/asma-un-nabi/044-al-mansur.mp3) | Al-Mansur | الْمَنْصُورُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 45 | [`audio/asma-un-nabi/045-al-muayyad.mp3`](audio/asma-un-nabi/045-al-muayyad.mp3) | Al-Mu'ayyad | الْمُؤَيَّدُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 46 | [`audio/asma-un-nabi/046-al-mukhtar.mp3`](audio/asma-un-nabi/046-al-mukhtar.mp3) | Al-Mukhtar | الْمُخْتَارُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 47 | [`audio/asma-un-nabi/047-al-karim.mp3`](audio/asma-un-nabi/047-al-karim.mp3) | Al-Karim | الْكَرِيمُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 48 | [`audio/asma-un-nabi/048-al-halim.mp3`](audio/asma-un-nabi/048-al-halim.mp3) | Al-Halim | الْحَلِيمُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 49 | [`audio/asma-un-nabi/049-al-mubashshir.mp3`](audio/asma-un-nabi/049-al-mubashshir.mp3) | Al-Mubashshir | الْمُبَشِّرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 50 | [`audio/asma-un-nabi/050-sayyidu-waladi-adam.mp3`](audio/asma-un-nabi/050-sayyidu-waladi-adam.mp3) | Sayyidu Waladi Adam | سَيِّدُ وَلَدِ آدَمَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 51 | [`audio/asma-un-nabi/051-hamid.mp3`](audio/asma-un-nabi/051-hamid.mp3) | Hamid | حَامِدٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 52 | [`audio/asma-un-nabi/052-mahmud.mp3`](audio/asma-un-nabi/052-mahmud.mp3) | Mahmud | مَحْمُودٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 53 | [`audio/asma-un-nabi/053-qasim.mp3`](audio/asma-un-nabi/053-qasim.mp3) | Qasim | قَاسِمٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 54 | [`audio/asma-un-nabi/054-fatih.mp3`](audio/asma-un-nabi/054-fatih.mp3) | Fatih | فَاتِحٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 55 | [`audio/asma-un-nabi/055-tahir.mp3`](audio/asma-un-nabi/055-tahir.mp3) | Tahir | طَاهِرٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 56 | [`audio/asma-un-nabi/056-mutahhar.mp3`](audio/asma-un-nabi/056-mutahhar.mp3) | Mutahhar | مُطَهَّرٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 57 | [`audio/asma-un-nabi/057-tayyib.mp3`](audio/asma-un-nabi/057-tayyib.mp3) | Tayyib | طَيِّبٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 58 | [`audio/asma-un-nabi/058-sayyid.mp3`](audio/asma-un-nabi/058-sayyid.mp3) | Sayyid | سَيِّدٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 59 | [`audio/asma-un-nabi/059-rasulur-rahmah.mp3`](audio/asma-un-nabi/059-rasulur-rahmah.mp3) | Rasulur-Rahmah | رَسُولُ الرَّحْمَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 60 | [`audio/asma-un-nabi/060-qayyim.mp3`](audio/asma-un-nabi/060-qayyim.mp3) | Qayyim | قَيِّمٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 61 | [`audio/asma-un-nabi/061-jami.mp3`](audio/asma-un-nabi/061-jami.mp3) | Jami | جَامِعٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 62 | [`audio/asma-un-nabi/062-muqtafi.mp3`](audio/asma-un-nabi/062-muqtafi.mp3) | Muqtafi | مُقْتَفِي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 63 | [`audio/asma-un-nabi/063-muqaffi.mp3`](audio/asma-un-nabi/063-muqaffi.mp3) | Muqaffi | مُقَفِّي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 64 | [`audio/asma-un-nabi/064-rasulul-malahim.mp3`](audio/asma-un-nabi/064-rasulul-malahim.mp3) | Rasulul-Malahim | رَسُولُ الْمَلَاحِمِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 65 | [`audio/asma-un-nabi/065-rasulur-rahah.mp3`](audio/asma-un-nabi/065-rasulur-rahah.mp3) | Rasulur-Rahah | رَسُولُ الرَّاحَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 66 | [`audio/asma-un-nabi/066-kamil.mp3`](audio/asma-un-nabi/066-kamil.mp3) | Kamil | كَامِلٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 67 | [`audio/asma-un-nabi/067-iklil.mp3`](audio/asma-un-nabi/067-iklil.mp3) | Iklil | إِكْلِيلٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 68 | [`audio/asma-un-nabi/068-musaddiq.mp3`](audio/asma-un-nabi/068-musaddiq.mp3) | Musaddiq | مُصَدِّقٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 69 | [`audio/asma-un-nabi/069-dhu-quwwah.mp3`](audio/asma-un-nabi/069-dhu-quwwah.mp3) | Dhu Quwwah | ذُو قُوَّةٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 70 | [`audio/asma-un-nabi/070-dhu-hurmah.mp3`](audio/asma-un-nabi/070-dhu-hurmah.mp3) | Dhu Hurmah | ذُو حُرْمَةٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 71 | [`audio/asma-un-nabi/071-dhu-makanah.mp3`](audio/asma-un-nabi/071-dhu-makanah.mp3) | Dhu Makanah | ذُو مَكَانَةٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 72 | [`audio/asma-un-nabi/072-dhu-izz.mp3`](audio/asma-un-nabi/072-dhu-izz.mp3) | Dhu Izz | ذُو عِزٍّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 73 | [`audio/asma-un-nabi/073-dhu-fadl.mp3`](audio/asma-un-nabi/073-dhu-fadl.mp3) | Dhu Fadl | ذُو فَضْلٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 74 | [`audio/asma-un-nabi/074-muta.mp3`](audio/asma-un-nabi/074-muta.mp3) | Muta' | مُطَاعٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 75 | [`audio/asma-un-nabi/075-muti.mp3`](audio/asma-un-nabi/075-muti.mp3) | Muti' | مُطِيعٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 76 | [`audio/asma-un-nabi/076-qadamu-sidq.mp3`](audio/asma-un-nabi/076-qadamu-sidq.mp3) | Qadamu Sidq | قَدَمُ صِدْقٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 77 | [`audio/asma-un-nabi/077-rahmah.mp3`](audio/asma-un-nabi/077-rahmah.mp3) | Rahmah | رَحْمَةٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 78 | [`audio/asma-un-nabi/078-bushra.mp3`](audio/asma-un-nabi/078-bushra.mp3) | Bushra | بُشْرَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 79 | [`audio/asma-un-nabi/079-ghawth.mp3`](audio/asma-un-nabi/079-ghawth.mp3) | Ghawth | غَوْثٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 80 | [`audio/asma-un-nabi/080-ghayth.mp3`](audio/asma-un-nabi/080-ghayth.mp3) | Ghayth | غَيْثٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 81 | [`audio/asma-un-nabi/081-ghiyath.mp3`](audio/asma-un-nabi/081-ghiyath.mp3) | Ghiyath | غِيَاثٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 82 | [`audio/asma-un-nabi/082-nimatullah.mp3`](audio/asma-un-nabi/082-nimatullah.mp3) | Ni'matullah | نِعْمَةُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 83 | [`audio/asma-un-nabi/083-hadiyyatullah.mp3`](audio/asma-un-nabi/083-hadiyyatullah.mp3) | Hadiyyatullah | هَدِيَّةُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 84 | [`audio/asma-un-nabi/084-urwah-wuthqa.mp3`](audio/asma-un-nabi/084-urwah-wuthqa.mp3) | Urwah Wuthqa | عُرْوَةٌ وُثْقَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 85 | [`audio/asma-un-nabi/085-siratullah.mp3`](audio/asma-un-nabi/085-siratullah.mp3) | Siratullah | صِرَاطُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 86 | [`audio/asma-un-nabi/086-sirat-mustaqim.mp3`](audio/asma-un-nabi/086-sirat-mustaqim.mp3) | Sirat Mustaqim | صِرَاطٌ مُسْتَقِيمٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 87 | [`audio/asma-un-nabi/087-dhikrullah.mp3`](audio/asma-un-nabi/087-dhikrullah.mp3) | Dhikrullah | ذِكْرُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 88 | [`audio/asma-un-nabi/088-sayfullah.mp3`](audio/asma-un-nabi/088-sayfullah.mp3) | Sayfullah | سَيْفُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 89 | [`audio/asma-un-nabi/089-hizbullah.mp3`](audio/asma-un-nabi/089-hizbullah.mp3) | Hizbullah | حِزْبُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 90 | [`audio/asma-un-nabi/090-an-najmuth-thaqib.mp3`](audio/asma-un-nabi/090-an-najmuth-thaqib.mp3) | An-Najmuth-Thaqib | النَّجْمُ الثَّاقِبُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 91 | [`audio/asma-un-nabi/091-mubin.mp3`](audio/asma-un-nabi/091-mubin.mp3) | Mubin | مُبِينٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 92 | [`audio/asma-un-nabi/092-muqarrab.mp3`](audio/asma-un-nabi/092-muqarrab.mp3) | Muqarrab | مُقَرَّبٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 93 | [`audio/asma-un-nabi/093-sahibul-buraq.mp3`](audio/asma-un-nabi/093-sahibul-buraq.mp3) | Sahibul-Buraq | صَاحِبُ الْبُرَاقِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 94 | [`audio/asma-un-nabi/094-sahibul-miraj.mp3`](audio/asma-un-nabi/094-sahibul-miraj.mp3) | Sahibul-Mi'raj | صَاحِبُ الْمِعْرَاجِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 95 | [`audio/asma-un-nabi/095-sahibul-hujjah.mp3`](audio/asma-un-nabi/095-sahibul-hujjah.mp3) | Sahibul-Hujjah | صَاحِبُ الْحُجَّةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 96 | [`audio/asma-un-nabi/096-sahibul-bayan.mp3`](audio/asma-un-nabi/096-sahibul-bayan.mp3) | Sahibul-Bayan | صَاحِبُ الْبَيَانِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 97 | [`audio/asma-un-nabi/097-waliyy.mp3`](audio/asma-un-nabi/097-waliyy.mp3) | Waliyy | وَلِيٌّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 98 | [`audio/asma-un-nabi/098-nasih.mp3`](audio/asma-un-nabi/098-nasih.mp3) | Nasih | نَاصِحٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 99 | [`audio/asma-un-nabi/099-uswatun-hasanah.mp3`](audio/asma-un-nabi/099-uswatun-hasanah.mp3) | Uswatun Hasanah | أُسْوَةٌ حَسَنَةٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |

</details>

### [Six Kalimas of Islam](audio/kalimas/) ([`audio/kalimas/`](audio/kalimas/) — 6 Tracks)

<details>
<summary>Six Kalimas of Islam — 6 tracks</summary>

Folder: [`audio/kalimas/`](audio/kalimas/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/kalimas/01-tayyibah-purity.mp3`](audio/kalimas/01-tayyibah-purity.mp3) | 1st Kalima — Tayyibah (Purity) | لَا إِلَٰهَ إِلَّا اللَّهُ مُحَمَّدٌ رَسُولُ اللَّهِ | Six Kalimas of Islam |
| 2 | [`audio/kalimas/02-shahadah-testimony.mp3`](audio/kalimas/02-shahadah-testimony.mp3) | 2nd Kalima — Shahadah (Testimony) | أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَ… | Six Kalimas of Islam |
| 3 | [`audio/kalimas/03-tamjid-glorification.mp3`](audio/kalimas/03-tamjid-glorification.mp3) | 3rd Kalima — Tamjid (Glorification) | سُبْحَانَ اللَّهِ وَالْحَمْدُ لِلَّهِ وَلَا إِلَٰهَ… | Six Kalimas of Islam |
| 4 | [`audio/kalimas/04-tawhid-oneness.mp3`](audio/kalimas/04-tawhid-oneness.mp3) | 4th Kalima — Tawhid (Oneness) | لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ… | Six Kalimas of Islam |
| 5 | [`audio/kalimas/05-istighfar-penitence.mp3`](audio/kalimas/05-istighfar-penitence.mp3) | 5th Kalima — Istighfar (Penitence) | أَسْتَغْفِرُ اللَّهَ رَبِّي مِنْ كُلِّ ذَنْبٍ أَذْنَ… | Six Kalimas of Islam |
| 6 | [`audio/kalimas/06-radd-ul-kufr-rejection-of-disbelief.mp3`](audio/kalimas/06-radd-ul-kufr-rejection-of-disbelief.mp3) | 6th Kalima — Radd-ul-Kufr (Rejection of Disbelief) | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ أَنْ أُشْرِكَ بِ… | Six Kalimas of Islam |

</details>

### [Durood & Salawat](audio/durood/) ([`audio/durood/`](audio/durood/) — 16 Tracks)

<details>
<summary>Durood &amp; Salawat — 16 tracks</summary>

Folder: [`audio/durood/`](audio/durood/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/durood/01-durood-e-ibrahimi-in-salah.mp3`](audio/durood/01-durood-e-ibrahimi-in-salah.mp3) | Durood-e-Ibrahimi (In Salah) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 |
| 2 | [`audio/durood/02-short-prophetic-salawat.mp3`](audio/durood/02-short-prophetic-salawat.mp3) | Short Prophetic Salawat | صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ | Sahih Muslim 408 |
| 3 | [`audio/durood/03-salawat-on-the-unlettered-prophet.mp3`](audio/durood/03-salawat-on-the-unlettered-prophet.mp3) | Salawat on the Unlettered Prophet | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ النَّبِيِّ الْأُمِّ… | Sahih Ibn Khuzaymah |
| 4 | [`audio/durood/04-salawat-entering-the-mosque.mp3`](audio/durood/04-salawat-entering-the-mosque.mp3) | Salawat Entering the Mosque | بِسْمِ اللَّهِ وَالصَّلَاةُ وَالسَّلَامُ عَلَى رَسُو… | Sunan Abi Dawud 465 |
| 5 | [`audio/durood/05-salawat-for-family-and-wives.mp3`](audio/durood/05-salawat-for-family-and-wives.mp3) | Salawat on the Prophet, his wives and descendants | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَأَزْوَاجِهِ وَذُر… | Sahih Bukhari 3369 |
| 6 | [`audio/durood/06-salawat-abdika-wa-rasulika.mp3`](audio/durood/06-salawat-abdika-wa-rasulika.mp3) | Salawat: Your servant and Messenger | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ عَبْدِكَ وَرَسُولِك… | Sahih Bukhari 3370 |
| 7 | [`audio/durood/07-short-salawat-family.mp3`](audio/durood/07-short-salawat-family.mp3) | Short Salawat on the Prophet and his family | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 (wording) |
| 8 | [`audio/durood/08-salawat-before-dua.mp3`](audio/durood/08-salawat-before-dua.mp3) | Salawat before supplication | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 |
| 9 | [`audio/durood/09-salawat-wa-sallim.mp3`](audio/durood/09-salawat-wa-sallim.mp3) | Salawat and peace upon the Prophet | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَسَلِّمْ | Sahih Muslim 408 (meaning) |
| 10 | [`audio/durood/10-quranic-salawat-verse.mp3`](audio/durood/10-quranic-salawat-verse.mp3) | Quranic verse on Salawat (33:56) | إِنَّ اللَّهَ وَمَلَائِكَتَهُ يُصَلُّونَ عَلَى النَّ… | Quran 33:56 |
| 11 | [`audio/durood/11-salawat-al-fatih.mp3`](audio/durood/11-salawat-al-fatih.mp3) | Salawat al-Fatih (The Opening) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ الْفَاتِ… | Popular Salawat — widely recited, no direct hadith narration |
| 12 | [`audio/durood/12-salawat-al-nariyah.mp3`](audio/durood/12-salawat-al-nariyah.mp3) | Salawat al-Nariyah / al-Kamilah | اللَّهُمَّ صَلِّ صَلَاةً كَامِلَةً وَسَلِّمْ سَلَامً… | Popular Salawat — widely recited, no direct hadith narration |
| 13 | [`audio/durood/13-durood-tanjeena.mp3`](audio/durood/13-durood-tanjeena.mp3) | Durood-e-Tanjeena (Salawat of Deliverance) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى… | Popular Salawat — widely recited, no direct hadith narration |
| 14 | [`audio/durood/14-durood-shifa.mp3`](audio/durood/14-durood-shifa.mp3) | Durood-e-Shifa (Salawat of Healing) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ طِبِّ ال… | Popular Salawat — widely recited, no direct hadith narration |
| 15 | [`audio/durood/15-durood-lakhi.mp3`](audio/durood/15-durood-lakhi.mp3) | Durood-e-Lakhi (Salawat of Countless Rewards) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى… | Popular Salawat — widely recited, no direct hadith narration |
| 16 | [`audio/durood/16-salawat-on-the-unlettered-prophet-family.mp3`](audio/durood/16-salawat-on-the-unlettered-prophet-family.mp3) | Salawat on the Unlettered Prophet and his family | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ النَّبِيِّ الْأُمِّ… | Sahih Ibn Khuzaymah — authentic wording |

</details>

### [Daily Tasbihat & Invocations](audio/tasbih/) ([`audio/tasbih/`](audio/tasbih/) — 30 Tracks)

<details>
<summary>Daily Tasbihat &amp; Invocations — 30 tracks</summary>

Folder: [`audio/tasbih/`](audio/tasbih/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/tasbih/01-subhanallah.mp3`](audio/tasbih/01-subhanallah.mp3) | Glory be to Allah | سُبْحَانَ اللَّهِ | Authentic Daily Tasbihat |
| 2 | [`audio/tasbih/02-alhamdulillah.mp3`](audio/tasbih/02-alhamdulillah.mp3) | All praise is due to Allah | الْحَمْدُ لِلَّهِ | Authentic Daily Tasbihat |
| 3 | [`audio/tasbih/03-allahu-akbar.mp3`](audio/tasbih/03-allahu-akbar.mp3) | Allah is the Greatest | اللَّهُ أَكْبَرُ | Authentic Daily Tasbihat |
| 4 | [`audio/tasbih/04-astaghfirullah.mp3`](audio/tasbih/04-astaghfirullah.mp3) | I seek forgiveness from Allah the Almighty | أَسْتَغْفِرُ اللَّهَ الْعَظِيمَ | Authentic Daily Tasbihat |
| 5 | [`audio/tasbih/05-la-ilaha-illallah-wahdahu.mp3`](audio/tasbih/05-la-ilaha-illallah-wahdahu.mp3) | There is no deity except Allah alone without partner | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ | Authentic Daily Tasbihat |
| 6 | [`audio/tasbih/06-subhanallahi-wa-bihamdihi.mp3`](audio/tasbih/06-subhanallahi-wa-bihamdihi.mp3) | Glory and praise be to Allah, Glory be to Allah the Supreme | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ ال… | Authentic Daily Tasbihat |
| 7 | [`audio/tasbih/07-la-hawla-wa-la-quwwata-illa-billah.mp3`](audio/tasbih/07-la-hawla-wa-la-quwwata-illa-billah.mp3) | There is no power nor might except with Allah | لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ | Authentic Daily Tasbihat |
| 8 | [`audio/tasbih/08-hasbunallahu-wa-nimal-wakeel.mp3`](audio/tasbih/08-hasbunallahu-wa-nimal-wakeel.mp3) | HasbunAllahu wa Ni'mal Wakeel | حَسْبُنَا اللَّهُ وَنِعْمَ الْوَكِيلُ | Quran 3:173 &amp; Sahih Bukhari 4563 |
| 9 | [`audio/tasbih/09-ya-hayyu-ya-qayyum-bi-rahmatika-astaghith.mp3`](audio/tasbih/09-ya-hayyu-ya-qayyum-bi-rahmatika-astaghith.mp3) | Ya Hayyu Ya Qayyum Bi-Rahmatika Astaghith | يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ | Jami at-Tirmidhi 3524 |
| 10 | [`audio/tasbih/10-ya-latif.mp3`](audio/tasbih/10-ya-latif.mp3) | Ya Latif (The Subtle &amp; Kind) | يَا لَطِيفُ | Invocation by Asma-ul-Husna |
| 11 | [`audio/tasbih/11-ya-razzaq-ya-fattah.mp3`](audio/tasbih/11-ya-razzaq-ya-fattah.mp3) | Ya Razzaq, Ya Fattah | يَا رَزَّاقُ يَا فَتَّاحُ | Invocation by Asma-ul-Husna |
| 12 | [`audio/tasbih/12-ya-shafi-healing-invocation.mp3`](audio/tasbih/12-ya-shafi-healing-invocation.mp3) | Ya Shafi (Healing Invocation) | يَا شَافِي اِشْفِ أَنْتَ الشَّافِي لَا شِفَاءَ إِلَّ… | Sahih Bukhari &amp; Muslim |
| 13 | [`audio/tasbih/13-subhanallah-wa-bihamdihi-subhanallahil-adheem.mp3`](audio/tasbih/13-subhanallah-wa-bihamdihi-subhanallahil-adheem.mp3) | Glory and praise be to Allah, glory be to Allah the Supreme | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ ال… | Sahih Bukhari 6406 · Sahih Muslim 2694 |
| 14 | [`audio/tasbih/14-subhanallah-adada-khalqihi.mp3`](audio/tasbih/14-subhanallah-adada-khalqihi.mp3) | Glory be to Allah by the number of His creation | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، عَدَدَ خَلْقِهِ، وَر… | Sahih Muslim 2726 |
| 15 | [`audio/tasbih/15-subhanallah-walhamdulillah-wa-la-ilaha-illallah-wallahu-akbar.mp3`](audio/tasbih/15-subhanallah-walhamdulillah-wa-la-ilaha-illallah-wallahu-akbar.mp3) | Glory, praise, oneness and greatness of Allah | سُبْحَانَ اللَّهِ، وَالْحَمْدُ لِلَّهِ، وَلَا إِلَهَ… | Sahih Muslim 2137 |
| 16 | [`audio/tasbih/16-astaghfirullaha-wa-atubu-ilayh.mp3`](audio/tasbih/16-astaghfirullaha-wa-atubu-ilayh.mp3) | I seek Allah's forgiveness and turn to Him in repentance | أَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِلَيْهِ | Sahih Bukhari 6307 |
| 17 | [`audio/tasbih/17-allahumma-salli-wa-sallim-ala-nabiyyina.mp3`](audio/tasbih/17-allahumma-salli-wa-sallim-ala-nabiyyina.mp3) | O Allah, send prayers and peace upon our Prophet | اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبِيِّنَا مُحَمَّد… | Sahih Muslim 408 (meaning) |
| 18 | [`audio/tasbih/18-bismillahir-rahmanir-rahim.mp3`](audio/tasbih/18-bismillahir-rahmanir-rahim.mp3) | In the name of Allah, the Most Merciful, the Most Compassionate | بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ | Quran 1:1 |
| 19 | [`audio/tasbih/19-la-ilaha-illallah.mp3`](audio/tasbih/19-la-ilaha-illallah.mp3) | There is no god but Allah | لَا إِلَهَ إِلَّا اللَّهُ | Sahih Bukhari 6403 |
| 20 | [`audio/tasbih/20-allahumma-inni-asalukal-huda-wat-tuqa.mp3`](audio/tasbih/20-allahumma-inni-asalukal-huda-wat-tuqa.mp3) | O Allah, I ask You for guidance, piety, chastity and contentment | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَى وَالتُّقَى وَا… | Sahih Muslim 2721 |
| 21 | [`audio/tasbih/21-alhamdulillahi-rabbil-alamin.mp3`](audio/tasbih/21-alhamdulillahi-rabbil-alamin.mp3) | All praise is due to Allah, Lord of the worlds | الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ | Quran 1:2 |
| 22 | [`audio/tasbih/22-allahu-akbaru-kabiran.mp3`](audio/tasbih/22-allahu-akbaru-kabiran.mp3) | Allah is the Greatest, much praise and glory to Him | اللَّهُ أَكْبَرُ كَبِيرًا، وَالْحَمْدُ لِلَّهِ كَثِي… | Sahih Muslim 601 |
| 23 | [`audio/tasbih/23-subhanallahil-adheem.mp3`](audio/tasbih/23-subhanallahil-adheem.mp3) | Glory be to Allah the Supreme | سُبْحَانَ اللَّهِ الْعَظِيمِ | Sahih Muslim 2694 |
| 24 | [`audio/tasbih/24-alhamdulillahi-ala-kulli-hal.mp3`](audio/tasbih/24-alhamdulillahi-ala-kulli-hal.mp3) | All praise is due to Allah in every circumstance | الْحَمْدُ لِلَّهِ عَلَى كُلِّ حَالٍ | Sunan Ibn Majah 3803 (Hasan) |
| 25 | [`audio/tasbih/25-la-ilaha-illallahu-wallahu-akbar.mp3`](audio/tasbih/25-la-ilaha-illallahu-wallahu-akbar.mp3) | There is no god but Allah and Allah is the Greatest | لَا إِلَهَ إِلَّا اللَّهُ وَاللَّهُ أَكْبَرُ | Sahih Muslim 2137 |
| 26 | [`audio/tasbih/26-subhanallah-100-times.mp3`](audio/tasbih/26-subhanallah-100-times.mp3) | Glory be to Allah (100 times) | سُبْحَانَ اللَّهِ | Sahih Muslim 2691 |
| 27 | [`audio/tasbih/27-salawat-with-barakah.mp3`](audio/tasbih/27-salawat-with-barakah.mp3) | Salawat with blessing and peace | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 (meaning) |
| 28 | [`audio/tasbih/28-subhanallah-adada-khalqihi-short.mp3`](audio/tasbih/28-subhanallah-adada-khalqihi-short.mp3) | Glory be to Allah by the number of His creation | سُبْحَانَ اللَّهِ عَدَدَ خَلْقِهِ | Sahih Muslim 2726 |
| 29 | [`audio/tasbih/29-rabbana-lakal-hamd.mp3`](audio/tasbih/29-rabbana-lakal-hamd.mp3) | Our Lord, all praise is Yours | رَبَّنَا لَكَ الْحَمْدُ | Sahih Bukhari 796 |
| 30 | [`audio/tasbih/30-tasbih-combination.mp3`](audio/tasbih/30-tasbih-combination.mp3) | Combined tasbih, praise and might | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ ال… | Sahih Bukhari 6406 · Sahih Muslim 2694 |

</details>

### [Hisn al-Muslim Adhkar](audio/adhkar/) ([`audio/adhkar/`](audio/adhkar/) — 283 Tracks)

<details>
<summary>Adhan &amp; Iqamah — 5 tracks</summary>

Folder: [`audio/adhkar/adhan/`](audio/adhkar/adhan/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/adhan/013-01-adhan-iqamah.mp3`](audio/adhkar/adhan/013-01-adhan-iqamah.mp3) | Adhan &amp; Iqamah (1) | يَقُولُ مِثْلَ مَا يَقُولُ المُؤَذِّنُ إِلاَّ فِي حَ… | Hisn al-Muslim — أذكار الآذان |
| 2 | [`audio/adhkar/adhan/013-02-adhan-iqamah.mp3`](audio/adhkar/adhan/013-02-adhan-iqamah.mp3) | Adhan &amp; Iqamah (2) | يَقُولُ: وَأَنَا أَشْهَدُ أَنْ لاَ إِلَهَ إِلاَّ الل… | Hisn al-Muslim — أذكار الآذان |
| 3 | [`audio/adhkar/adhan/013-03-adhan-iqamah.mp3`](audio/adhkar/adhan/013-03-adhan-iqamah.mp3) | Adhan &amp; Iqamah (3) | يُصَلِّي عَلَى النَّبِيِّ صلى الله عليه وسلم بَعْدَ… | Hisn al-Muslim — أذكار الآذان |
| 4 | [`audio/adhkar/adhan/013-04-adhan-iqamah.mp3`](audio/adhkar/adhan/013-04-adhan-iqamah.mp3) | Adhan &amp; Iqamah (4) | يَقُولُ: اللَّهُمَّ رَبَّ هَذِهِ الدَّعْوَةِ التَّام… | Hisn al-Muslim — أذكار الآذان |
| 5 | [`audio/adhkar/adhan/013-05-adhan-iqamah.mp3`](audio/adhkar/adhan/013-05-adhan-iqamah.mp3) | Adhan &amp; Iqamah (5) | يَدْعُو لِنَفسِهِ بَيْنَ الْأَذَانِ وَالْإِقَامَةِ ف… | Hisn al-Muslim — أذكار الآذان |

</details>

<details>
<summary>After Salah — 10 tracks</summary>

Folder: [`audio/adhkar/after-salah/`](audio/adhkar/after-salah/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/after-salah/01-o-allah-you-are-peace-antas-salam.mp3`](audio/adhkar/after-salah/01-o-allah-you-are-peace-antas-salam.mp3) | O Allah, You Are Peace (Antas-Salam) | اللَّهُمَّ أَنْتَ السَّلَامُ وَمِنْكَ السَّلَامُ، تَ… | Sahih Muslim 591 |
| 2 | [`audio/adhkar/after-salah/02-none-can-withhold-what-you-give.mp3`](audio/adhkar/after-salah/02-none-can-withhold-what-you-give.mp3) | None Can Withhold What You Give | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ،… | Sahih Bukhari 844 · Muslim 593 |
| 3 | [`audio/adhkar/after-salah/03-help-me-remember-thank-worship-you-well.mp3`](audio/adhkar/after-salah/03-help-me-remember-thank-worship-you-well.mp3) | Help Me Remember, Thank &amp; Worship You Well | اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ، وَشُكْرِكَ، وَحُ… | Sunan Abi Dawud 1522 · Nasa'i 1303 |
| 4 | [`audio/adhkar/after-salah/027-01-after-salah-adhkar.mp3`](audio/adhkar/after-salah/027-01-after-salah-adhkar.mp3) | After Salah Adhkar (1) | أَسْتَغْفِرُ اللَّهَ ثَلاَثَاً اللَّهُمَّ أَنْتَ الس… | Hisn al-Muslim — الأذكار بعد السلام من الصلاة |
| 5 | [`audio/adhkar/after-salah/027-02-after-salah-adhkar.mp3`](audio/adhkar/after-salah/027-02-after-salah-adhkar.mp3) | After Salah Adhkar (2) | لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ،… | Hisn al-Muslim — الأذكار بعد السلام من الصلاة |
| 6 | [`audio/adhkar/after-salah/027-03-after-salah-adhkar.mp3`](audio/adhkar/after-salah/027-03-after-salah-adhkar.mp3) | After Salah Adhkar (3) | لَا إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ،… | Hisn al-Muslim — الأذكار بعد السلام من الصلاة |
| 7 | [`audio/adhkar/after-salah/027-04-after-salah-adhkar.mp3`](audio/adhkar/after-salah/027-04-after-salah-adhkar.mp3) | After Salah Adhkar (4) | سُبْحَانَ اللَّهِ، وَالْحَمْدُ لِلَّهِ، وَاللَّهُ أَ… | Hisn al-Muslim — الأذكار بعد السلام من الصلاة |
| 8 | [`audio/adhkar/after-salah/027-07-after-salah-adhkar.mp3`](audio/adhkar/after-salah/027-07-after-salah-adhkar.mp3) | After Salah Adhkar (7) | لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ،… | Hisn al-Muslim — الأذكار بعد السلام من الصلاة |
| 9 | [`audio/adhkar/after-salah/027-08-after-salah-adhkar.mp3`](audio/adhkar/after-salah/027-08-after-salah-adhkar.mp3) | After Salah Adhkar (8) | اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْماً نافِعاً، وَرِزْ… | Hisn al-Muslim — الأذكار بعد السلام من الصلاة |
| 10 | [`audio/adhkar/after-salah/033-01-after-witr.mp3`](audio/adhkar/after-salah/033-01-after-witr.mp3) | After Witr | سُبْحَانَ المَلِكِ القُدُّوسِ ثلاثَ مرَّاتٍ والثَّال… | Hisn al-Muslim — الذكر عقب السلام من الوتر |

</details>

<details>
<summary>Anger — 1 tracks</summary>

Folder: [`audio/adhkar/anger/`](audio/adhkar/anger/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/anger/082-01-anger.mp3`](audio/adhkar/anger/082-01-anger.mp3) | Anger | أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ | Hisn al-Muslim — دعاء الغضب |

</details>

<details>
<summary>Animals — 3 tracks</summary>

Folder: [`audio/adhkar/animals/`](audio/adhkar/animals/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/animals/110-01-hearing-a-rooster.mp3`](audio/adhkar/animals/110-01-hearing-a-rooster.mp3) | Hearing a Rooster | إِذَا سَمِعْتُمْ صِيَاحَ الدِّيَكَةِ فَاسْأَلُوا الل… | Hisn al-Muslim — الدُّعاءُ عِنْدَ سَمَاعِ صِياحِ الدِّيكِ ونَهِيقِ الْحِمَارِ |
| 2 | [`audio/adhkar/animals/111-01-dogs-barking-at-night.mp3`](audio/adhkar/animals/111-01-dogs-barking-at-night.mp3) | Dogs Barking at Night | إِذَا سَمِعْتُمْ نُبَاحَ الْكِلاَبِ وَنَهِيقَ الْحَم… | Hisn al-Muslim — دعاء نباح الكلاب بالليل |
| 3 | [`audio/adhkar/animals/127-01-slaughtering.mp3`](audio/adhkar/animals/127-01-slaughtering.mp3) | Slaughtering | بِسْمِ اللَّهِ وَاللَّهُ أَكْبَرُ اللَّهُمَّ تَقَبَّ… | Hisn al-Muslim — ما يقول عند الذبح أو النحر |

</details>

<details>
<summary>Clothing — 4 tracks</summary>

Folder: [`audio/adhkar/clothing/`](audio/adhkar/clothing/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/clothing/014-01-wearing-a-garment.mp3`](audio/adhkar/clothing/014-01-wearing-a-garment.mp3) | Wearing a Garment | الْحَمْدُ للَّهِ الَّذِي كَسَانِي هَذَا الثَّوْبَ وَ… | Hisn al-Muslim — دعاء ُلبْس الثوب |
| 2 | [`audio/adhkar/clothing/015-01-wearing-a-new-garment.mp3`](audio/adhkar/clothing/015-01-wearing-a-new-garment.mp3) | Wearing a New Garment | اللَّهُمَّ لَكَ الْحَمْدُ أَنْتَ كَسَوْتَنِيهِ، أَسْ… | Hisn al-Muslim — دعاء ُلبْس الثوب الجديد |
| 3 | [`audio/adhkar/clothing/016-01-dua-for-one-wearing-new-clothes.mp3`](audio/adhkar/clothing/016-01-dua-for-one-wearing-new-clothes.mp3) | Dua for One Wearing New Clothes (1) | تُبْلِي وَيُخْلِفُ اللَّهُ تَعَالَى | Hisn al-Muslim — الدعاء لمن لبس ثوبا جديدا |
| 4 | [`audio/adhkar/clothing/016-02-dua-for-one-wearing-new-clothes.mp3`](audio/adhkar/clothing/016-02-dua-for-one-wearing-new-clothes.mp3) | Dua for One Wearing New Clothes (2) | اِلْبَسْ جَدِيداً وَعِشْ حَمِيداً وَمُتْ شَهِيداً | Hisn al-Muslim — الدعاء لمن لبس ثوبا جديدا |

</details>

<details>
<summary>Death — 3 tracks</summary>

Folder: [`audio/adhkar/death/`](audio/adhkar/death/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/death/052-01-prompting-the-dying.mp3`](audio/adhkar/death/052-01-prompting-the-dying.mp3) | Prompting the Dying | مَنْ كَانَ آخِرُ كَلاَمِهِ لاَ إِلَهَ إِلاَّ اللَّهُ… | Hisn al-Muslim — تلقين المحتضر |
| 2 | [`audio/adhkar/death/053-01-affliction.mp3`](audio/adhkar/death/053-01-affliction.mp3) | Affliction | إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ، اللَّهُ… | Hisn al-Muslim — دعاء من أصيب بمصيبة |
| 3 | [`audio/adhkar/death/054-01-closing-the-eyes-of-the-deceased.mp3`](audio/adhkar/death/054-01-closing-the-eyes-of-the-deceased.mp3) | Closing the Eyes of the Deceased | اللَّهُمَّ اغْفِرْ لِفُلاَنٍ بِاسْمِهِ وَارْفَعْ دَر… | Hisn al-Muslim — الدعاء عند إغماض الميت |

</details>

<details>
<summary>Debt — 2 tracks</summary>

Folder: [`audio/adhkar/debt/`](audio/adhkar/debt/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/debt/041-01-paying-debt.mp3`](audio/adhkar/debt/041-01-paying-debt.mp3) | Paying Debt (1) | اللَّهُمَّ اكْفِنِي بِحَلاَلِكَ عَنْ حَرَامِكَ، وَأَ… | Hisn al-Muslim — دعاء قضاء الدين |
| 2 | [`audio/adhkar/debt/091-01-repaying-a-loan.mp3`](audio/adhkar/debt/091-01-repaying-a-loan.mp3) | Repaying a Loan | بارَكَ اللَّهُ لَكَ فِي أَهْلِكَ وَمَالِكَ، إِنَّمَا… | Hisn al-Muslim — الدعاء لمن أقرض عند القضاء |

</details>

<details>
<summary>Distress &amp; Anxiety — 10 tracks</summary>

Folder: [`audio/adhkar/distress/`](audio/adhkar/distress/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/distress/034-01-anxiety-grief.mp3`](audio/adhkar/distress/034-01-anxiety-grief.mp3) | Anxiety &amp; Grief (1) | اللَّهُمَّ إِنِّي عَبْدُكَ، ابْنُ عَبْدِكَ، ابْنُ أَ… | Hisn al-Muslim — دعاء الهم والحزن |
| 2 | [`audio/adhkar/distress/034-02-anxiety-grief.mp3`](audio/adhkar/distress/034-02-anxiety-grief.mp3) | Anxiety &amp; Grief (2) | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَ… | Hisn al-Muslim — دعاء الهم والحزن |
| 3 | [`audio/adhkar/distress/035-01-distress.mp3`](audio/adhkar/distress/035-01-distress.mp3) | Distress (1) | لاَ إِلَهَ إِلاَّ اللَّهُ الْعَظِيمُ الْحَلِيمُ، لاَ… | Hisn al-Muslim — دعاء الكرب |
| 4 | [`audio/adhkar/distress/035-02-distress.mp3`](audio/adhkar/distress/035-02-distress.mp3) | Distress (2) | اللَّهُمَّ رَحْمَتَكَ أَرْجُو، فَلاَ تَكِلْنِي إِلَى… | Hisn al-Muslim — دعاء الكرب |
| 5 | [`audio/adhkar/distress/035-03-distress.mp3`](audio/adhkar/distress/035-03-distress.mp3) | Distress (3) | لاَ إِلَهَ إِلاَّ أَنْتَ سُبْحَانَكَ إِنِّي كُنْتُ م… | Hisn al-Muslim — دعاء الكرب |
| 6 | [`audio/adhkar/distress/035-04-distress.mp3`](audio/adhkar/distress/035-04-distress.mp3) | Distress (4) | اللَّهُ اللَّهُ رَبِّي لاَ أُشْرِكُ بِهِ شَيْئاً | Hisn al-Muslim — دعاء الكرب |
| 7 | [`audio/adhkar/distress/043-01-when-an-affair-becomes-difficult.mp3`](audio/adhkar/distress/043-01-when-an-affair-becomes-difficult.mp3) | When an Affair Becomes Difficult | اللَّهُمَّ لاَ سَهْلَ إِلاَّ مَا جَعَلْتَهُ سَهْلاً،… | Hisn al-Muslim — دعاء من استصعب عليه أمر |
| 8 | [`audio/adhkar/distress/046-01-when-something-displeasing-happens.mp3`](audio/adhkar/distress/046-01-when-something-displeasing-happens.mp3) | When Something Displeasing Happens | قَدَرُ اللَّهُ وَمَا شَاءَ فَعَلَ | Hisn al-Muslim — الدعاء حينما يقع ما لا يرضاه أو ُ غلب على أمره |
| 9 | [`audio/adhkar/distress/083-01-seeing-one-afflicted.mp3`](audio/adhkar/distress/083-01-seeing-one-afflicted.mp3) | Seeing One Afflicted | الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي مِمَّا ابْتَلاَك… | Hisn al-Muslim — دعاء من رأى مبتلى |
| 10 | [`audio/adhkar/distress/106-01-when-pleased-or-displeased.mp3`](audio/adhkar/distress/106-01-when-pleased-or-displeased.mp3) | When Pleased or Displeased | كَانَ النَّبِيُّ صلى الله عليه وسلم إِذَا أَتَاهُ ال… | Hisn al-Muslim — ما يقول من أتاه أمر يسره أو يكرهه |

</details>

<details>
<summary>Salawat — 5 tracks</summary>

Folder: [`audio/adhkar/durood/`](audio/adhkar/durood/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/durood/107-01-virtue-of-salawat.mp3`](audio/adhkar/durood/107-01-virtue-of-salawat.mp3) | Virtue of Salawat (1) | قَالَ النَّبِيُّ صلى الله عليه وسلم: مَنْ صَلَّى عَل… | Hisn al-Muslim — فضل الصلاة على النبي صلى الله عليه و سلم |
| 2 | [`audio/adhkar/durood/107-02-virtue-of-salawat.mp3`](audio/adhkar/durood/107-02-virtue-of-salawat.mp3) | Virtue of Salawat (2) | وَقَالَ صلى الله عليه وسلم: لاَ تَجْعَلُوا قَبْرِي ع… | Hisn al-Muslim — فضل الصلاة على النبي صلى الله عليه و سلم |
| 3 | [`audio/adhkar/durood/107-03-virtue-of-salawat.mp3`](audio/adhkar/durood/107-03-virtue-of-salawat.mp3) | Virtue of Salawat (3) | وَقَالَ صلى الله عليه وسلم: الْبَخِيلُ مَنْ ذُكِرْتُ… | Hisn al-Muslim — فضل الصلاة على النبي صلى الله عليه و سلم |
| 4 | [`audio/adhkar/durood/107-04-virtue-of-salawat.mp3`](audio/adhkar/durood/107-04-virtue-of-salawat.mp3) | Virtue of Salawat (4) | وَقَالَ صلى الله عليه وسلم: إِنَّ لِلَّهِ مَلاَئِكَة… | Hisn al-Muslim — فضل الصلاة على النبي صلى الله عليه و سلم |
| 5 | [`audio/adhkar/durood/107-05-virtue-of-salawat.mp3`](audio/adhkar/durood/107-05-virtue-of-salawat.mp3) | Virtue of Salawat (5) | وَقَالَ صلى الله عليه وسلم: مَا مِنْ أَحَدٍ يُسَلِّم… | Hisn al-Muslim — فضل الصلاة على النبي صلى الله عليه و سلم |

</details>

<details>
<summary>Etiquette — 1 tracks</summary>

Folder: [`audio/adhkar/etiquette/`](audio/adhkar/etiquette/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/etiquette/132-01-comprehensive-good-etiquette.mp3`](audio/adhkar/etiquette/132-01-comprehensive-good-etiquette.mp3) | Comprehensive Good &amp; Etiquette | قَالَ النَّبِيُّ صلى الله عليه وسلم إِذَا كَانَ جُنْ… | Hisn al-Muslim — من أنواع الخير والآداب الجامعة |

</details>

<details>
<summary>Evening — 7 tracks</summary>

Folder: [`audio/adhkar/evening/`](audio/adhkar/evening/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/evening/07-refuge-from-kufr-poverty-and-grave.mp3`](audio/adhkar/evening/07-refuge-from-kufr-poverty-and-grave.mp3) | Refuge from Disbelief, Poverty &amp; Punishment of the Grave | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْكُفْرِ، وَالْ… | Sunan Abi Dawud 5090 |
| 2 | [`audio/adhkar/evening/08-evening-witnessing-oneness-of-allah.mp3`](audio/adhkar/evening/08-evening-witnessing-oneness-of-allah.mp3) | Evening Witnessing of Allahs Oneness (4x) | اللَّهُمَّ إِنِّي أَمْسَيْتُ أُشْهِدُكَ، وَأُشْهِدُ… | Sunan Abi Dawud 5069 |
| 3 | [`audio/adhkar/evening/01-comprehensive-evening-supplication-amsayna.mp3`](audio/adhkar/evening/01-comprehensive-evening-supplication-amsayna.mp3) | Comprehensive Evening Supplication (Amsayna) | أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ، وَالْحَمْدُ… | Sahih Muslim 2723 |
| 4 | [`audio/adhkar/evening/02-by-you-we-enter-the-evening.mp3`](audio/adhkar/evening/02-by-you-we-enter-the-evening.mp3) | By You We Enter the Evening | اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا، وَب… | Jami' at-Tirmidhi 3391 |
| 5 | [`audio/adhkar/evening/03-refuge-from-all-evil-of-creation-3x.mp3`](audio/adhkar/evening/03-refuge-from-all-evil-of-creation-3x.mp3) | Refuge from All Evil of Creation (3x) | أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ… | Sahih Muslim 2709 |
| 6 | [`audio/adhkar/evening/04-evening-dua-for-well-being-protection.mp3`](audio/adhkar/evening/04-evening-dua-for-well-being-protection.mp3) | Evening Dua for Well-being &amp; Protection | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَافِيَة… | Sunan Abi Dawud 5074 |
| 7 | [`audio/adhkar/evening/05-evening-gratitude-for-every-blessing.mp3`](audio/adhkar/evening/05-evening-gratitude-for-every-blessing.mp3) | Evening Gratitude for Every Blessing | اللَّهُمَّ مَا أَمْسَى بِي مِنْ نِعْمَةٍ أَوْ بِأَحَ… | Sunan Abi Dawud 5073 |

</details>

<details>
<summary>Fasting &amp; Ramadan — 5 tracks</summary>

Folder: [`audio/adhkar/fasting/`](audio/adhkar/fasting/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/fasting/068-01-iftar.mp3`](audio/adhkar/fasting/068-01-iftar.mp3) | Iftar (1) | ذَهَبَ الظَّمَأُ وَابْتَلَّتِ العُرُوقُ، وَثَبَتَ ال… | Hisn al-Muslim — الدعاء عند إفطار الصائم |
| 2 | [`audio/adhkar/fasting/068-02-iftar.mp3`](audio/adhkar/fasting/068-02-iftar.mp3) | Iftar (2) | اللَّهُمَّ إِنِّي أَسْأَلُكَ بِرَحْمَتِكَ الَّتِي وَ… | Hisn al-Muslim — الدعاء عند إفطار الصائم |
| 3 | [`audio/adhkar/fasting/073-01-iftar-at-a-hosts-home.mp3`](audio/adhkar/fasting/073-01-iftar-at-a-hosts-home.mp3) | Iftar at a Host's Home | أَفْطَرَ عِنْدَكُمُ الصَّائِمُونَ، وَأَكَلَ طَعَامَك… | Hisn al-Muslim — الدعاء إذا أفطر عند أهل بيت |
| 4 | [`audio/adhkar/fasting/074-01-food-present-but-not-fasting.mp3`](audio/adhkar/fasting/074-01-food-present-but-not-fasting.mp3) | Food Present but Not Fasting | إِذَا دُعِيَ أَحَدُكُمْ فَلْيُجِبْ، فَإِنْ كَانَ صَا… | Hisn al-Muslim — دعاء الصائم إذا حضر الطعام ولم يفطر |
| 5 | [`audio/adhkar/fasting/075-01-when-insulted-while-fasting.mp3`](audio/adhkar/fasting/075-01-when-insulted-while-fasting.mp3) | When Insulted While Fasting | إِنِّي صَائِمٌ، إِنِّي صَائِمٌ | Hisn al-Muslim — ما يقول الصائم إذا سابه أحد |

</details>

<details>
<summary>Fear &amp; Protection — 8 tracks</summary>

Folder: [`audio/adhkar/fear/`](audio/adhkar/fear/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/fear/036-01-facing-an-enemy-or-ruler.mp3`](audio/adhkar/fear/036-01-facing-an-enemy-or-ruler.mp3) | Facing an Enemy or Ruler (1) | اللَّهُمَّ إِنَّا نَجْعَلُكَ فِي نُحُورِهِم، وَنَعُو… | Hisn al-Muslim — دعاء لقاء العدو و ذي السلطان |
| 2 | [`audio/adhkar/fear/036-02-facing-an-enemy-or-ruler.mp3`](audio/adhkar/fear/036-02-facing-an-enemy-or-ruler.mp3) | Facing an Enemy or Ruler (2) | اللَّهُمَّ أَنْتَ عَضُدِي، وَأَنْتَ نَصِيرِي، بِكَ أ… | Hisn al-Muslim — دعاء لقاء العدو و ذي السلطان |
| 3 | [`audio/adhkar/fear/036-03-facing-an-enemy-or-ruler.mp3`](audio/adhkar/fear/036-03-facing-an-enemy-or-ruler.mp3) | Facing an Enemy or Ruler (3) | حَسْبُنا اللَّهُ وَنِعْمَ الْوَكِيلُ | Hisn al-Muslim — دعاء لقاء العدو و ذي السلطان |
| 4 | [`audio/adhkar/fear/037-01-fear-of-a-rulers-oppression.mp3`](audio/adhkar/fear/037-01-fear-of-a-rulers-oppression.mp3) | Fear of a Ruler's Oppression (1) | اللَّهُمَّ ربَّ السَّمَوَاتِ السَّبْعِ، وَرَبَّ الْع… | Hisn al-Muslim — دعاء من خاف ظلم السلطان |
| 5 | [`audio/adhkar/fear/037-02-fear-of-a-rulers-oppression.mp3`](audio/adhkar/fear/037-02-fear-of-a-rulers-oppression.mp3) | Fear of a Ruler's Oppression (2) | اللَّهُ أَكْبَرُ، اللَّهُ أَعَزُّ مِنْ خَلْقِهِ جَمِ… | Hisn al-Muslim — دعاء من خاف ظلم السلطان |
| 6 | [`audio/adhkar/fear/038-01-against-an-enemy.mp3`](audio/adhkar/fear/038-01-against-an-enemy.mp3) | Against an Enemy | اللَّهُمَّ مُنْزِلَ الْكِتَابِ، سَرِيعَ الْحِسَابِ،… | Hisn al-Muslim — الدعاء على العدو |
| 7 | [`audio/adhkar/fear/039-01-fear-of-a-people.mp3`](audio/adhkar/fear/039-01-fear-of-a-people.mp3) | Fear of a People | اللَّهُمَّ اكْفِنِيهِمْ بِمَا شِئْتَ | Hisn al-Muslim — ما يقول من خاف قوما |
| 8 | [`audio/adhkar/fear/126-01-panic.mp3`](audio/adhkar/fear/126-01-panic.mp3) | Panic | لاَ إِلَهَ إِلاَّ اللَّهُ! | Hisn al-Muslim — ما يقال عند الفزع |

</details>

<details>
<summary>Food &amp; Drink — 7 tracks</summary>

Folder: [`audio/adhkar/food/`](audio/adhkar/food/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/food/069-01-before-eating.mp3`](audio/adhkar/food/069-01-before-eating.mp3) | Before Eating (1) | إِذَا أَكَلَ أَحَدُكُمْ طَعَاماً فَلْيَقُلْ بِسْمِ ا… | Hisn al-Muslim — الدعاء قبل الطعام |
| 2 | [`audio/adhkar/food/069-02-before-eating.mp3`](audio/adhkar/food/069-02-before-eating.mp3) | Before Eating (2) | مَنْ أَطْعَمَهُ اللَّهُ الطَّعَامَ فَلْيَقُلْ: اللَّ… | Hisn al-Muslim — الدعاء قبل الطعام |
| 3 | [`audio/adhkar/food/070-01-after-eating.mp3`](audio/adhkar/food/070-01-after-eating.mp3) | After Eating (1) | الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنِي هَذَا، وَرَزَق… | Hisn al-Muslim — الدعاء عند الفراغ من الطعام |
| 4 | [`audio/adhkar/food/070-02-after-eating.mp3`](audio/adhkar/food/070-02-after-eating.mp3) | After Eating (2) | الْحَمْدُ لِلَّهِ حَمْداً كَثِيراً طَيِّباً مُبَارَك… | Hisn al-Muslim — الدعاء عند الفراغ من الطعام |
| 5 | [`audio/adhkar/food/071-01-guest-for-the-host.mp3`](audio/adhkar/food/071-01-guest-for-the-host.mp3) | Guest for the Host | اللَّهُمَّ بَارِكْ لَهُمْ فِيمَا رَزَقْتَهُم، وَاغْف… | Hisn al-Muslim — دعاء الضيف لصاحب الطعام |
| 6 | [`audio/adhkar/food/072-01-asking-for-food.mp3`](audio/adhkar/food/072-01-asking-for-food.mp3) | Asking for Food | اللَّهُمَّ أَطْعِمْ مَنْ أَطْعَمَنِي، وَاسْقِ مَنْ س… | Hisn al-Muslim — التعريض بالدعاء لطلب الطعام أو الشراب |
| 7 | [`audio/adhkar/food/076-01-first-fruits.mp3`](audio/adhkar/food/076-01-first-fruits.mp3) | First Fruits | اللَّهُمَّ بَارِكْ لَنَا فِي ثَمَرِنَا، وَبَارِكْ لَ… | Hisn al-Muslim — الدعاء عند رؤية باكورة الثمر |

</details>

<details>
<summary>Funeral &amp; Graves — 10 tracks</summary>

Folder: [`audio/adhkar/funeral/`](audio/adhkar/funeral/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/funeral/055-01-janazah-prayer.mp3`](audio/adhkar/funeral/055-01-janazah-prayer.mp3) | Janazah Prayer (1) | اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ، وَعَافِهِ، وَاع… | Hisn al-Muslim — الدعاء للميت في الصلاة عليه |
| 2 | [`audio/adhkar/funeral/055-02-janazah-prayer.mp3`](audio/adhkar/funeral/055-02-janazah-prayer.mp3) | Janazah Prayer (2) | اللَّهُمَّ اغْفِرْ لِحَيِّنَا وَمَيِّتِنَا، وَشَاهِد… | Hisn al-Muslim — الدعاء للميت في الصلاة عليه |
| 3 | [`audio/adhkar/funeral/055-03-janazah-prayer.mp3`](audio/adhkar/funeral/055-03-janazah-prayer.mp3) | Janazah Prayer (3) | اللَّهُمَّ إِنَّ فُلاَنَ بْنَ فُلاَنٍ فِي ذِمَّتِكَ،… | Hisn al-Muslim — الدعاء للميت في الصلاة عليه |
| 4 | [`audio/adhkar/funeral/055-04-janazah-prayer.mp3`](audio/adhkar/funeral/055-04-janazah-prayer.mp3) | Janazah Prayer (4) | اللَّهُمَّ عَبْدُكَ وَابْنُ أَمَتِكَ احْتَاجَ إِلَى… | Hisn al-Muslim — الدعاء للميت في الصلاة عليه |
| 5 | [`audio/adhkar/funeral/056-01-dua-for-a-child-who-died.mp3`](audio/adhkar/funeral/056-01-dua-for-a-child-who-died.mp3) | Dua for a Child Who Died (1) | اللَّهُمَّ أَعِذْهُ مِنْ عَذَابِ القَبْرِ وإن قال: ا… | Hisn al-Muslim — الدعاء للفرط في الصلاة عليه |
| 6 | [`audio/adhkar/funeral/056-02-dua-for-a-child-who-died.mp3`](audio/adhkar/funeral/056-02-dua-for-a-child-who-died.mp3) | Dua for a Child Who Died (2) | اللَّهُمَّ اجْعَلْهُ لَنَا فَرَطاً، وَسَلَفاً، وَأَج… | Hisn al-Muslim — الدعاء للفرط في الصلاة عليه |
| 7 | [`audio/adhkar/funeral/057-01-condolence.mp3`](audio/adhkar/funeral/057-01-condolence.mp3) | Condolence | إِنَّ للَّهِ مَا أَخَذَ، وَلَهُ مَا أَعْطَى، وَكُلُّ… | Hisn al-Muslim — دعاء التعزية |
| 8 | [`audio/adhkar/funeral/058-01-placing-the-deceased-in-the-grave.mp3`](audio/adhkar/funeral/058-01-placing-the-deceased-in-the-grave.mp3) | Placing the Deceased in the Grave | بِسْمِ اللَّهِ وَعَلَى سُنَّةِ رَسُولِ اللَّهِ | Hisn al-Muslim — الدعاء عند إدخال الميت القبر |
| 9 | [`audio/adhkar/funeral/059-01-after-burial.mp3`](audio/adhkar/funeral/059-01-after-burial.mp3) | After Burial | اللَّهُمَّ اغْفِرْ لَهُ، اللَّهُمَّ ثَبِّتْهُ | Hisn al-Muslim — الدعاء بعد دفن الميت |
| 10 | [`audio/adhkar/funeral/060-01-visiting-graves.mp3`](audio/adhkar/funeral/060-01-visiting-graves.mp3) | Visiting Graves | السَّلاَمُ عَلَيْكُمْ أَهْلَ الدِّيَارِ، مِنَ الْمُؤ… | Hisn al-Muslim — دعاء زيارة القبور |

</details>

<details>
<summary>Gatherings — 1 tracks</summary>

Folder: [`audio/adhkar/gatherings/`](audio/adhkar/gatherings/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/gatherings/084-01-in-a-gathering.mp3`](audio/adhkar/gatherings/084-01-in-a-gathering.mp3) | In a Gathering | عَنِ ابْنِ عُمَرَ رضي الله عنه قَاَلَ: كَانَ يُعَدُّ… | Hisn al-Muslim — ما يقال في اﻟﻤﺠلس |

</details>

<details>
<summary>Hajj &amp; Umrah — 7 tracks</summary>

Folder: [`audio/adhkar/hajj/`](audio/adhkar/hajj/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/hajj/115-01-talbiyah-for-hajj-umrah.mp3`](audio/adhkar/hajj/115-01-talbiyah-for-hajj-umrah.mp3) | Talbiyah for Hajj &amp; Umrah | لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ، لَبَّيْكَ لاَ شَرِيك… | Hisn al-Muslim — كيف يلبي المحرم في الحج أو العمرة ؟ |
| 2 | [`audio/adhkar/hajj/116-01-takbir-at-the-black-stone.mp3`](audio/adhkar/hajj/116-01-takbir-at-the-black-stone.mp3) | Takbir at the Black Stone | طَافَ النَّبيُّ صلى الله عليه وسلم بِالْبَيْتِ عَلَى… | Hisn al-Muslim — التكبير إذا أتى الركن الأسود |
| 3 | [`audio/adhkar/hajj/117-01-between-yemeni-corner-black-stone.mp3`](audio/adhkar/hajj/117-01-between-yemeni-corner-black-stone.mp3) | Between Yemeni Corner &amp; Black Stone | رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْآخِ… | Hisn al-Muslim — الدعاء بين الركن اليماني والحجر الأسود |
| 4 | [`audio/adhkar/hajj/118-01-safa-marwah.mp3`](audio/adhkar/hajj/118-01-safa-marwah.mp3) | Safa &amp; Marwah | لَمَّا دَنَا النَّبِيُّ صلى الله عليه وسلم مِنَ الصّ… | Hisn al-Muslim — دعاء الوقوف على الصفا والمروة |
| 5 | [`audio/adhkar/hajj/119-01-day-of-arafah.mp3`](audio/adhkar/hajj/119-01-day-of-arafah.mp3) | Day of Arafah | قَالَ النَّبِيُّ صلى الله عليه وسلم: خَيْرُ الدُّعَا… | Hisn al-Muslim — الدعاء يوم عرفة |
| 6 | [`audio/adhkar/hajj/120-01-muzdalifah.mp3`](audio/adhkar/hajj/120-01-muzdalifah.mp3) | Muzdalifah | رَكِبَ النَّبِيُّ صلى الله عليه وسلم الْقَصْوَاءَ حَ… | Hisn al-Muslim — الذكر عند المشعر الحرام |
| 7 | [`audio/adhkar/hajj/121-01-stoning-the-jamarat.mp3`](audio/adhkar/hajj/121-01-stoning-the-jamarat.mp3) | Stoning the Jamarat | يُكَبِّرُ كُلَّمَا رَمَى بِحَصَاةٍ عِنْدَ الْجِمَارِ… | Hisn al-Muslim — التكبير عند رمي الجمار مع كل حصاة |

</details>

<details>
<summary>Home — 3 tracks</summary>

Folder: [`audio/adhkar/home/`](audio/adhkar/home/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/home/008-01-leaving-the-home.mp3`](audio/adhkar/home/008-01-leaving-the-home.mp3) | Leaving the Home (1) | بِسْمِ اللَّهِ، تَوَكَّلْتُ عَلَى اللَّهِ، وَلَاَ حَ… | Hisn al-Muslim — الذكر عند الخروج من المنزل |
| 2 | [`audio/adhkar/home/008-02-leaving-the-home.mp3`](audio/adhkar/home/008-02-leaving-the-home.mp3) | Leaving the Home (2) | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أَضِلَّ، أَوْ أُ… | Hisn al-Muslim — الذكر عند الخروج من المنزل |
| 3 | [`audio/adhkar/home/009-01-entering-the-home.mp3`](audio/adhkar/home/009-01-entering-the-home.mp3) | Entering the Home | بِسْمِ اللَّهِ وَلَجْنَا، وَبِسْمِ اللَّهِ خَرَجْنَا… | Hisn al-Muslim — الذكر عند دخول المنزل |

</details>

<details>
<summary>Illness &amp; Healing — 7 tracks</summary>

Folder: [`audio/adhkar/illness/`](audio/adhkar/illness/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/illness/049-01-visiting-the-sick.mp3`](audio/adhkar/illness/049-01-visiting-the-sick.mp3) | Visiting the Sick (1) | لاَ بأْسَ طَهُورٌ إِنْ شَاءَ اللَّهُ | Hisn al-Muslim — الدعاء للمريض في عيادته |
| 2 | [`audio/adhkar/illness/049-02-visiting-the-sick.mp3`](audio/adhkar/illness/049-02-visiting-the-sick.mp3) | Visiting the Sick (2) | أَسْأَلُ اللَّهَ الْعَظيمَ رَبَّ الْعَرْشِ الْعَظِيم… | Hisn al-Muslim — الدعاء للمريض في عيادته |
| 3 | [`audio/adhkar/illness/050-01-virtue-of-visiting-the-sick.mp3`](audio/adhkar/illness/050-01-virtue-of-visiting-the-sick.mp3) | Virtue of Visiting the Sick | قَالَ النَّبِيُّ صلى الله عليه وسلم: إِذَا عَادَ الر… | Hisn al-Muslim — فضل عيادة المريض |
| 4 | [`audio/adhkar/illness/051-01-the-terminally-ill.mp3`](audio/adhkar/illness/051-01-the-terminally-ill.mp3) | The Terminally Ill (1) | اللَّهُمَّ اغْفِرْ لِي، وَارْحَمْنِي، وَأَلْحِقْنِي… | Hisn al-Muslim — دعاء المريض الذي يئس من حياته |
| 5 | [`audio/adhkar/illness/051-02-the-terminally-ill.mp3`](audio/adhkar/illness/051-02-the-terminally-ill.mp3) | The Terminally Ill (2) | جَعَلَ النَّبِيُّ صلى الله عليه وسلم عِنْدَ مَوْتِهِ… | Hisn al-Muslim — دعاء المريض الذي يئس من حياته |
| 6 | [`audio/adhkar/illness/051-03-the-terminally-ill.mp3`](audio/adhkar/illness/051-03-the-terminally-ill.mp3) | The Terminally Ill (3) | لاَ إِلَهَ إِلاَّ اللَّهُ وَاللَّهُ أَكْبَرُ، لاَ إِ… | Hisn al-Muslim — دعاء المريض الذي يئس من حياته |
| 7 | [`audio/adhkar/illness/124-01-pain-in-the-body.mp3`](audio/adhkar/illness/124-01-pain-in-the-body.mp3) | Pain in the Body | ضَعْ يَدَكَ عَلَى الَّذِي تَألَّمَ مِنْ جَسَدِكَ وَق… | Hisn al-Muslim — ما يقول من أحس وجعا في جسده |

</details>

<details>
<summary>Market — 1 tracks</summary>

Folder: [`audio/adhkar/market/`](audio/adhkar/market/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/market/098-01-entering-the-market.mp3`](audio/adhkar/market/098-01-entering-the-market.mp3) | Entering the Market | لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ،… | Hisn al-Muslim — دعاء دخول السوق |

</details>

<details>
<summary>Marriage &amp; Family — 3 tracks</summary>

Folder: [`audio/adhkar/marriage/`](audio/adhkar/marriage/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/marriage/079-01-for-the-newly-married.mp3`](audio/adhkar/marriage/079-01-for-the-newly-married.mp3) | For the Newly Married | بَارَكَ اللَّهُ لَكَ، وَبَارَكَ عَلَيْكَ، وَجَمَعَ ب… | Hisn al-Muslim — الدعاء للمتزوج |
| 2 | [`audio/adhkar/marriage/080-01-newly-married-buying-an-animal.mp3`](audio/adhkar/marriage/080-01-newly-married-buying-an-animal.mp3) | Newly Married &amp; Buying an Animal | إِذَا تَزَوَّجَ أَحَدُكُمُ امْرَأَةً، أَوْ إِذَا اشْ… | Hisn al-Muslim — دعاء المتزوج و شراء الدابة |
| 3 | [`audio/adhkar/marriage/081-01-before-intimacy.mp3`](audio/adhkar/marriage/081-01-before-intimacy.mp3) | Before Intimacy | بِسْمِ اللَّهِ، اللَّهُمَّ جَنِّبْنَا الشَّيْطَانَ،… | Hisn al-Muslim — الدعاء قبل إتيان الزوجة |

</details>

<details>
<summary>Moon — 1 tracks</summary>

Folder: [`audio/adhkar/moon/`](audio/adhkar/moon/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/moon/067-01-sighting-the-crescent.mp3`](audio/adhkar/moon/067-01-sighting-the-crescent.mp3) | Sighting the Crescent | اللَّهُ أَكْبَرُ، اللَّهُمَّ أَهِلَّهُ عَلَيْنَا بِا… | Hisn al-Muslim — دعاء رؤية الهلال |

</details>

<details>
<summary>Morning — 13 tracks</summary>

Folder: [`audio/adhkar/morning/`](audio/adhkar/morning/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/morning/13-alimal-ghaybi-wash-shahadah.mp3`](audio/adhkar/morning/13-alimal-ghaybi-wash-shahadah.mp3) | Dua 'Alimal-Ghaybi wash-Shahadah | اللَّهُمَّ عَالِمَ الْغَيْبِ وَالشَّهَادَةِ فَاطِرَ… | Jami at-Tirmidhi 3392 (Sahih) |
| 2 | [`audio/adhkar/morning/01-comprehensive-morning-supplication-asbahna.mp3`](audio/adhkar/morning/01-comprehensive-morning-supplication-asbahna.mp3) | Comprehensive Morning Supplication (Asbahna) | أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْحَمْد… | Sahih Muslim 2723 |
| 3 | [`audio/adhkar/morning/02-by-you-we-enter-the-morning.mp3`](audio/adhkar/morning/02-by-you-we-enter-the-morning.mp3) | By You We Enter the Morning | اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَب… | Jami' at-Tirmidhi 3391 |
| 4 | [`audio/adhkar/morning/03-sayyidul-istighfar-master-of-forgiveness.mp3`](audio/adhkar/morning/03-sayyidul-istighfar-master-of-forgiveness.mp3) | Sayyidul Istighfar (Master of Forgiveness) | اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَهَ إِلَّا أَنْتَ، خ… | Sahih Bukhari 6306 |
| 5 | [`audio/adhkar/morning/04-witnessing-allahs-oneness-prophethood-4x.mp3`](audio/adhkar/morning/04-witnessing-allahs-oneness-prophethood-4x.mp3) | Witnessing Allah's Oneness &amp; Prophethood (4x) | اللَّهُمَّ إِنِّي أَصْبَحْتُ أُشْهِدُكَ، وَأُشْهِدُ… | Sunan Abi Dawud 5069 |
| 6 | [`audio/adhkar/morning/05-morning-gratitude-for-every-blessing.mp3`](audio/adhkar/morning/05-morning-gratitude-for-every-blessing.mp3) | Morning Gratitude for Every Blessing | اللَّهُمَّ مَا أَصْبَحَ بِي مِنْ نِعْمَةٍ أَوْ بِأَح… | Sunan Abi Dawud 5073 |
| 7 | [`audio/adhkar/morning/06-health-of-body-hearing-sight-3x.mp3`](audio/adhkar/morning/06-health-of-body-hearing-sight-3x.mp3) | Health of Body, Hearing &amp; Sight (3x) | اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي… | Sunan Abi Dawud 5090 |
| 8 | [`audio/adhkar/morning/07-allah-is-sufficient-for-me-7x.mp3`](audio/adhkar/morning/07-allah-is-sufficient-for-me-7x.mp3) | Allah Is Sufficient for Me (7x) | حَسْبِيَ اللَّهُ لَا إِلَهَ إِلَّا هُوَ عَلَيْهِ تَو… | Sunan Abi Dawud 5081 |
| 9 | [`audio/adhkar/morning/08-protection-from-every-harm-3x.mp3`](audio/adhkar/morning/08-protection-from-every-harm-3x.mp3) | Protection From Every Harm (3x) | بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْ… | Sunan Abi Dawud 5088 · Tirmidhi 3388 |
| 10 | [`audio/adhkar/morning/09-contentment-with-allah-islam-muhammad-3x.mp3`](audio/adhkar/morning/09-contentment-with-allah-islam-muhammad-3x.mp3) | Contentment with Allah, Islam &amp; Muhammad ﷺ (3x) | رَضِيتُ بِاللَّهِ رَبًّا، وَبِالْإِسْلَامِ دِينًا، و… | Musnad Ahmad 18967 · Abu Dawud 5072 |
| 11 | [`audio/adhkar/morning/10-comprehensive-dua-for-well-being.mp3`](audio/adhkar/morning/10-comprehensive-dua-for-well-being.mp3) | Comprehensive Dua for Well-being &amp; Protection | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَافِيَة… | Sunan Ibn Majah 3871 · Abu Dawud 5074 |
| 12 | [`audio/adhkar/morning/11-o-ever-living-o-sustainer-ya-hayyu-ya.mp3`](audio/adhkar/morning/11-o-ever-living-o-sustainer-ya-hayyu-ya.mp3) | O Ever-Living, O Sustainer (Ya Hayyu Ya Qayyum) | يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ أَصْ… | Al-Hakim · Sahih al-Targhib 661 |
| 13 | [`audio/adhkar/morning/12-upon-the-fitrah-of-islam-beneficial.mp3`](audio/adhkar/morning/12-upon-the-fitrah-of-islam-beneficial.mp3) | Upon the Fitrah of Islam &amp; Beneficial Knowledge | أَصْبَحْنَا عَلَى فِطْرَةِ الْإِسْلَامِ، وَعَلَى كَل… | Sunan Ibn Majah 925 · Musnad Ahmad |

</details>

<details>
<summary>Morning &amp; Evening — 22 tracks</summary>

Folder: [`audio/adhkar/morning-evening/`](audio/adhkar/morning-evening/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/morning-evening/001-03-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-03-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (3) | أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ ، وَالْحَمْ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 2 | [`audio/adhkar/morning-evening/001-04-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-04-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (4) | اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا ، وَ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 3 | [`audio/adhkar/morning-evening/001-05-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-05-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (5) | اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَهَ إِلاَّ أَنْتَ، خ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 4 | [`audio/adhkar/morning-evening/001-06-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-06-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (6) | اللَّهُمَّ إِنِّي أَصْبَحْتُ أُشْهِدُكَ، وَأُشْهِدُ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 5 | [`audio/adhkar/morning-evening/001-07-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-07-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (7) | اللَّهُمَّ مَا أَصْبَحَ بِي مِنْ نِعْمَةٍ أَوْ بِأَح… | Hisn al-Muslim — أذكار الصباح والمساء |
| 6 | [`audio/adhkar/morning-evening/001-08-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-08-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (8) | اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي… | Hisn al-Muslim — أذكار الصباح والمساء |
| 7 | [`audio/adhkar/morning-evening/001-09-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-09-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (9) | حَسْبِيَ اللَّهُ لاَ إِلَهَ إِلاَّ هُوَ عَلَيهِ تَوَ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 8 | [`audio/adhkar/morning-evening/001-10-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-10-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (10) | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَافِيَة… | Hisn al-Muslim — أذكار الصباح والمساء |
| 9 | [`audio/adhkar/morning-evening/001-11-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-11-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (11) | اللَّهُمَّ عَالِمَ الغَيْبِ وَالشَّهَادَةِ فَاطِرَ ا… | Hisn al-Muslim — أذكار الصباح والمساء |
| 10 | [`audio/adhkar/morning-evening/001-12-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-12-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (12) | بِسْمِ اللَّهِ الَّذِي لاَ يَضُرُّ مَعَ اسْمِهِ شَيْ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 11 | [`audio/adhkar/morning-evening/001-13-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-13-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (13) | رَضِيتُ بِاللَّهِ رَبَّاً، وَبِالْإِسْلاَمِ دِيناً،… | Hisn al-Muslim — أذكار الصباح والمساء |
| 12 | [`audio/adhkar/morning-evening/001-14-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-14-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (14) | يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغيثُ أَصْل… | Hisn al-Muslim — أذكار الصباح والمساء |
| 13 | [`audio/adhkar/morning-evening/001-15-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-15-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (15) | أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ رَبِّ الْعَ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 14 | [`audio/adhkar/morning-evening/001-16-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-16-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (16) | أَصْبَحْنا عَلَى فِطْرَةِ الْإِسْلاَمِ، وَعَلَى كَلِ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 15 | [`audio/adhkar/morning-evening/001-17-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-17-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (17) | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ مائة مرَّةٍ | Hisn al-Muslim — أذكار الصباح والمساء |
| 16 | [`audio/adhkar/morning-evening/001-18-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-18-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (18) | لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَرِيكَ لَهُ،… | Hisn al-Muslim — أذكار الصباح والمساء |
| 17 | [`audio/adhkar/morning-evening/001-19-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-19-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (19) | لاَ إِلَهَ إِلاَّ اللَّهُ، وَحْدَهُ لاَ شَرِيكَ لَهُ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 18 | [`audio/adhkar/morning-evening/001-20-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-20-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (20) | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ: عَدَدَ خَلْقِهِ، وَر… | Hisn al-Muslim — أذكار الصباح والمساء |
| 19 | [`audio/adhkar/morning-evening/001-21-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-21-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (21) | اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْماً نَافِعاً، وَرِز… | Hisn al-Muslim — أذكار الصباح والمساء |
| 20 | [`audio/adhkar/morning-evening/001-22-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-22-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (22) | أَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِلَيْهِ مِائَةَ مَرّ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 21 | [`audio/adhkar/morning-evening/001-23-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-23-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (23) | أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ… | Hisn al-Muslim — أذكار الصباح والمساء |
| 22 | [`audio/adhkar/morning-evening/001-24-morning-evening-adhkar.mp3`](audio/adhkar/morning-evening/001-24-morning-evening-adhkar.mp3) | Morning &amp; Evening Adhkar (24) | اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبَيِّنَا مُحَمَّد… | Hisn al-Muslim — أذكار الصباح والمساء |

</details>

<details>
<summary>Mosque — 3 tracks</summary>

Folder: [`audio/adhkar/mosque/`](audio/adhkar/mosque/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/mosque/010-01-going-to-the-mosque.mp3`](audio/adhkar/mosque/010-01-going-to-the-mosque.mp3) | Going to the Mosque | اللَّهُمَّ اجْعَلْ فِي قَلْبِي نُوراً، وَفِي لِسَانِ… | Hisn al-Muslim — دعاء الذهاب إلى المسجد |
| 2 | [`audio/adhkar/mosque/011-01-entering-the-mosque.mp3`](audio/adhkar/mosque/011-01-entering-the-mosque.mp3) | Entering the Mosque | يَبْدَأُ بِرِجْلِهِ الْيُمْنَى ، وَيَقُولُ: أَعُوذُ… | Hisn al-Muslim — دعاء دخول المسجد |
| 3 | [`audio/adhkar/mosque/012-01-leaving-the-mosque.mp3`](audio/adhkar/mosque/012-01-leaving-the-mosque.mp3) | Leaving the Mosque | يَبْدَأُ بِرِجْلِهِ الْيُسْرَى وَيَقُولُ: بِسْمِ الل… | Hisn al-Muslim — دعاء الخروج من المسجد |

</details>

<details>
<summary>Newborn &amp; Children — 2 tracks</summary>

Folder: [`audio/adhkar/newborn/`](audio/adhkar/newborn/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/newborn/047-01-congratulating-a-newborn.mp3`](audio/adhkar/newborn/047-01-congratulating-a-newborn.mp3) | Congratulating a Newborn | بَارَكَ اللَّهُ لَكَ فِي الْمَوْهُوبِ لَكَ، وَشَكَرْ… | Hisn al-Muslim — ﺗﻬنئة المولود له وجوابه |
| 2 | [`audio/adhkar/newborn/048-01-protecting-children.mp3`](audio/adhkar/newborn/048-01-protecting-children.mp3) | Protecting Children | كَانَ رَسُولُ اللَّهِ صلى الله عليه وسلم يُعَوِّذُ ا… | Hisn al-Muslim — ما يعوذ به الأولاد |

</details>

<details>
<summary>Praise &amp; Joy — 3 tracks</summary>

Folder: [`audio/adhkar/praise/`](audio/adhkar/praise/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/praise/122-01-wonder-good-news.mp3`](audio/adhkar/praise/122-01-wonder-good-news.mp3) | Wonder &amp; Good News (1) | سُبْحَانَ اللَّهِ! | Hisn al-Muslim — دعاء التعجب والأمر السار |
| 2 | [`audio/adhkar/praise/122-02-wonder-good-news.mp3`](audio/adhkar/praise/122-02-wonder-good-news.mp3) | Wonder &amp; Good News (2) | اللَّهُ أَكْبَرُ! | Hisn al-Muslim — دعاء التعجب والأمر السار |
| 3 | [`audio/adhkar/praise/123-01-when-good-news-comes.mp3`](audio/adhkar/praise/123-01-when-good-news-comes.mp3) | When Good News Comes | كَانَ النَّبيُّ صلى الله عليه وسلم إِذَا أَتَاهُ أَم… | Hisn al-Muslim — ما يفعل من أتاه أمر يسره |

</details>

<details>
<summary>Prayer — 40 tracks</summary>

Folder: [`audio/adhkar/prayer/`](audio/adhkar/prayer/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/prayer/018-01-opening-supplication-istiftah.mp3`](audio/adhkar/prayer/018-01-opening-supplication-istiftah.mp3) | Opening Supplication (Istiftah) (1) | اللَّهُمَّ بَاعِدْ بَيْنِي وَبَيْنَ خَطَايَايَ كَمَا… | Hisn al-Muslim — دعاء الاستفتاح |
| 2 | [`audio/adhkar/prayer/018-02-opening-supplication-istiftah.mp3`](audio/adhkar/prayer/018-02-opening-supplication-istiftah.mp3) | Opening Supplication (Istiftah) (2) | سُبْحانَكَ اللَّهُمَّ وَبِحَمْدِكَ، وَتَبارَكَ اسْمُ… | Hisn al-Muslim — دعاء الاستفتاح |
| 3 | [`audio/adhkar/prayer/018-03-opening-supplication-istiftah.mp3`](audio/adhkar/prayer/018-03-opening-supplication-istiftah.mp3) | Opening Supplication (Istiftah) (3) | وَجَّهْتُ وَجْهِيَ لِلَّذِي فَطَرَ السَّمَوَاتِ وَال… | Hisn al-Muslim — دعاء الاستفتاح |
| 4 | [`audio/adhkar/prayer/018-04-opening-supplication-istiftah.mp3`](audio/adhkar/prayer/018-04-opening-supplication-istiftah.mp3) | Opening Supplication (Istiftah) (4) | اللَّهُمَّ رَبَّ جِبْرَائِيلَ، وَمِيْكَائِيلَ، وَإِس… | Hisn al-Muslim — دعاء الاستفتاح |
| 5 | [`audio/adhkar/prayer/018-05-opening-supplication-istiftah.mp3`](audio/adhkar/prayer/018-05-opening-supplication-istiftah.mp3) | Opening Supplication (Istiftah) (5) | اللَّهُ أَكْبَرُ كَبِيرَاً، اللَّهُ أَكْبَرُ كَبِيرا… | Hisn al-Muslim — دعاء الاستفتاح |
| 6 | [`audio/adhkar/prayer/018-06-opening-supplication-istiftah.mp3`](audio/adhkar/prayer/018-06-opening-supplication-istiftah.mp3) | Opening Supplication (Istiftah) (6) | اللَّهُمَّ لَكَ الْحَمْدُ، أَنْتَ نُورُ السَّمَوَاتِ… | Hisn al-Muslim — دعاء الاستفتاح |
| 7 | [`audio/adhkar/prayer/019-01-ruku.mp3`](audio/adhkar/prayer/019-01-ruku.mp3) | Ruku (1) | سُبْحانَ رَبِّيَ الْعَظِيمِ . ثلاث مرَّاتٍ | Hisn al-Muslim — دعاء الركوع |
| 8 | [`audio/adhkar/prayer/019-02-ruku.mp3`](audio/adhkar/prayer/019-02-ruku.mp3) | Ruku (2) | سُبْحَانَكَ اللَّهُمَّ رَبَّنَا وَبِحَمْدِكَ، اللَّه… | Hisn al-Muslim — دعاء الركوع |
| 9 | [`audio/adhkar/prayer/019-03-ruku.mp3`](audio/adhkar/prayer/019-03-ruku.mp3) | Ruku (3) | سُبُّوُحٌ، قُدُّوسٌ، رَبُّ المَلاَئِكَةِ وَالرُّوحِ | Hisn al-Muslim — دعاء الركوع |
| 10 | [`audio/adhkar/prayer/019-04-ruku.mp3`](audio/adhkar/prayer/019-04-ruku.mp3) | Ruku (4) | اللَّهُمَّ لَكَ رَكَعْتُ، وَبِكَ آمَنْتُ، وَلَكَ أَس… | Hisn al-Muslim — دعاء الركوع |
| 11 | [`audio/adhkar/prayer/019-05-ruku.mp3`](audio/adhkar/prayer/019-05-ruku.mp3) | Ruku (5) | سُبْحَانَ ذِي الْجَبَرُوتِ، وَالْمَلَكُوتِ، وَالْكِب… | Hisn al-Muslim — دعاء الركوع |
| 12 | [`audio/adhkar/prayer/020-01-rising-from-ruku.mp3`](audio/adhkar/prayer/020-01-rising-from-ruku.mp3) | Rising from Ruku (1) | سَمِعَ اللَّهُ لِمَنْ حَمِدَهُ | Hisn al-Muslim — دعاء الرفع من الركوع |
| 13 | [`audio/adhkar/prayer/020-02-rising-from-ruku.mp3`](audio/adhkar/prayer/020-02-rising-from-ruku.mp3) | Rising from Ruku (2) | رَبَّنَا وَلَكَ الْحَمْدُ، حَمْداً كَثيراً طَيِّباً… | Hisn al-Muslim — دعاء الرفع من الركوع |
| 14 | [`audio/adhkar/prayer/020-03-rising-from-ruku.mp3`](audio/adhkar/prayer/020-03-rising-from-ruku.mp3) | Rising from Ruku (3) | مِلْءَ السَّمَوَاتِ وَمِلْءَ الأَرْضِ، وَمَا بَيْنَه… | Hisn al-Muslim — دعاء الرفع من الركوع |
| 15 | [`audio/adhkar/prayer/021-01-sujud.mp3`](audio/adhkar/prayer/021-01-sujud.mp3) | Sujud (1) | سُبْحَانَ رَبِّيَ الأَعْلَى ثلاث مرَّاتٍ | Hisn al-Muslim — دعاء السجود |
| 16 | [`audio/adhkar/prayer/021-04-sujud.mp3`](audio/adhkar/prayer/021-04-sujud.mp3) | Sujud (4) | اللَّهُمَّ لَكَ سَجَدْتُ وَبِكَ آمَنْتُ، وَلَكَ أَسْ… | Hisn al-Muslim — دعاء السجود |
| 17 | [`audio/adhkar/prayer/021-06-sujud.mp3`](audio/adhkar/prayer/021-06-sujud.mp3) | Sujud (6) | اللَّهُمَّ اغْفِرْ لِي ذَنْبِي كُلَّهُ: دِقَّهُ وَجِ… | Hisn al-Muslim — دعاء السجود |
| 18 | [`audio/adhkar/prayer/021-07-sujud.mp3`](audio/adhkar/prayer/021-07-sujud.mp3) | Sujud (7) | اللَّهُمَّ إِنِّي أَعُوذُ بِرِضَاكَ مِنْ سَخَطِكَ، و… | Hisn al-Muslim — دعاء السجود |
| 19 | [`audio/adhkar/prayer/022-01-between-the-two-sujud.mp3`](audio/adhkar/prayer/022-01-between-the-two-sujud.mp3) | Between the Two Sujud (1) | رَبِّ اغْفِرْ لِي، رَبِّ اغْفِرْ لِي | Hisn al-Muslim — دعاء الجلسة بين السجدتين |
| 20 | [`audio/adhkar/prayer/022-02-between-the-two-sujud.mp3`](audio/adhkar/prayer/022-02-between-the-two-sujud.mp3) | Between the Two Sujud (2) | اللَّهُمَّ اغْفِرْ لِي، وَارْحَمْنِي، وَاهْدِنِي، وَ… | Hisn al-Muslim — دعاء الجلسة بين السجدتين |
| 21 | [`audio/adhkar/prayer/023-01-sajdah-of-recitation.mp3`](audio/adhkar/prayer/023-01-sajdah-of-recitation.mp3) | Sajdah of Recitation (1) | سَجَدَ وَجْهِيَ لِلَّذِي خَلَقَهُ، وَشَقَّ سَمْعَهُ… | Hisn al-Muslim — دعاء سجود التلاوة |
| 22 | [`audio/adhkar/prayer/023-02-sajdah-of-recitation.mp3`](audio/adhkar/prayer/023-02-sajdah-of-recitation.mp3) | Sajdah of Recitation (2) | اللَّهُمَّ اكْتُبْ لِي بِهَا عِنْدَكَ أَجْراً، وَضَع… | Hisn al-Muslim — دعاء سجود التلاوة |
| 23 | [`audio/adhkar/prayer/024-01-tashahhud.mp3`](audio/adhkar/prayer/024-01-tashahhud.mp3) | Tashahhud | التَّحِيَّاتُ لِلَّهِ، وَالصَّلَواتُ، وَالطَّيِّباتُ… | Hisn al-Muslim — التشهد |
| 24 | [`audio/adhkar/prayer/025-01-salawat-after-tashahhud.mp3`](audio/adhkar/prayer/025-01-salawat-after-tashahhud.mp3) | Salawat after Tashahhud (1) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ، وَعَلَى آلِ مُحَمّ… | Hisn al-Muslim — الصلاة على النبي بعد التشهد |
| 25 | [`audio/adhkar/prayer/025-02-salawat-after-tashahhud.mp3`](audio/adhkar/prayer/025-02-salawat-after-tashahhud.mp3) | Salawat after Tashahhud (2) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى أَزْوَاجِهِ… | Hisn al-Muslim — الصلاة على النبي بعد التشهد |
| 26 | [`audio/adhkar/prayer/026-01-dua-before-salam.mp3`](audio/adhkar/prayer/026-01-dua-before-salam.mp3) | Dua before Salam (1) | اللَّهُــمَّ إِنِّي أَعُوذُ بِكَ مِنْ عَذَابِ الْقَب… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 27 | [`audio/adhkar/prayer/026-02-dua-before-salam.mp3`](audio/adhkar/prayer/026-02-dua-before-salam.mp3) | Dua before Salam (2) | اللَّهُمَّ إِنِّي أَعوذُ بِكَ مِنْ عَذَابِ الْقَبْرِ… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 28 | [`audio/adhkar/prayer/026-03-dua-before-salam.mp3`](audio/adhkar/prayer/026-03-dua-before-salam.mp3) | Dua before Salam (3) | اللَّهُمَّ إِنِّي ظَلَمْتُ نَفْسِي ظُلْماً كَثِيراً،… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 29 | [`audio/adhkar/prayer/026-04-dua-before-salam.mp3`](audio/adhkar/prayer/026-04-dua-before-salam.mp3) | Dua before Salam (4) | اللَّهُمَّ اغْفِرْ لِي مَا قَدَّمْتُ، وَمَا أَخَّرْت… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 30 | [`audio/adhkar/prayer/026-05-dua-before-salam.mp3`](audio/adhkar/prayer/026-05-dua-before-salam.mp3) | Dua before Salam (5) | اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ، وَشُكْرِكَ، وَحُ… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 31 | [`audio/adhkar/prayer/026-06-dua-before-salam.mp3`](audio/adhkar/prayer/026-06-dua-before-salam.mp3) | Dua before Salam (6) | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْبُخْلِ، وَأَع… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 32 | [`audio/adhkar/prayer/026-07-dua-before-salam.mp3`](audio/adhkar/prayer/026-07-dua-before-salam.mp3) | Dua before Salam (7) | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْجَنَّةَ وَأَعُوذُ بِ… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 33 | [`audio/adhkar/prayer/026-08-dua-before-salam.mp3`](audio/adhkar/prayer/026-08-dua-before-salam.mp3) | Dua before Salam (8) | اللَّهُمَّ بِعِلْمِكَ الغَيْبَ وَقُدْرَتِكَ عَلَى ال… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 34 | [`audio/adhkar/prayer/026-09-dua-before-salam.mp3`](audio/adhkar/prayer/026-09-dua-before-salam.mp3) | Dua before Salam (9) | اللَّهُمَّ إِنِّي أَسْأَلُكَ يَا أَللَّهُ بِأَنَّكَ… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 35 | [`audio/adhkar/prayer/026-10-dua-before-salam.mp3`](audio/adhkar/prayer/026-10-dua-before-salam.mp3) | Dua before Salam (10) | اللَّهُمَّ إِنِّي أَسْأَلُكَ بِأَنَّ لَكَ الْحَمْدَ… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 36 | [`audio/adhkar/prayer/026-11-dua-before-salam.mp3`](audio/adhkar/prayer/026-11-dua-before-salam.mp3) | Dua before Salam (11) | اللَّهُمَّ إِنِّي أَسْأَلُكَ بِأَنَّي أَشْهَدُ أَنَّ… | Hisn al-Muslim — الدعاء بعد التشهد الأخير قبل السلام |
| 37 | [`audio/adhkar/prayer/028-01-istikharah.mp3`](audio/adhkar/prayer/028-01-istikharah.mp3) | Istikharah | قَالَ جَابرُ بْنُ عَبْدِ اللَّهِ رَضِيَ اللَّهُ عَنْ… | Hisn al-Muslim — دعاء صلاة الاستخارة |
| 38 | [`audio/adhkar/prayer/032-01-qunoot-of-witr.mp3`](audio/adhkar/prayer/032-01-qunoot-of-witr.mp3) | Qunoot of Witr (1) | اللَّهُمَّ اهْدِنِي فِيمَنْ هَدَيْتَ، وَعَافِنِي فِي… | Hisn al-Muslim — دعاء قنوت الوتر |
| 39 | [`audio/adhkar/prayer/032-02-qunoot-of-witr.mp3`](audio/adhkar/prayer/032-02-qunoot-of-witr.mp3) | Qunoot of Witr (2) | اللَّهُمَّ إِنِّي أَعُوذُ بِرِضَاكَ مِنْ سَخَطِكَ، و… | Hisn al-Muslim — دعاء قنوت الوتر |
| 40 | [`audio/adhkar/prayer/032-03-qunoot-of-witr.mp3`](audio/adhkar/prayer/032-03-qunoot-of-witr.mp3) | Qunoot of Witr (3) | اللَّهُمَّ إِيَّاكَ نعْبُدُ، وَلَكَ نُصَلِّي وَنَسْج… | Hisn al-Muslim — دعاء قنوت الوتر |

</details>

<details>
<summary>Protection — 4 tracks</summary>

Folder: [`audio/adhkar/protection/`](audio/adhkar/protection/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/protection/088-01-protection-from-dajjal.mp3`](audio/adhkar/protection/088-01-protection-from-dajjal.mp3) | Protection from Dajjal | مَنْ حَفِظَ عَشْرَ آيَاتٍ مِنْ أَوَّلِ سُورَةِ الْكَ… | Hisn al-Muslim — ما يعصم الله به من الدجال |
| 2 | [`audio/adhkar/protection/092-01-fear-of-shirk.mp3`](audio/adhkar/protection/092-01-fear-of-shirk.mp3) | Fear of Shirk | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أُشْرِكَ بِكَ وَ… | Hisn al-Muslim — دعاء الخوف من الشرك |
| 3 | [`audio/adhkar/protection/094-01-bad-omens.mp3`](audio/adhkar/protection/094-01-bad-omens.mp3) | Bad Omens | اللَّهُمَّ لاَ طَيْرَ إِلاَّ طَيْرُكَ، وَلاَ خَيْرَ… | Hisn al-Muslim — دعاء كراهية الطيرة |
| 4 | [`audio/adhkar/protection/125-01-fear-of-the-evil-eye.mp3`](audio/adhkar/protection/125-01-fear-of-the-evil-eye.mp3) | Fear of the Evil Eye | إِذَا رَأَى أَحَدُكُم مِنْ أَخِيهِ، أَوْ مِنْ نَفْسِ… | Hisn al-Muslim — دعاء من خشي أن يصيب شيئا بعينه |

</details>

<details>
<summary>Repentance — 7 tracks</summary>

Folder: [`audio/adhkar/repentance/`](audio/adhkar/repentance/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/repentance/044-01-after-committing-a-sin.mp3`](audio/adhkar/repentance/044-01-after-committing-a-sin.mp3) | After Committing a Sin | مَا مِنْ عَبْدٍ يُذنِبُ ذَنْباً فَيُحْسِنُ الطُّهُور… | Hisn al-Muslim — ما يقول ويفعل من أذنب ذنبا |
| 2 | [`audio/adhkar/repentance/129-01-istighfar-repentance.mp3`](audio/adhkar/repentance/129-01-istighfar-repentance.mp3) | Istighfar &amp; Repentance (1) | قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم: وَاللَّهِ… | Hisn al-Muslim — الاستغفار و التوبة |
| 3 | [`audio/adhkar/repentance/129-02-istighfar-repentance.mp3`](audio/adhkar/repentance/129-02-istighfar-repentance.mp3) | Istighfar &amp; Repentance (2) | وَقَالَ صلى الله عليه وسلم: يَا أَيُّهَا النَّاسُ تُ… | Hisn al-Muslim — الاستغفار و التوبة |
| 4 | [`audio/adhkar/repentance/129-03-istighfar-repentance.mp3`](audio/adhkar/repentance/129-03-istighfar-repentance.mp3) | Istighfar &amp; Repentance (3) | وَقَالَ صلى الله عليه وسلم: مَنْ قَالَ أَسْتَغْفِرُ… | Hisn al-Muslim — الاستغفار و التوبة |
| 5 | [`audio/adhkar/repentance/129-04-istighfar-repentance.mp3`](audio/adhkar/repentance/129-04-istighfar-repentance.mp3) | Istighfar &amp; Repentance (4) | وَقَالَ صلى الله عليه وسلم: أَقْرَبُ مَا يَكُونُ الر… | Hisn al-Muslim — الاستغفار و التوبة |
| 6 | [`audio/adhkar/repentance/129-05-istighfar-repentance.mp3`](audio/adhkar/repentance/129-05-istighfar-repentance.mp3) | Istighfar &amp; Repentance (5) | وَقَالَ صلى الله عليه وسلم: أَقْرَبُ مَا يَكُونُ الْ… | Hisn al-Muslim — الاستغفار و التوبة |
| 7 | [`audio/adhkar/repentance/129-06-istighfar-repentance.mp3`](audio/adhkar/repentance/129-06-istighfar-repentance.mp3) | Istighfar &amp; Repentance (6) | وَقَالَ صلى الله عليه وسلم: إِنَّهُ لَيُغَانُ عَلَى… | Hisn al-Muslim — الاستغفار و التوبة |

</details>

<details>
<summary>Shaytan &amp; Whisperings — 7 tracks</summary>

Folder: [`audio/adhkar/shaytan/`](audio/adhkar/shaytan/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/shaytan/040-01-whisperings-in-faith.mp3`](audio/adhkar/shaytan/040-01-whisperings-in-faith.mp3) | Whisperings in Faith (1) | يَسْتَعِيذُ بِاللَّهِ و يَنْتَهِي عَمَّا شك فِيهِ | Hisn al-Muslim — دعاء من أصابه وسوسة في الإيمان |
| 2 | [`audio/adhkar/shaytan/040-02-whisperings-in-faith.mp3`](audio/adhkar/shaytan/040-02-whisperings-in-faith.mp3) | Whisperings in Faith (2) | يَقُولُ: آمَنْتُ بِاللَّهِ وَرُسُلِهِ | Hisn al-Muslim — دعاء من أصابه وسوسة في الإيمان |
| 3 | [`audio/adhkar/shaytan/042-01-whisperings-in-prayer.mp3`](audio/adhkar/shaytan/042-01-whisperings-in-prayer.mp3) | Whisperings in Prayer | أَعُوذُ بِاللَّهِ مِنَ الشَّيطَانِ الرَّجِيمِ، وَاتْ… | Hisn al-Muslim — دعاء الوسوسة في الصلاة و القراءة |
| 4 | [`audio/adhkar/shaytan/045-01-repelling-satan.mp3`](audio/adhkar/shaytan/045-01-repelling-satan.mp3) | Repelling Satan (1) | الْاسْتِعَاذَةُ بِاللَّهِ مِنْهُ | Hisn al-Muslim — دعاء طرد الشيطان و وساوسه |
| 5 | [`audio/adhkar/shaytan/045-02-repelling-satan.mp3`](audio/adhkar/shaytan/045-02-repelling-satan.mp3) | Repelling Satan (2) | الْأَذَانُ | Hisn al-Muslim — دعاء طرد الشيطان و وساوسه |
| 6 | [`audio/adhkar/shaytan/045-03-repelling-satan.mp3`](audio/adhkar/shaytan/045-03-repelling-satan.mp3) | Repelling Satan (3) | الْأَذْكَارُ وَقِرَاءَةُ الْقُرْآنِ | Hisn al-Muslim — دعاء طرد الشيطان و وساوسه |
| 7 | [`audio/adhkar/shaytan/128-01-repelling-strong-devils.mp3`](audio/adhkar/shaytan/128-01-repelling-strong-devils.mp3) | Repelling Strong Devils | أَعُوذُ بكَلِمَاتِ اللَّهِ التَّامَّاتِ الَّتِي لاَ… | Hisn al-Muslim — ما يقول لرد كيد مردة الشياطين |

</details>

<details>
<summary>Sleep — 16 tracks</summary>

Folder: [`audio/adhkar/sleep/`](audio/adhkar/sleep/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/sleep/01-before-sleeping-dua-bismikallahumma.mp3`](audio/adhkar/sleep/01-before-sleeping-dua-bismikallahumma.mp3) | Before Sleeping Dua (Bismikallahumma) | بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا | Sahih Bukhari 6324 |
| 2 | [`audio/adhkar/sleep/02-laying-down-my-side-bismika-rabbi.mp3`](audio/adhkar/sleep/02-laying-down-my-side-bismika-rabbi.mp3) | Laying Down My Side (Bismika Rabbi) | بِاسْمِكَ رَبِّي وَضَعْتُ جَنْبِي، وَبِكَ أَرْفَعُهُ… | Sahih Bukhari 6320 · Muslim 2714 |
| 3 | [`audio/adhkar/sleep/03-protection-on-the-day-of-resurrection-3x.mp3`](audio/adhkar/sleep/03-protection-on-the-day-of-resurrection-3x.mp3) | Protection on the Day of Resurrection (3x) | اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَادَكَ | Sunan Abi Dawud 5045 (Sahih) |
| 4 | [`audio/adhkar/sleep/002-03-before-sleep.mp3`](audio/adhkar/sleep/002-03-before-sleep.mp3) | Before Sleep (3) | آمَنَ الرَّسُولُ بِمَا أُنزِلَ إِلَيْهِ مِن رَّبِّهِ… | Hisn al-Muslim — أذكار النوم |
| 5 | [`audio/adhkar/sleep/002-04-before-sleep.mp3`](audio/adhkar/sleep/002-04-before-sleep.mp3) | Before Sleep (4) | بِاسْمِكَ رَبِّي وَضَعْتُ جَنْبِي، وَبِكَ أَرْفَعُهُ… | Hisn al-Muslim — أذكار النوم |
| 6 | [`audio/adhkar/sleep/002-05-before-sleep.mp3`](audio/adhkar/sleep/002-05-before-sleep.mp3) | Before Sleep (5) | اللَّهُمَّ إِنَّكَ خَلَقْتَ نَفْسِي وَأَنْتَ تَوَفَّ… | Hisn al-Muslim — أذكار النوم |
| 7 | [`audio/adhkar/sleep/002-06-before-sleep.mp3`](audio/adhkar/sleep/002-06-before-sleep.mp3) | Before Sleep (6) | اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَادَكَ | Hisn al-Muslim — أذكار النوم |
| 8 | [`audio/adhkar/sleep/002-07-before-sleep.mp3`](audio/adhkar/sleep/002-07-before-sleep.mp3) | Before Sleep (7) | بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا | Hisn al-Muslim — أذكار النوم |
| 9 | [`audio/adhkar/sleep/002-08-before-sleep.mp3`](audio/adhkar/sleep/002-08-before-sleep.mp3) | Before Sleep (8) | سُبْحَانَ اللَّهِ ثلاثاً وثلاثين وَالْحَمْدُ لِلَّهِ… | Hisn al-Muslim — أذكار النوم |
| 10 | [`audio/adhkar/sleep/002-09-before-sleep.mp3`](audio/adhkar/sleep/002-09-before-sleep.mp3) | Before Sleep (9) | اللَّهُمَّ رَبَّ السَّمَوَاتِ السَّبْعِ وَرَبَّ الأَ… | Hisn al-Muslim — أذكار النوم |
| 11 | [`audio/adhkar/sleep/002-10-before-sleep.mp3`](audio/adhkar/sleep/002-10-before-sleep.mp3) | Before Sleep (10) | الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا، وَ… | Hisn al-Muslim — أذكار النوم |
| 12 | [`audio/adhkar/sleep/002-12-before-sleep.mp3`](audio/adhkar/sleep/002-12-before-sleep.mp3) | Before Sleep (12) | يَقْرَأُ الم تَنْزِيلَ السَّجْدَة ِ، وَتَبَارَكَ الّ… | Hisn al-Muslim — أذكار النوم |
| 13 | [`audio/adhkar/sleep/002-13-before-sleep.mp3`](audio/adhkar/sleep/002-13-before-sleep.mp3) | Before Sleep (13) | اللَّهُمَّ أَسْلَمْتُ نَفْسِي إِلَيْكَ، وَفَوَّضْتُ… | Hisn al-Muslim — أذكار النوم |
| 14 | [`audio/adhkar/sleep/029-01-turning-at-night.mp3`](audio/adhkar/sleep/029-01-turning-at-night.mp3) | Turning at Night | لاَ إِلَهَ إِلاَّ اللَّهُ الْوَاحِدُ الْقَهّارُ، رَب… | Hisn al-Muslim — الدعاء إذا تقلب ليلا |
| 15 | [`audio/adhkar/sleep/030-01-fear-during-sleep.mp3`](audio/adhkar/sleep/030-01-fear-during-sleep.mp3) | Fear During Sleep | أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ غَضَبِ… | Hisn al-Muslim — دعاء الفزع في النوم و من بُلِيَ بالوحشة |
| 16 | [`audio/adhkar/sleep/031-02-seeing-a-dream.mp3`](audio/adhkar/sleep/031-02-seeing-a-dream.mp3) | Seeing a Dream (2) | ويَقُومُ يُصَلِّي إِنْ أَرَادَ ذَلِكَ | Hisn al-Muslim — ما يفعل من رأى الرؤيا أو الحلم |

</details>

<details>
<summary>Sneezing — 2 tracks</summary>

Folder: [`audio/adhkar/sneezing/`](audio/adhkar/sneezing/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/sneezing/077-01-sneezing.mp3`](audio/adhkar/sneezing/077-01-sneezing.mp3) | Sneezing | إِذَا عَطَسَ أَحَدُكُم فَلْيَقُلِ الْحَمْدُ لِلَّهِ،… | Hisn al-Muslim — دعاء العطاس |
| 2 | [`audio/adhkar/sneezing/078-01-non-muslim-sneezing.mp3`](audio/adhkar/sneezing/078-01-non-muslim-sneezing.mp3) | Non-Muslim Sneezing | يَهْدِيكُمُ اللَّهُ وَيُصْلِحُ بَالَكُمْ | Hisn al-Muslim — ما يقال للكافر إذا عطس فحمد الله |

</details>

<details>
<summary>Social Etiquette — 12 tracks</summary>

Folder: [`audio/adhkar/social/`](audio/adhkar/social/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/social/086-01-reply-to-may-allah-forgive-you.mp3`](audio/adhkar/social/086-01-reply-to-may-allah-forgive-you.mp3) | Reply to May Allah Forgive You | وَلَكَ | Hisn al-Muslim — الدعاء لمن قال غفر الله لك |
| 2 | [`audio/adhkar/social/087-01-repaying-a-favor.mp3`](audio/adhkar/social/087-01-repaying-a-favor.mp3) | Repaying a Favor | جَزَاكَ اللَّهُ خَيْراً | Hisn al-Muslim — الدعاء لمن صنع إليك معروفا |
| 3 | [`audio/adhkar/social/089-01-reply-to-love-for-allah.mp3`](audio/adhkar/social/089-01-reply-to-love-for-allah.mp3) | Reply to Love for Allah | أَحَبَّكَ الَّذِي أَحْبَبْتَنِي لَهُ | Hisn al-Muslim — الدعاء لمن قال إني أحبك في الله |
| 4 | [`audio/adhkar/social/090-01-when-offered-wealth.mp3`](audio/adhkar/social/090-01-when-offered-wealth.mp3) | When Offered Wealth | بَارَكَ اللَّهُ لَكَ فِي أَهْلِكَ وَمَالِكَ | Hisn al-Muslim — الدعاء لمن عرض عليك ماله |
| 5 | [`audio/adhkar/social/093-01-reply-to-barakallahu-feek.mp3`](audio/adhkar/social/093-01-reply-to-barakallahu-feek.mp3) | Reply to Barakallahu Feek | وَفِيكَ بَارَكَ اللَّهُ | Hisn al-Muslim — الدعاء لمن قال بارك الله فيك |
| 6 | [`audio/adhkar/social/108-01-spreading-salam.mp3`](audio/adhkar/social/108-01-spreading-salam.mp3) | Spreading Salam (1) | قَالَ رَسُولُ اللَّهِ صلى الله عليه وسلم: لاَ تَدْخُ… | Hisn al-Muslim — إفشاء السلام |
| 7 | [`audio/adhkar/social/108-02-spreading-salam.mp3`](audio/adhkar/social/108-02-spreading-salam.mp3) | Spreading Salam (2) | ثَلاَثٌ مَنْ جَمَعَهُنَّ فَقَدْ جَمَعَ الْإِيمَانَ:… | Hisn al-Muslim — إفشاء السلام |
| 8 | [`audio/adhkar/social/108-03-spreading-salam.mp3`](audio/adhkar/social/108-03-spreading-salam.mp3) | Spreading Salam (3) | وَعَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ رَضِيَ اللَّهُ عَن… | Hisn al-Muslim — إفشاء السلام |
| 9 | [`audio/adhkar/social/109-01-replying-to-a-non-muslim.mp3`](audio/adhkar/social/109-01-replying-to-a-non-muslim.mp3) | Replying to a Non-Muslim | إذَا سَلَّمَ عَلَيْكُمْ أَهْلُ الْكِتَابِ فَقُولُوا:… | Hisn al-Muslim — كيف يرد السلام على الكافر إذا سلم |
| 10 | [`audio/adhkar/social/112-01-for-one-you-insulted.mp3`](audio/adhkar/social/112-01-for-one-you-insulted.mp3) | For One You Insulted | قَالَ النَّبِيُّ صلى الله عليه وسلم: اللَّهُمَّ فَأَ… | Hisn al-Muslim — الدعاء لمن سببته |
| 11 | [`audio/adhkar/social/113-01-when-praising-a-muslim.mp3`](audio/adhkar/social/113-01-when-praising-a-muslim.mp3) | When Praising a Muslim | قَالَ النَّبِيُّ صلى الله عليه وسلم: إِذَا كَانَ أَح… | Hisn al-Muslim — ما يقول المسلم إذا مدح المسلم |
| 12 | [`audio/adhkar/social/114-01-when-praised.mp3`](audio/adhkar/social/114-01-when-praised.mp3) | When Praised | اللَّهُمَّ لاَ تُؤَاخِذْنِي بِمَا يَقُولُونَ، وَاغْف… | Hisn al-Muslim — ما يقول المسلم إذا زكي |

</details>

<details>
<summary>Tasbih — 13 tracks</summary>

Folder: [`audio/adhkar/tasbih/`](audio/adhkar/tasbih/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/tasbih/130-01-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-01-virtue-of-tasbih.mp3) | Virtue of Tasbih (1) | قَالَ صلى الله عليه وسلم مَنْ قَالَ: سُبْحَانَ اللَّ… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 2 | [`audio/adhkar/tasbih/130-02-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-02-virtue-of-tasbih.mp3) | Virtue of Tasbih (2) | وَقَالَ صلى الله عليه وسلم: مَنْ قَالَ لاَ إِلَهَ إِ… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 3 | [`audio/adhkar/tasbih/130-03-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-03-virtue-of-tasbih.mp3) | Virtue of Tasbih (3) | وَقَالَ صلى الله عليه وسلم: كَلِمَتَانِ خَفِيفَتَانِ… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 4 | [`audio/adhkar/tasbih/130-04-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-04-virtue-of-tasbih.mp3) | Virtue of Tasbih (4) | وَقَالَ صلى الله عليه وسلم: لَأَنْ أَقُولَ سُبْحَانَ… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 5 | [`audio/adhkar/tasbih/130-05-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-05-virtue-of-tasbih.mp3) | Virtue of Tasbih (5) | وَقَالَ صلى الله عليه وسلم: أَيَعْجِزُ أَحَدُكُم أَن… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 6 | [`audio/adhkar/tasbih/130-06-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-06-virtue-of-tasbih.mp3) | Virtue of Tasbih (6) | مَنْ قَالَ: سُبْحَانَ اللَّهِ الْعَظِيمِ وَبِحَمْدِه… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 7 | [`audio/adhkar/tasbih/130-07-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-07-virtue-of-tasbih.mp3) | Virtue of Tasbih (7) | وَقَالَ صلى الله عليه وسلم: يَا عَبْدَ اللَّهِ بْنَ… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 8 | [`audio/adhkar/tasbih/130-08-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-08-virtue-of-tasbih.mp3) | Virtue of Tasbih (8) | وَقَالَ صلى الله عليه وسلم: أَحَبُّ الْكَلاَمِ إِلَى… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 9 | [`audio/adhkar/tasbih/130-09-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-09-virtue-of-tasbih.mp3) | Virtue of Tasbih (9) | جَاءَ أَعْرَابِيٌّ إِلَى رَسُولِ اللَّهِ صلى الله عل… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 10 | [`audio/adhkar/tasbih/130-10-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-10-virtue-of-tasbih.mp3) | Virtue of Tasbih (10) | كَانَ الرَّجُلُ إِذَا أَسْلَمَ عَلَّمَهُ النَّبيُّ ص… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 11 | [`audio/adhkar/tasbih/130-11-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-11-virtue-of-tasbih.mp3) | Virtue of Tasbih (11) | إِنَّ أَفْضَلَ الدُّعَاءِ الْحَمْدُ لِلَّهِ، وَأَفْض… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 12 | [`audio/adhkar/tasbih/130-12-virtue-of-tasbih.mp3`](audio/adhkar/tasbih/130-12-virtue-of-tasbih.mp3) | Virtue of Tasbih (12) | الباقيات الصالحات : سبحان الله والحمد لله ، ولا إله… | Hisn al-Muslim — فضل التسبيح و التحميد، و التهليل، و التكبير |
| 13 | [`audio/adhkar/tasbih/131-01-how-the-prophet-made-tasbih.mp3`](audio/adhkar/tasbih/131-01-how-the-prophet-made-tasbih.mp3) | How the Prophet ﷺ Made Tasbih | عَنْ عَبْدِ اللَّهِ بْنِ عَمْرٍو رضي الله عنه قَالَ:… | Hisn al-Muslim — كيف كان النبي يسبح؟ |

</details>

<details>
<summary>Toilet &amp; Wudu — 2 tracks</summary>

Folder: [`audio/adhkar/toilet/`](audio/adhkar/toilet/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/toilet/004-01-entering-the-toilet.mp3`](audio/adhkar/toilet/004-01-entering-the-toilet.mp3) | Entering the Toilet | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْخُبْثِ وَالْخ… | Hisn al-Muslim — دعاء دخول الخلاء |
| 2 | [`audio/adhkar/toilet/005-01-leaving-the-toilet.mp3`](audio/adhkar/toilet/005-01-leaving-the-toilet.mp3) | Leaving the Toilet | غُفْرَانَكَ | Hisn al-Muslim — دعاء الخروج من الخلاء |

</details>

<details>
<summary>Travel — 10 tracks</summary>

Folder: [`audio/adhkar/travel/`](audio/adhkar/travel/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/travel/095-01-riding.mp3`](audio/adhkar/travel/095-01-riding.mp3) | Riding | بِسْمِ اللَّهِ، وَالْحَمْدُ للَّهِ سُبْحَانَ الَّذِي… | Hisn al-Muslim — دعاء الركوب |
| 2 | [`audio/adhkar/travel/096-01-travel.mp3`](audio/adhkar/travel/096-01-travel.mp3) | Travel | اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ… | Hisn al-Muslim — دعاء السفر |
| 3 | [`audio/adhkar/travel/097-01-entering-a-town.mp3`](audio/adhkar/travel/097-01-entering-a-town.mp3) | Entering a Town | اللَّهُمَّ رَبَّ السَّمَوَاتِ السَّبْعِ وَمَا أَظْلَ… | Hisn al-Muslim — دعاء دخول القرية أو البلدة |
| 4 | [`audio/adhkar/travel/100-01-traveler-for-resident.mp3`](audio/adhkar/travel/100-01-traveler-for-resident.mp3) | Traveler for Resident | أَسْتَوْدِعُكُمُ اللَّهَ الَّذِي لاَ تَضِيعُ وَدَائِ… | Hisn al-Muslim — دعاء المسافر للمقيم |
| 5 | [`audio/adhkar/travel/101-01-resident-for-traveler.mp3`](audio/adhkar/travel/101-01-resident-for-traveler.mp3) | Resident for Traveler (1) | أَسْتَوْدِعُ اللَّهَ دِينَكَ، وَأَمَانَتَكَ، وَخَوَا… | Hisn al-Muslim — دعاء المقيم للمسافر |
| 6 | [`audio/adhkar/travel/101-02-resident-for-traveler.mp3`](audio/adhkar/travel/101-02-resident-for-traveler.mp3) | Resident for Traveler (2) | زَوَّدَكَ اللَّهُ التَّقْوَى، وَغَفَرَ ذَنْبَكَ، وَي… | Hisn al-Muslim — دعاء المقيم للمسافر |
| 7 | [`audio/adhkar/travel/102-01-takbir-while-traveling.mp3`](audio/adhkar/travel/102-01-takbir-while-traveling.mp3) | Takbir While Traveling | قَالَ جَابِرٌ رضي الله عنه: كُنَّا إِذَا صَعَدْنَا ك… | Hisn al-Muslim — التكبير و التسبيح في سير السفر |
| 8 | [`audio/adhkar/travel/103-01-traveler-at-dawn.mp3`](audio/adhkar/travel/103-01-traveler-at-dawn.mp3) | Traveler at Dawn | سَمَّعَ سَامِعٌ بِحَمْدِ اللَّهِ، وَحُسْنِ بَلاَئِهِ… | Hisn al-Muslim — دعاء المسافر إذا أسحر |
| 9 | [`audio/adhkar/travel/104-01-stopping-on-a-journey.mp3`](audio/adhkar/travel/104-01-stopping-on-a-journey.mp3) | Stopping on a Journey | أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ… | Hisn al-Muslim — الدعاء إذا نزل مترلا في سفر أو غيره |
| 10 | [`audio/adhkar/travel/105-01-returning-from-travel.mp3`](audio/adhkar/travel/105-01-returning-from-travel.mp3) | Returning from Travel | يُكَبِّرُ عَلَى كُلِّ شَرَفٍ ثَلاَثَ تَكْبِيرَاتٍ ثُ… | Hisn al-Muslim — ذكر الرجوع من السفر |

</details>

<details>
<summary>Waking — 10 tracks</summary>

Folder: [`audio/adhkar/waking/`](audio/adhkar/waking/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/waking/01-upon-waking-up-from-sleep.mp3`](audio/adhkar/waking/01-upon-waking-up-from-sleep.mp3) | Upon Waking Up From Sleep | الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَ… | Sahih Bukhari 6312 |
| 2 | [`audio/adhkar/waking/02-gratitude-for-health-returning-of-soul.mp3`](audio/adhkar/waking/02-gratitude-for-health-returning-of-soul.mp3) | Gratitude for Health &amp; Returning of Soul | الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي فِي جَسَدِي، وَر… | Jami' at-Tirmidhi 3401 (Hasan) |
| 3 | [`audio/adhkar/waking/03-waking-up-during-the-night-guaranteed.mp3`](audio/adhkar/waking/03-waking-up-during-the-night-guaranteed.mp3) | Waking Up During the Night (Guaranteed Acceptance) | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ،… | Sahih Bukhari 1154 |
| 4 | [`audio/adhkar/waking/04-supplication-after-completing-wudu.mp3`](audio/adhkar/waking/04-supplication-after-completing-wudu.mp3) | Supplication After Completing Wudu | أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا… | Sahih Muslim 234 · Tirmidhi 55 |
| 5 | [`audio/adhkar/waking/05-supplication-after-the-adhan.mp3`](audio/adhkar/waking/05-supplication-after-the-adhan.mp3) | Supplication After the Adhan | اللَّهُمَّ رَبَّ هَذِهِ الدَّعْوَةِ التَّامَّةِ، وَا… | Sahih Bukhari 614 |
| 6 | [`audio/adhkar/waking/06-expiation-of-a-gathering-kaffarat-al.mp3`](audio/adhkar/waking/06-expiation-of-a-gathering-kaffarat-al.mp3) | Expiation of a Gathering (Kaffarat al-Majlis) | سُبْحَانَكَ اللَّهُمَّ وَبِحَمْدِكَ، أَشْهَدُ أَنْ ل… | Sunan Abi Dawud 4859 · Tirmidhi 3433 |
| 7 | [`audio/adhkar/waking/003-01-upon-waking.mp3`](audio/adhkar/waking/003-01-upon-waking.mp3) | Upon Waking (1) | الْحَمْدُ للَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَا… | Hisn al-Muslim — أذكار الاستيقاظ من النوم |
| 8 | [`audio/adhkar/waking/003-02-upon-waking.mp3`](audio/adhkar/waking/003-02-upon-waking.mp3) | Upon Waking (2) | لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ شَريكَ لَهُ،… | Hisn al-Muslim — أذكار الاستيقاظ من النوم |
| 9 | [`audio/adhkar/waking/003-03-upon-waking.mp3`](audio/adhkar/waking/003-03-upon-waking.mp3) | Upon Waking (3) | الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي فِي جَسَدِي، وَر… | Hisn al-Muslim — أذكار الاستيقاظ من النوم |
| 10 | [`audio/adhkar/waking/003-04-upon-waking.mp3`](audio/adhkar/waking/003-04-upon-waking.mp3) | Upon Waking (4) | إِنَّ فِي خَلْقِ السَّمَوَاتِ وَالأَرْضِ وَاخْتِلاَف… | Hisn al-Muslim — أذكار الاستيقاظ من النوم |

</details>

<details>
<summary>Weather — 9 tracks</summary>

Folder: [`audio/adhkar/weather/`](audio/adhkar/weather/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/weather/061-01-wind.mp3`](audio/adhkar/weather/061-01-wind.mp3) | Wind (1) | اللَّهُمَّ إِنِّي أَسْــــــأَلُكَ خَيْرَهَا، وَأَعُ… | Hisn al-Muslim — دعاء الريح |
| 2 | [`audio/adhkar/weather/061-02-wind.mp3`](audio/adhkar/weather/061-02-wind.mp3) | Wind (2) | اللَّهُمَّ إِنِّي أَسْأَلُكَ خَيْرَهَا، وَخَيْرَ مَا… | Hisn al-Muslim — دعاء الريح |
| 3 | [`audio/adhkar/weather/062-01-thunder.mp3`](audio/adhkar/weather/062-01-thunder.mp3) | Thunder | سُبْحَانَ الَّذِي يُسَبِّحُ الرَّعْدُ بِحَمْدِهِ وَا… | Hisn al-Muslim — دعاء الرعد |
| 4 | [`audio/adhkar/weather/063-01-rain-prayer.mp3`](audio/adhkar/weather/063-01-rain-prayer.mp3) | Rain Prayer (1) | اللَّهُمَّ اسْقِنَا غَيْثاً مُغِيثاً مَرِيئاً مَرِيع… | Hisn al-Muslim — من أدعية الاستسقاء |
| 5 | [`audio/adhkar/weather/063-02-rain-prayer.mp3`](audio/adhkar/weather/063-02-rain-prayer.mp3) | Rain Prayer (2) | اللَّهُمَّ أَغِثْنَا، اللَّهُمَّ أَغِثْنَا، اللَّهُم… | Hisn al-Muslim — من أدعية الاستسقاء |
| 6 | [`audio/adhkar/weather/063-03-rain-prayer.mp3`](audio/adhkar/weather/063-03-rain-prayer.mp3) | Rain Prayer (3) | اللَّهُمَّ اسْقِ عِبَادَكَ، وَبَهَائِمَكَ، وَانْشُرْ… | Hisn al-Muslim — من أدعية الاستسقاء |
| 7 | [`audio/adhkar/weather/064-01-when-rain-falls.mp3`](audio/adhkar/weather/064-01-when-rain-falls.mp3) | When Rain Falls | اللَّهُمَّ صَيِّباً نَافِعاً | Hisn al-Muslim — الدعاء إذا نزل المطر |
| 8 | [`audio/adhkar/weather/065-01-after-rain.mp3`](audio/adhkar/weather/065-01-after-rain.mp3) | After Rain | مُطِرْنَا بِفَضْلِ اللَّهِ وَرَحْمَتِهِ | Hisn al-Muslim — الذكر بعد نزول المطر |
| 9 | [`audio/adhkar/weather/066-01-clearing-of-rain.mp3`](audio/adhkar/weather/066-01-clearing-of-rain.mp3) | Clearing of Rain | اللَّهُمَّ حَوَالَيْنَا وَلاَ عَلَيْنَا، اللَّهُمَّ… | Hisn al-Muslim — من أدعية الاستصحاء |

</details>

<details>
<summary>Wudu — 4 tracks</summary>

Folder: [`audio/adhkar/wudu/`](audio/adhkar/wudu/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/adhkar/wudu/006-01-before-wudu.mp3`](audio/adhkar/wudu/006-01-before-wudu.mp3) | Before Wudu | بِسْمِ اللَّهِ | Hisn al-Muslim — الذكر قبل الوضوء |
| 2 | [`audio/adhkar/wudu/007-01-after-wudu.mp3`](audio/adhkar/wudu/007-01-after-wudu.mp3) | After Wudu (1) | أَشْهَدُ أَنْ لاَ إِلَهَ إِلاَّ اللَّهُ وَحْدَهُ لاَ… | Hisn al-Muslim — الذكر بعد الفراغ من الوضوء |
| 3 | [`audio/adhkar/wudu/007-02-after-wudu.mp3`](audio/adhkar/wudu/007-02-after-wudu.mp3) | After Wudu (2) | اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْن… | Hisn al-Muslim — الذكر بعد الفراغ من الوضوء |
| 4 | [`audio/adhkar/wudu/007-03-after-wudu.mp3`](audio/adhkar/wudu/007-03-after-wudu.mp3) | After Wudu (3) | سُبْحانَكَ اللَّهُمَّ وَبِحَمْدِكَ، أَشْهَدُ أَنْ لا… | Hisn al-Muslim — الذكر بعد الفراغ من الوضوء |

</details>

### [Masnoon & Quranic Duas](audio/duas/) ([`audio/duas/`](audio/duas/) — 59 Tracks)

<details>
<summary>Masnoon &amp; Quranic Duas — 19 tracks</summary>

Folder: [`audio/duas/`](audio/duas/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/duas/01-before-eating.mp3`](audio/duas/01-before-eating.mp3) | Before Eating | بِسْمِ اللَّهِ وَعَلَى بَرَكَةِ اللَّهِ | Sunan Abi Dawud 3767 |
| 2 | [`audio/duas/02-after-eating.mp3`](audio/duas/02-after-eating.mp3) | After Eating | الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا وَج… | Sunan Abi Dawud 3850 |
| 3 | [`audio/duas/03-leaving-home.mp3`](audio/duas/03-leaving-home.mp3) | Leaving Home | بِسْمِ اللَّهِ تَوَكَّلْتُ عَلَى اللَّهِ، لَا حَوْلَ… | Sunan Abi Dawud 5095 |
| 4 | [`audio/duas/04-dua-for-travel.mp3`](audio/duas/04-dua-for-travel.mp3) | Dua for Travel | سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَذَا وَمَا كُنَّا ل… | Sahih Muslim 1342 |
| 5 | [`audio/duas/05-entering-the-mosque.mp3`](audio/duas/05-entering-the-mosque.mp3) | Entering the Mosque | اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ | Sahih Muslim 713 |
| 6 | [`audio/duas/06-leaving-the-mosque.mp3`](audio/duas/06-leaving-the-mosque.mp3) | Leaving the Mosque | اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ فَضْلِكَ | Sahih Muslim 713 |
| 7 | [`audio/duas/07-beneficial-knowledge-provision-after-fajr.mp3`](audio/duas/07-beneficial-knowledge-provision-after-fajr.mp3) | Beneficial Knowledge &amp; Provision (After Fajr) | اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا، وَرِز… | Sunan Ibn Majah 925 |
| 8 | [`audio/duas/08-comprehensive-quranic-dua.mp3`](audio/duas/08-comprehensive-quranic-dua.mp3) | Comprehensive Quranic Dua | رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي الْآخِ… | Quran 2:201 &amp; Sahih Bukhari 6389 |
| 9 | [`audio/duas/09-dua-for-parents.mp3`](audio/duas/09-dua-for-parents.mp3) | Dua for Parents | رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا | Quran 17:24 |
| 10 | [`audio/duas/10-dua-in-distress.mp3`](audio/duas/10-dua-in-distress.mp3) | Dua in Distress | لَا إِلَهَ إِلَّا أَنْتَ سُبْحَانَكَ إِنِّي كُنْتُ م… | Quran 21:87 &amp; Tirmidhi 3505 |
| 11 | [`audio/duas/11-steadfastness-of-heart.mp3`](audio/duas/11-steadfastness-of-heart.mp3) | Steadfastness of Heart | يَا مُقَلِّبَ الْقُلُوبِ ثَبِّتْ قَلْبِي عَلَى دِينِ… | Jami' at-Tirmidhi 2140 |
| 12 | [`audio/duas/12-increase-in-knowledge.mp3`](audio/duas/12-increase-in-knowledge.mp3) | Increase in Knowledge | رَبِّ زِدْنِي عِلْمًا | Quran 20:114 |
| 13 | [`audio/duas/13-dua-for-healing-the-sick.mp3`](audio/duas/13-dua-for-healing-the-sick.mp3) | Dua for Healing the Sick | اللَّهُمَّ رَبَّ النَّاسِ أَذْهِبِ الْبَاسَ، اشْفِ أ… | Sahih Bukhari 5743 |
| 14 | [`audio/duas/14-refuge-from-anxiety-grief-debt.mp3`](audio/duas/14-refuge-from-anxiety-grief-debt.mp3) | Refuge from Anxiety, Grief &amp; Debt | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَ… | Sahih Bukhari 6369 |
| 15 | [`audio/duas/15-when-it-rains.mp3`](audio/duas/15-when-it-rains.mp3) | When It Rains | اللَّهُمَّ صَيِّبًا نَافِعًا | Sahih Bukhari 1032 |
| 16 | [`audio/duas/16-dua-of-laylat-al-qadr-pardon.mp3`](audio/duas/16-dua-of-laylat-al-qadr-pardon.mp3) | Dua of Laylat al-Qadr &amp; Pardon | اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ فَاعْفُ… | Jami' at-Tirmidhi 3513 |
| 17 | [`audio/duas/17-entering-home.mp3`](audio/duas/17-entering-home.mp3) | Entering Home | بِسْمِ اللَّهِ وَلَجْنَا، وَبِسْمِ اللَّهِ خَرَجْنَا… | Sunan Abi Dawud 5096 |
| 18 | [`audio/duas/18-dua-for-ease-in-all-affairs.mp3`](audio/duas/18-dua-for-ease-in-all-affairs.mp3) | Dua for Ease in All Affairs | اللَّهُمَّ لَا سَهْلَ إِلَّا مَا جَعَلْتَهُ سَهْلًا،… | Sahih Ibn Hibban 974 |
| 19 | [`audio/duas/19-quranic-dua-for-righteous-family.mp3`](audio/duas/19-quranic-dua-for-righteous-family.mp3) | Quranic Dua for Righteous Family | رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّاتِن… | Quran 25:74 |

</details>

<details>
<summary>40 Rabbana from the Quran — 40 tracks</summary>

Folder: [`audio/duas/rabbana/`](audio/duas/rabbana/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/duas/rabbana/01-accept-our-worship.mp3`](audio/duas/rabbana/01-accept-our-worship.mp3) | Our Lord, accept this from us | وَإِذْ يَرْفَعُ إِبْرَٰهِۦمُ ٱلْقَوَاعِدَ مِنَ ٱلْبَ… | Quran 2:127 |
| 2 | [`audio/duas/rabbana/02-make-us-muslims.mp3`](audio/duas/rabbana/02-make-us-muslims.mp3) | Make us Muslims devoted to You | رَبَّنَا وَٱجْعَلْنَا مُسْلِمَيْنِ لَكَ وَمِن ذُرِّي… | Quran 2:128 |
| 3 | [`audio/duas/rabbana/03-good-in-both-worlds.mp3`](audio/duas/rabbana/03-good-in-both-worlds.mp3) | Good in this world and the Hereafter | وَمِنْهُم مَّن يَقُولُ رَبَّنَآ ءَاتِنَا فِى ٱلدُّن… | Quran 2:201 |
| 4 | [`audio/duas/rabbana/04-pour-patience-upon-us.mp3`](audio/duas/rabbana/04-pour-patience-upon-us.mp3) | Pour patience upon us | وَلَمَّا بَرَزُوا۟ لِجَالُوتَ وَجُنُودِهِۦ قَالُوا۟… | Quran 2:250 |
| 5 | [`audio/duas/rabbana/05-do-not-hold-us-accountable.mp3`](audio/duas/rabbana/05-do-not-hold-us-accountable.mp3) | Do not hold us accountable if we forget | ءَامَنَ ٱلرَّسُولُ بِمَآ أُنزِلَ إِلَيْهِ مِن رَّبّ… | Quran 2:285 |
| 6 | [`audio/duas/rabbana/06-do-not-burden-us.mp3`](audio/duas/rabbana/06-do-not-burden-us.mp3) | Do not burden us beyond our capacity | لَا يُكَلِّفُ ٱللَّهُ نَفْسًا إِلَّا وُسْعَهَا ۚ لَه… | Quran 2:286 |
| 7 | [`audio/duas/rabbana/07-do-not-deviate-our-hearts.mp3`](audio/duas/rabbana/07-do-not-deviate-our-hearts.mp3) | Do not let our hearts deviate | رَبَّنَا لَا تُزِغْ قُلُوبَنَا بَعْدَ إِذْ هَدَيْتَن… | Quran 3:8 |
| 8 | [`audio/duas/rabbana/08-forgive-our-sins.mp3`](audio/duas/rabbana/08-forgive-our-sins.mp3) | We have believed, so forgive us | ٱلَّذِينَ يَقُولُونَ رَبَّنَآ إِنَّنَآ ءَامَنَّا ف… | Quran 3:16 |
| 9 | [`audio/duas/rabbana/09-we-believe-in-what-you-revealed.mp3`](audio/duas/rabbana/09-we-believe-in-what-you-revealed.mp3) | We believe in what You revealed | رَبَّنَآ ءَامَنَّا بِمَآ أَنزَلْتَ وَٱتَّبَعْنَا ٱ… | Quran 3:53 |
| 10 | [`audio/duas/rabbana/10-forgive-our-excesses.mp3`](audio/duas/rabbana/10-forgive-our-excesses.mp3) | Forgive our sins and excesses | وَمَا كَانَ قَوْلَهُمْ إِلَّآ أَن قَالُوا۟ رَبَّنَا… | Quran 3:147 |
| 11 | [`audio/duas/rabbana/11-not-created-in-vain.mp3`](audio/duas/rabbana/11-not-created-in-vain.mp3) | You did not create this in vain | ٱلَّذِينَ يَذْكُرُونَ ٱللَّهَ قِيَٰمًۭا وَقُعُودًۭا… | Quran 3:191 |
| 12 | [`audio/duas/rabbana/12-we-heard-the-caller.mp3`](audio/duas/rabbana/12-we-heard-the-caller.mp3) | We heard a caller calling to faith | رَّبَّنَآ إِنَّنَا سَمِعْنَا مُنَادِيًۭا يُنَادِى ل… | Quran 3:193 |
| 13 | [`audio/duas/rabbana/13-grant-what-you-promised.mp3`](audio/duas/rabbana/13-grant-what-you-promised.mp3) | Grant us what You promised | رَبَّنَا وَءَاتِنَا مَا وَعَدتَّنَا عَلَىٰ رُسُلِكَ… | Quran 3:194 |
| 14 | [`audio/duas/rabbana/14-save-us-from-oppression.mp3`](audio/duas/rabbana/14-save-us-from-oppression.mp3) | Save us from the oppressive town | وَمَا لَكُمْ لَا تُقَٰتِلُونَ فِى سَبِيلِ ٱللَّهِ وَ… | Quran 4:75 |
| 15 | [`audio/duas/rabbana/15-write-us-among-witnesses.mp3`](audio/duas/rabbana/15-write-us-among-witnesses.mp3) | Write us among the witnesses | وَإِذَا سَمِعُوا۟ مَآ أُنزِلَ إِلَى ٱلرَّسُولِ تَرَ… | Quran 5:83 |
| 16 | [`audio/duas/rabbana/16-send-down-a-table.mp3`](audio/duas/rabbana/16-send-down-a-table.mp3) | Send down a table from heaven | قَالَ عِيسَى ٱبْنُ مَرْيَمَ ٱللَّهُمَّ رَبَّنَآ أَن… | Quran 5:114 |
| 17 | [`audio/duas/rabbana/17-we-wronged-ourselves.mp3`](audio/duas/rabbana/17-we-wronged-ourselves.mp3) | We have wronged ourselves | قَالَا رَبَّنَا ظَلَمْنَآ أَنفُسَنَا وَإِن لَّمْ تَ… | Quran 7:23 |
| 18 | [`audio/duas/rabbana/18-not-with-the-wrongdoers.mp3`](audio/duas/rabbana/18-not-with-the-wrongdoers.mp3) | Do not place us with the wrongdoers | ۞ وَإِذَا صُرِفَتْ أَبْصَٰرُهُمْ تِلْقَآءَ أَصْحَٰب… | Quran 7:47 |
| 19 | [`audio/duas/rabbana/19-judge-between-us-with-truth.mp3`](audio/duas/rabbana/19-judge-between-us-with-truth.mp3) | Judge between us with truth | قَدِ ٱفْتَرَيْنَا عَلَى ٱللَّهِ كَذِبًا إِنْ عُدْنَا… | Quran 7:89 |
| 20 | [`audio/duas/rabbana/20-take-us-as-muslims.mp3`](audio/duas/rabbana/20-take-us-as-muslims.mp3) | Grant us patience and take us as Muslims | وَمَا تَنقِمُ مِنَّآ إِلَّآ أَنْ ءَامَنَّا بِـَٔاي… | Quran 7:126 |
| 21 | [`audio/duas/rabbana/21-forgive-me-and-my-brother.mp3`](audio/duas/rabbana/21-forgive-me-and-my-brother.mp3) | Forgive me and my brother | قَالَ رَبِّ ٱغْفِرْ لِى وَلِأَخِى وَأَدْخِلْنَا فِى… | Quran 7:151 |
| 22 | [`audio/duas/rabbana/22-not-a-trial-for-wrongdoers.mp3`](audio/duas/rabbana/22-not-a-trial-for-wrongdoers.mp3) | Do not make us a trial for wrongdoers | فَقَالُوا۟ عَلَى ٱللَّهِ تَوَكَّلْنَا رَبَّنَا لَا ت… | Quran 10:85 |
| 23 | [`audio/duas/rabbana/23-deliver-us-by-your-mercy.mp3`](audio/duas/rabbana/23-deliver-us-by-your-mercy.mp3) | Deliver us by Your mercy | وَنَجِّنَا بِرَحْمَتِكَ مِنَ ٱلْقَوْمِ ٱلْكَٰفِرِينَ | Quran 10:86 |
| 24 | [`audio/duas/rabbana/24-refuge-from-ignorant-requests.mp3`](audio/duas/rabbana/24-refuge-from-ignorant-requests.mp3) | I seek refuge from ignorant requests | قَالَ رَبِّ إِنِّىٓ أَعُوذُ بِكَ أَنْ أَسْـَٔلَكَ مَ… | Quran 11:47 |
| 25 | [`audio/duas/rabbana/25-you-gave-me-kingship.mp3`](audio/duas/rabbana/25-you-gave-me-kingship.mp3) | You have given me of kingship | ۞ رَبِّ قَدْ ءَاتَيْتَنِى مِنَ ٱلْمُلْكِ وَعَلَّمْتَ… | Quran 12:101 |
| 26 | [`audio/duas/rabbana/26-make-me-steadfast-in-prayer.mp3`](audio/duas/rabbana/26-make-me-steadfast-in-prayer.mp3) | Make me steadfast in prayer | رَبِّ ٱجْعَلْنِى مُقِيمَ ٱلصَّلَوٰةِ وَمِن ذُرِّيَّت… | Quran 14:40 |
| 27 | [`audio/duas/rabbana/27-forgive-me-and-my-parents.mp3`](audio/duas/rabbana/27-forgive-me-and-my-parents.mp3) | Forgive me and my parents | رَبَّنَا ٱغْفِرْ لِى وَلِوَٰلِدَىَّ وَلِلْمُؤْمِنِين… | Quran 14:41 |
| 28 | [`audio/duas/rabbana/28-mercy-on-my-parents.mp3`](audio/duas/rabbana/28-mercy-on-my-parents.mp3) | Have mercy on my parents | وَٱخْفِضْ لَهُمَا جَنَاحَ ٱلذُّلِّ مِنَ ٱلرَّحْمَةِ… | Quran 17:24 |
| 29 | [`audio/duas/rabbana/29-truthful-entrance-and-exit.mp3`](audio/duas/rabbana/29-truthful-entrance-and-exit.mp3) | Cause me to enter a truthful entrance | وَقُل رَّبِّ أَدْخِلْنِى مُدْخَلَ صِدْقٍۢ وَأَخْرِجْ… | Quran 17:80 |
| 30 | [`audio/duas/rabbana/30-mercy-from-yourself.mp3`](audio/duas/rabbana/30-mercy-from-yourself.mp3) | Grant us mercy from Yourself | إِذْ أَوَى ٱلْفِتْيَةُ إِلَى ٱلْكَهْفِ فَقَالُوا۟ رَ… | Quran 18:10 |
| 31 | [`audio/duas/rabbana/31-expand-my-chest.mp3`](audio/duas/rabbana/31-expand-my-chest.mp3) | Expand my chest | قَالَ رَبِّ ٱشْرَحْ لِى صَدْرِى | Quran 20:25 |
| 32 | [`audio/duas/rabbana/32-affliction-has-touched-me.mp3`](audio/duas/rabbana/32-affliction-has-touched-me.mp3) | Affliction has touched me | ۞ وَأَيُّوبَ إِذْ نَادَىٰ رَبَّهُۥٓ أَنِّى مَسَّنِىَ… | Quran 21:83 |
| 33 | [`audio/duas/rabbana/33-none-but-you-glory-be-to-you.mp3`](audio/duas/rabbana/33-none-but-you-glory-be-to-you.mp3) | There is no god but You, glory be to You | وَذَا ٱلنُّونِ إِذ ذَّهَبَ مُغَٰضِبًۭا فَظَنَّ أَن ل… | Quran 21:87 |
| 34 | [`audio/duas/rabbana/34-do-not-leave-me-alone.mp3`](audio/duas/rabbana/34-do-not-leave-me-alone.mp3) | Do not leave me alone | وَزَكَرِيَّآ إِذْ نَادَىٰ رَبَّهُۥ رَبِّ لَا تَذَرْ… | Quran 21:89 |
| 35 | [`audio/duas/rabbana/35-refuge-from-devils-whispers.mp3`](audio/duas/rabbana/35-refuge-from-devils-whispers.mp3) | I seek refuge from the whispers of devils | وَقُل رَّبِّ أَعُوذُ بِكَ مِنْ هَمَزَٰتِ ٱلشَّيَٰطِي… | Quran 23:97 |
| 36 | [`audio/duas/rabbana/36-we-believe-forgive-and-mercy.mp3`](audio/duas/rabbana/36-we-believe-forgive-and-mercy.mp3) | We believe, so forgive and have mercy | إِنَّهُۥ كَانَ فَرِيقٌۭ مِّنْ عِبَادِى يَقُولُونَ رَ… | Quran 23:109 |
| 37 | [`audio/duas/rabbana/37-best-of-the-merciful.mp3`](audio/duas/rabbana/37-best-of-the-merciful.mp3) | Forgive and have mercy, best of the merciful | وَقُل رَّبِّ ٱغْفِرْ وَٱرْحَمْ وَأَنتَ خَيْرُ ٱلرَّٰ… | Quran 23:118 |
| 38 | [`audio/duas/rabbana/38-avert-the-torment-of-hell.mp3`](audio/duas/rabbana/38-avert-the-torment-of-hell.mp3) | Avert from us the torment of Hell | وَٱلَّذِينَ يَقُولُونَ رَبَّنَا ٱصْرِفْ عَنَّا عَذَا… | Quran 25:65 |
| 39 | [`audio/duas/rabbana/39-comfort-in-spouses-and-children.mp3`](audio/duas/rabbana/39-comfort-in-spouses-and-children.mp3) | Grant us comfort in our spouses and children | وَٱلَّذِينَ يَقُولُونَ رَبَّنَا هَبْ لَنَا مِنْ أَزْ… | Quran 25:74 |
| 40 | [`audio/duas/rabbana/40-grant-me-wisdom.mp3`](audio/duas/rabbana/40-grant-me-wisdom.mp3) | Grant me wisdom and join me with the righteous | رَبِّ هَبْ لِى حُكْمًۭا وَأَلْحِقْنِى بِٱلصَّٰلِحِين… | Quran 26:83 |

</details>

### [Authentic Hadiths](audio/hadith/) ([`audio/hadith/`](audio/hadith/) — 147 Tracks)

<details>
<summary>Authentic Hadiths — 65 tracks</summary>

Folder: [`audio/hadith/`](audio/hadith/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/hadith/01-whoever-sends-blessings-upon-me-once-allah.mp3`](audio/hadith/01-whoever-sends-blessings-upon-me-once-allah.mp3) | Whoever sends blessings upon me once, Allah sends blessings upon him ten | مَنْ صَلَّى عَلَيَّ وَاحِدَةً صَلَّى اللَّهُ عَلَيْه… | Sahih Muslim 408 |
| 2 | [`audio/hadith/02-actions-are-judged-only-by-intentions-and.mp3`](audio/hadith/02-actions-are-judged-only-by-intentions-and.mp3) | Actions are judged only by intentions, and every person shall have only | إِنَّمَا الأَعْمَالُ بِالنِّيَّاتِ، وَإِنَّمَا لِكُل… | Sahih Bukhari 1 · Muslim 1907 |
| 3 | [`audio/hadith/03-none-of-you-truly-believes-until-i-am-more.mp3`](audio/hadith/03-none-of-you-truly-believes-until-i-am-more.mp3) | None of you truly believes until I am more beloved to him than his fathe | لاَ يُؤْمِنُ أَحَدُكُمْ حَتَّى أَكُونَ أَحَبَّ إِلَي… | Sahih Bukhari 15 · Muslim 44 |
| 4 | [`audio/hadith/04-the-merciful-are-shown-mercy-by-the-most.mp3`](audio/hadith/04-the-merciful-are-shown-mercy-by-the-most.mp3) | The merciful are shown mercy by the Most Merciful | الرَّاحِمُونَ يَرْحَمُهُمُ الرَّحْمَنُ، ارْحَمُوا مَ… | Jami' at-Tirmidhi 1924 |
| 5 | [`audio/hadith/05-indeed-i-was-sent-solely-to-perfect-noble.mp3`](audio/hadith/05-indeed-i-was-sent-solely-to-perfect-noble.mp3) | Indeed, I was sent solely to perfect noble moral character | إِنَّمَا بُعِثْتُ لِأُتَمِّمَ صَالِحَ الْأَخْلَاقِ | Musnad Ahmad 8952 · Al-Adab al-Mufrad 273 |
| 6 | [`audio/hadith/06-the-best-of-you-are-those-who-are-best-to.mp3`](audio/hadith/06-the-best-of-you-are-those-who-are-best-to.mp3) | The best of you are those who are best to their families, and I am the b | خَيْرُكُمْ خَيْرُكُمْ لِأَهْلِهِ، وَأَنَا خَيْرُكُمْ… | Jami' at-Tirmidhi 3895 |
| 7 | [`audio/hadith/07-the-best-among-you-are-those-who-learn-the.mp3`](audio/hadith/07-the-best-among-you-are-those-who-learn-the.mp3) | The best among you are those who learn the Quran and teach it | خَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ | Sahih Bukhari 5027 |
| 8 | [`audio/hadith/08-the-closest-of-people-to-me-on-the-day-of.mp3`](audio/hadith/08-the-closest-of-people-to-me-on-the-day-of.mp3) | The closest of people to me on the Day of Resurrection will be those who | أَوْلَى النَّاسِ بِي يَوْمَ الْقِيَامَةِ أَكْثَرُهُم… | Jami' at-Tirmidhi 484 |
| 9 | [`audio/hadith/09-two-words-are-light-on-the-tongue-heavy-on.mp3`](audio/hadith/09-two-words-are-light-on-the-tongue-heavy-on.mp3) | Two words are light on the tongue, heavy on the Scale, and beloved to th | كَلِمَتَانِ خَفِيفَتَانِ عَلَى اللِّسَانِ، ثَقِيلَتَ… | Sahih Bukhari 6406 · Muslim 2694 |
| 10 | [`audio/hadith/10-a-true-muslim-is-one-from-whose-tongue-and.mp3`](audio/hadith/10-a-true-muslim-is-one-from-whose-tongue-and.mp3) | A true Muslim is one from whose tongue and hand others are safe | الْمُسْلِمُ مَنْ سَلِمَ الْمُسْلِمُونَ مِنْ لِسَانِه… | Sahih Bukhari 10 · Muslim 40 |
| 11 | [`audio/hadith/11-none-of-you-truly-believes-until-he-loves-for.mp3`](audio/hadith/11-none-of-you-truly-believes-until-he-loves-for.mp3) | None of you truly believes until he loves for his brother what he loves | لاَ يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لأَخِيهِ مَا… | Sahih Bukhari 13 · Muslim 45 |
| 12 | [`audio/hadith/12-your-smile-in-the-face-of-your-brother-is-an.mp3`](audio/hadith/12-your-smile-in-the-face-of-your-brother-is-an.mp3) | Your smile in the face of your brother is an act of charity | تَبَسُّمُكَ فِي وَجْهِ أَخِيكَ لَكَ صَدَقَةٌ | Jami' at-Tirmidhi 1956 |
| 13 | [`audio/hadith/13-be-in-this-world-as-if-you-were-a-stranger-or.mp3`](audio/hadith/13-be-in-this-world-as-if-you-were-a-stranger-or.mp3) | Be in this world as if you were a stranger or a traveler passing along a | كُنْ فِي الدُّنْيَا كَأَنَّكَ غَرِيبٌ أَوْ عَابِرُ س… | Sahih Bukhari 6416 |
| 14 | [`audio/hadith/14-whoever-treads-a-path-seeking-knowledge-allah.mp3`](audio/hadith/14-whoever-treads-a-path-seeking-knowledge-allah.mp3) | Whoever treads a path seeking knowledge, Allah makes easy for him a path | مَنْ سَلَكَ طَرِيقًا يَلْتَمِسُ فِيهِ عِلْمًا سَهَّل… | Sahih Muslim 2699 |
| 15 | [`audio/hadith/15-whoever-relieves-a-believers-distress-in-this.mp3`](audio/hadith/15-whoever-relieves-a-believers-distress-in-this.mp3) | Whoever relieves a believer's distress in this world, Allah will relieve | مَنْ نَفَّسَ عَنْ مُؤْمِنٍ كُرْبَةً مِنْ كُرَبِ الدُ… | Sahih Muslim 2699 |
| 16 | [`audio/hadith/16-the-strong-person-is-not-the-one-who.mp3`](audio/hadith/16-the-strong-person-is-not-the-one-who.mp3) | The strong person is not the one who overcomes others in wrestling | لَيْسَ الشَّدِيدُ بِالصُّرَعَةِ، إِنَّمَا الشَّدِيدُ… | Sahih Bukhari 6114 · Muslim 2609 |
| 17 | [`audio/hadith/17-the-most-beloved-deeds-to-allah-are-those.mp3`](audio/hadith/17-the-most-beloved-deeds-to-allah-are-those.mp3) | The most beloved deeds to Allah are those done consistently, even if sma | أَحَبُّ الأَعْمَالِ إِلَى اللَّهِ أَدْوَمُهَا وَإِنْ… | Sahih Bukhari 6464 · Muslim 782 |
| 18 | [`audio/hadith/18-charity-never-decreases-wealth-and-allah-only.mp3`](audio/hadith/18-charity-never-decreases-wealth-and-allah-only.mp3) | Charity never decreases wealth, and Allah only increases a servant in ho | مَا نَقَصَتْ صَدَقَةٌ مِنْ مَالٍ، وَمَا زَادَ اللَّه… | Sahih Muslim 2588 |
| 19 | [`audio/hadith/19-wondrous-is-the-affair-of-the-believer-for.mp3`](audio/hadith/19-wondrous-is-the-affair-of-the-believer-for.mp3) | Wondrous is the affair of the believer, for all his affairs are good: if | عَجَبًا لِأَمْرِ الْمُؤْمِنِ، إِنَّ أَمْرَهُ كُلَّهُ… | Sahih Muslim 2999 |
| 20 | [`audio/hadith/20-the-true-miser-is-the-one-in-whose-presence-i.mp3`](audio/hadith/20-the-true-miser-is-the-one-in-whose-presence-i.mp3) | The true miser is the one in whose presence I am mentioned and he does n | الْبَخِيلُ الَّذِي مَنْ ذُكِرْتُ عِنْدَهُ فَلَمْ يُص… | Jami' at-Tirmidhi 3546 |
| 21 | [`audio/hadith/21-supplication-dua-is-the-very-essence-of.mp3`](audio/hadith/21-supplication-dua-is-the-very-essence-of.mp3) | Supplication (Dua) is the very essence of worship | الدُّعَاءُ هُوَ الْعِبَادَةُ | Sunan Abi Dawud 1479 · Tirmidhi 2969 |
| 22 | [`audio/hadith/22-a-good-kind-word-is-charity.mp3`](audio/hadith/22-a-good-kind-word-is-charity.mp3) | A good, kind word is charity | الْكَلِمَةُ الطَّيِّبَةُ صَدَقَةٌ | Sahih Bukhari 2989 · Muslim 1009 |
| 23 | [`audio/hadith/23-make-things-easy-and-do-not-make-them.mp3`](audio/hadith/23-make-things-easy-and-do-not-make-them.mp3) | Make things easy and do not make them difficult | يَسِّرُوا وَلاَ تُعَسِّرُوا، وَبَشِّرُوا وَلاَ تُنَف… | Sahih Bukhari 69 · Muslim 1734 |
| 24 | [`audio/hadith/24-whomever-allah-intends-goodness-for-he-grants.mp3`](audio/hadith/24-whomever-allah-intends-goodness-for-he-grants.mp3) | Whomever Allah intends goodness for, He grants him deep understanding of | مَنْ يُرِدِ اللَّهُ بِهِ خَيْرًا يُفَقِّهْهُ فِي الد… | Sahih Bukhari 71 · Muslim 1037 |
| 25 | [`audio/hadith/25-purity-is-half-of-faith-alhamdulillah-fills.mp3`](audio/hadith/25-purity-is-half-of-faith-alhamdulillah-fills.mp3) | Purity is half of faith, Alhamdulillah fills the Scale, and SubhanAllah | الطُّهُورُ شَطْرُ الْإِيمَانِ، وَالْحَمْدُ لِلَّهِ ت… | Sahih Muslim 223 |
| 26 | [`audio/hadith/26-part-of-the-perfection-of-ones-islam-is.mp3`](audio/hadith/26-part-of-the-perfection-of-ones-islam-is.mp3) | Part of the perfection of one's Islam is leaving alone that which does n | مِنْ حُسْنِ إِسْلَامِ الْمَرْءِ تَرْكُهُ مَا لَا يَع… | Jami' at-Tirmidhi 2317 |
| 27 | [`audio/hadith/27-fear-allah-wherever-you-are-follow-a-bad-deed.mp3`](audio/hadith/27-fear-allah-wherever-you-are-follow-a-bad-deed.mp3) | Fear Allah wherever you are, follow a bad deed with a good deed to erase | اتَّقِ اللَّهَ حَيْثُمَا كُنْتَ، وَأَتْبِعِ السَّيِّ… | Jami' at-Tirmidhi 1987 |
| 28 | [`audio/hadith/28-do-not-envy-one-another-do-not-hate-one.mp3`](audio/hadith/28-do-not-envy-one-another-do-not-hate-one.mp3) | Do not envy one another, do not hate one another, do not turn away from | لَا تَحَاسَدُوا، وَلَا تَبَاغَضُوا، وَلَا تَدَابَرُو… | Sahih Muslim 2564 |
| 29 | [`audio/hadith/29-allah-will-not-show-mercy-to-one-who-does-not.mp3`](audio/hadith/29-allah-will-not-show-mercy-to-one-who-does-not.mp3) | Allah will not show mercy to one who does not show mercy to people | لَا يَرْحَمُ اللَّهُ مَنْ لَا يَرْحَمُ النَّاسَ | Sahih Bukhari 7376 · Muslim 2319 |
| 30 | [`audio/hadith/30-indeed-allah-does-not-look-at-your.mp3`](audio/hadith/30-indeed-allah-does-not-look-at-your.mp3) | Indeed, Allah does not look at your appearances or wealth, but He looks | إِنَّ اللَّهَ لَا يَنْظُرُ إِلَى صُوَرِكُمْ وَأَمْوَ… | Sahih Muslim 2564 |
| 31 | [`audio/hadith/31-indeed-among-the-best-of-your-days-is-friday.mp3`](audio/hadith/31-indeed-among-the-best-of-your-days-is-friday.mp3) | Indeed, among the best of your days is Friday | إِنَّ مِنْ أَفْضَلِ أَيَّامِكُمْ يَوْمَ الْجُمُعَةِ،… | Sunan Abi Dawud 1047 |
| 32 | [`audio/hadith/32-seeking-knowledge-is-an-obligation-upon-every.mp3`](audio/hadith/32-seeking-knowledge-is-an-obligation-upon-every.mp3) | Seeking knowledge is an obligation upon every Muslim | طَلَبُ الْعِلْمِ فَرِيضَةٌ عَلَى كُلِّ مُسْلِمٍ | Sunan Ibn Majah 224 |
| 33 | [`audio/hadith/33-the-closest-a-servant-comes-to-his-lord-is.mp3`](audio/hadith/33-the-closest-a-servant-comes-to-his-lord-is.mp3) | The closest a servant comes to his Lord is while prostrating, so increas | أَقْرَبُ مَا يَكُونُ الْعَبْدُ مِنْ رَبِّهِ وَهُوَ س… | Sahih Muslim 482 |
| 34 | [`audio/hadith/34-modesty-haya-is-a-branch-of-faith.mp3`](audio/hadith/34-modesty-haya-is-a-branch-of-faith.mp3) | Modesty (Haya) is a branch of faith | الْحَيَاءُ شُعْبَةٌ مِنَ الْإِيمَانِ | Sahih Bukhari 9 · Muslim 35 |
| 35 | [`audio/hadith/35-the-best-of-people-are-those-who-are-most.mp3`](audio/hadith/35-the-best-of-people-are-those-who-are-most.mp3) | The best of people are those who are most beneficial to people | خَيْرُ النَّاسِ أَنْفَعُهُمْ لِلنَّاسِ | Al-Mu'jam al-Awsat 5787 |
| 36 | [`audio/hadith/36-say-i-believe-in-allah-and-then-remain.mp3`](audio/hadith/36-say-i-believe-in-allah-and-then-remain.mp3) | Say: I believe in Allah, and then remain steadfast | قُلْ آمَنْتُ بِاللَّهِ ثُمَّ اسْتَقِمْ | Sahih Muslim 38 |
| 37 | [`audio/hadith/37-whoever-fasts-ramadan-out-of-faith-and.mp3`](audio/hadith/37-whoever-fasts-ramadan-out-of-faith-and.mp3) | Whoever fasts Ramadan out of faith and seeking reward, his previous sins | مَنْ صَامَ رَمَضَانَ إِيمَانًا وَاحْتِسَابًا غُفِرَ… | Sahih Bukhari 38 · Muslim 760 |
| 38 | [`audio/hadith/38-whoever-believes-in-allah-and-the-last-day.mp3`](audio/hadith/38-whoever-believes-in-allah-and-the-last-day.mp3) | Whoever believes in Allah and the Last Day should speak good or remain s | مَنْ كَانَ يُؤْمِنُ بِاللَّهِ وَالْيَوْمِ الْآخِرِ ف… | Sahih Bukhari 6018 · Muslim 47 |
| 39 | [`audio/hadith/39-no-muslim-plants-a-tree-or-sows-a-seed-from.mp3`](audio/hadith/39-no-muslim-plants-a-tree-or-sows-a-seed-from.mp3) | No Muslim plants a tree or sows a seed from which a bird, human, or anim | مَا مِنْ مُسْلِمٍ يَغْرِسُ غَرْسًا أَوْ يَزْرَعُ زَر… | Sahih Bukhari 2320 · Muslim 1553 |
| 40 | [`audio/hadith/40-indeed-allah-has-angels-who-travel-throughout.mp3`](audio/hadith/40-indeed-allah-has-angels-who-travel-throughout.mp3) | Indeed, Allah has angels who travel throughout the earth conveying to me | إِنَّ لِلَّهِ مَلَائِكَةً سَيَّاحِينَ فِي الْأَرْضِ… | Sunan an-Nasa'i 1282 |
| 41 | [`audio/hadith/41-a-man-asked-the-messenger-of-allah-who-is.mp3`](audio/hadith/41-a-man-asked-the-messenger-of-allah-who-is.mp3) | A man asked the Messenger of Allah ﷺ: "Who is most deserving of my good | جَاءَ رَجُلٌ إِلَى رَسُولِ اللَّهِ ﷺ فَقَالَ: مَنْ أ… | Sahih Bukhari 5971 · Muslim 2548 |
| 42 | [`audio/hadith/42-the-pleasure-of-the-lord-lies-in-the-pleasure.mp3`](audio/hadith/42-the-pleasure-of-the-lord-lies-in-the-pleasure.mp3) | The pleasure of the Lord lies in the pleasure of the parent, and the dis | رِضَا الرَّبِّ فِي رِضَا الْوَالِدِ، وَسَخَطُ الرَّب… | Jami' at-Tirmidhi 1899 |
| 43 | [`audio/hadith/43-whoever-wishes-for-his-provision-to-be.mp3`](audio/hadith/43-whoever-wishes-for-his-provision-to-be.mp3) | Whoever wishes for his provision to be expanded and his lifespan blessed | مَنْ أَحَبَّ أَنْ يُبْسَطَ لَهُ فِي رِزْقِهِ، وَيُنْ… | Sahih Bukhari 5986 · Muslim 2557 |
| 44 | [`audio/hadith/44-islam-is-built-upon-five-pillars-testifying.mp3`](audio/hadith/44-islam-is-built-upon-five-pillars-testifying.mp3) | Islam is built upon five pillars: testifying that none has the right to | بُنِيَ الإِسْلاَمُ عَلَى خَمْسٍ: شَهَادَةِ أَنْ لاَ… | Sahih Bukhari 8 · Muslim 16 |
| 45 | [`audio/hadith/45-the-religion-is-sincerity-and-sincere-well.mp3`](audio/hadith/45-the-religion-is-sincerity-and-sincere-well.mp3) | The religion is sincerity and sincere well-wishing—to Allah, His Book, H | الدِّينُ النَّصِيحَةُ، قُلْنَا: لِمَنْ؟ قَالَ: لِلَّ… | Sahih Muslim 55 |
| 46 | [`audio/hadith/46-truly-in-the-body-there-is-a-morsel-of-flesh.mp3`](audio/hadith/46-truly-in-the-body-there-is-a-morsel-of-flesh.mp3) | Truly, in the body there is a morsel of flesh | أَلَا وَإِنَّ فِي الْجَسَدِ مُضْغَةً، إِذَا صَلَحَتْ… | Sahih Bukhari 52 · Muslim 1599 |
| 47 | [`audio/hadith/47-be-mindful-of-allah-and-he-will-protect-you.mp3`](audio/hadith/47-be-mindful-of-allah-and-he-will-protect-you.mp3) | Be mindful of Allah and He will protect you | احْفَظِ اللَّهَ يَحْفَظْكَ، احْفَظِ اللَّهَ تَجِدْهُ… | Jami' at-Tirmidhi 2516 |
| 48 | [`audio/hadith/48-by-allah-i-seek-allahs-forgiveness-and-turn.mp3`](audio/hadith/48-by-allah-i-seek-allahs-forgiveness-and-turn.mp3) | By Allah, I seek Allah's forgiveness and turn to Him in repentance more | وَاللَّهِ إِنِّي لَأَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِ… | Sahih Bukhari 6307 |
| 49 | [`audio/hadith/49-every-child-of-adam-makes-mistakes-and-the.mp3`](audio/hadith/49-every-child-of-adam-makes-mistakes-and-the.mp3) | Every child of Adam makes mistakes, and the best of those who err are th | كُلُّ ابْنِ آدَمَ خَطَّاءٌ، وَخَيْرُ الْخَطَّائِينَ… | Jami' at-Tirmidhi 2499 · Ibn Majah 4251 |
| 50 | [`audio/hadith/50-indeed-allah-extends-his-mercy-by-night-so.mp3`](audio/hadith/50-indeed-allah-extends-his-mercy-by-night-so.mp3) | Indeed, Allah extends His mercy by night so the sinner of the day may re | إِنَّ اللَّهَ عَزَّ وَجَلَّ يَبْسُطُ يَدَهُ بِاللَّي… | Sahih Muslim 2759 |
| 51 | [`audio/hadith/51-hadith-qudsi-i-am-as-my-servant-thinks-of-me.mp3`](audio/hadith/51-hadith-qudsi-i-am-as-my-servant-thinks-of-me.mp3) | (Hadith Qudsi) I am as My servant thinks of Me, and I am with him whenev | أَنَا عِنْدَ ظَنِّ عَبْدِي بِي، وَأَنَا مَعَهُ إِذَا… | Sahih Bukhari 7405 · Muslim 2675 |
| 52 | [`audio/hadith/52-the-five-daily-prayers-from-one-friday-to-the.mp3`](audio/hadith/52-the-five-daily-prayers-from-one-friday-to-the.mp3) | The five daily prayers, from one Friday to the next, and from one Ramada | الصَّلَوَاتُ الْخَمْسُ، وَالْجُمُعَةُ إِلَى الْجُمُع… | Sahih Muslim 233 |
| 53 | [`audio/hadith/53-recite-the-quran-for-on-the-day-of.mp3`](audio/hadith/53-recite-the-quran-for-on-the-day-of.mp3) | Recite the Quran, for on the Day of Resurrection it will come as an inte | اقْرَءُوا الْقُرْآنَ فَإِنَّهُ يَأْتِي يَوْمَ الْقِي… | Sahih Muslim 804 |
| 54 | [`audio/hadith/54-when-a-person-dies-their-deeds-end-except-for.mp3`](audio/hadith/54-when-a-person-dies-their-deeds-end-except-for.mp3) | When a person dies, their deeds end except for three: ongoing charity (S | إِذَا مَاتَ الإِنْسَانُ انْقَطَعَ عَمَلُهُ إِلَّا مِ… | Sahih Muslim 1631 |
| 55 | [`audio/hadith/55-adhere-to-truthfulness-for-truthfulness-leads.mp3`](audio/hadith/55-adhere-to-truthfulness-for-truthfulness-leads.mp3) | Adhere to truthfulness, for truthfulness leads to righteousness, and rig | عَلَيْكُمْ بِالصِّدْقِ، فَإِنَّ الصِّدْقَ يَهْدِي إِ… | Sahih Bukhari 6094 · Muslim 2607 |
| 56 | [`audio/hadith/56-nothing-will-be-heavier-on-the-believers.mp3`](audio/hadith/56-nothing-will-be-heavier-on-the-believers.mp3) | Nothing will be heavier on the believer's Scale on the Day of Resurrecti | مَا شَيْءٌ أَثْقَلُ فِي مِيزَانِ الْمُؤْمِنِ يَوْمَ… | Jami' at-Tirmidhi 2002 |
| 57 | [`audio/hadith/57-indeed-gentleness-is-not-found-in-anything.mp3`](audio/hadith/57-indeed-gentleness-is-not-found-in-anything.mp3) | Indeed, gentleness is not found in anything except that it adorns it, an | إِنَّ الرِّفْقَ لَا يَكُونُ فِي شَيْءٍ إِلَّا زَانَه… | Sahih Muslim 2594 |
| 58 | [`audio/hadith/58-the-parable-of-the-believers-in-their-mutual.mp3`](audio/hadith/58-the-parable-of-the-believers-in-their-mutual.mp3) | The parable of the believers in their mutual affection, mercy, and compa | مَثَلُ الْمُؤْمِنِينَ فِي تَوَادِّهِمْ وَتَرَاحُمِهِ… | Sahih Bukhari 6011 · Muslim 2586 |
| 59 | [`audio/hadith/59-i-and-the-one-who-cares-for-an-orphan-will-be.mp3`](audio/hadith/59-i-and-the-one-who-cares-for-an-orphan-will-be.mp3) | I and the one who cares for an orphan will be together in Paradise like | أَنَا وَكَافِلُ الْيَتِيمِ فِي الْجَنَّةِ هَكَذَا، و… | Sahih Bukhari 5304 |
| 60 | [`audio/hadith/60-there-should-be-neither-harming-nor.mp3`](audio/hadith/60-there-should-be-neither-harming-nor.mp3) | There should be neither harming nor reciprocating harm | لَا ضَرَرَ وَلَا ضِرَارَ | Sunan Ibn Majah 2340 · Muwatta Malik |
| 61 | [`audio/hadith/61-convey-from-me-even-if-it-is-just-a-single.mp3`](audio/hadith/61-convey-from-me-even-if-it-is-just-a-single.mp3) | Convey from me, even if it is just a single verse | بَلِّغُوا عَنِّي وَلَوْ آيَةً | Sahih Bukhari 3461 |
| 62 | [`audio/hadith/62-true-richness-is-not-having-many-possessions.mp3`](audio/hadith/62-true-richness-is-not-having-many-possessions.mp3) | True richness is not having many possessions, but true richness is conte | لَيْسَ الْغِنَى عَنْ كَثْرَةِ الْعَرَضِ، وَلَكِنَّ ا… | Sahih Bukhari 6446 · Muslim 1051 |
| 63 | [`audio/hadith/63-every-single-one-of-you-is-a-shepherd-and.mp3`](audio/hadith/63-every-single-one-of-you-is-a-shepherd-and.mp3) | Every single one of you is a shepherd, and every single one of you is re | كُلُّكُمْ رَاعٍ وَكُلُّكُمْ مَسْئُولٌ عَنْ رَعِيَّتِ… | Sahih Bukhari 893 · Muslim 1829 |
| 64 | [`audio/hadith/64-whoever-says-subhanallahi-wa-bihamdihi-one.mp3`](audio/hadith/64-whoever-says-subhanallahi-wa-bihamdihi-one.mp3) | Whoever says "SubhanAllahi wa bihamdihi" one hundred times in a day will | مَنْ قَالَ سُبْحَانَ اللَّهِ وَبِحَمْدِهِ فِي يَوْمٍ… | Sahih Bukhari 6405 · Muslim 2691 |
| 65 | [`audio/hadith/65-ubayy-ibn-kab-ra-asked-shall-i-devote-all-of.mp3`](audio/hadith/65-ubayy-ibn-kab-ra-asked-shall-i-devote-all-of.mp3) | Ubayy ibn Ka'b (RA) asked: "Shall I devote all of my supplication time t | قَالَ أُبَيٌّ: أَجْعَلُ لَكَ صَلَاتِي كُلَّهَا؟ قَال… | Jami' at-Tirmidhi 2457 |

</details>

<details>
<summary>40 Hadith of An-Nawawi — 42 tracks</summary>

Folder: [`audio/hadith/nawawi/`](audio/hadith/nawawi/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/hadith/nawawi/01-actions-are-judged-by-intentions.mp3`](audio/hadith/nawawi/01-actions-are-judged-by-intentions.mp3) | Actions are judged by intentions | إنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ، وَإِنَّمَا لِكُل… | Forty Hadith of an-Nawawi 1 |
| 2 | [`audio/hadith/nawawi/02-jibrils-hadith-on-islam-iman-and-ihsan.mp3`](audio/hadith/nawawi/02-jibrils-hadith-on-islam-iman-and-ihsan.mp3) | Jibril's hadith on Islam, Iman and Ihsan | بَيْنَمَا نَحْنُ جُلُوسٌ عِنْدَ رَسُولِ اللَّهِ صلى… | Forty Hadith of an-Nawawi 2 |
| 3 | [`audio/hadith/nawawi/03-the-five-pillars-of-islam.mp3`](audio/hadith/nawawi/03-the-five-pillars-of-islam.mp3) | The five pillars of Islam | بُنِيَ الْإِسْلَامُ عَلَى خَمْسٍ: شَهَادَةِ أَنْ لَا… | Forty Hadith of an-Nawawi 3 |
| 4 | [`audio/hadith/nawawi/04-the-decree-of-creation-before-birth.mp3`](audio/hadith/nawawi/04-the-decree-of-creation-before-birth.mp3) | The decree of creation before birth | حَدَّثَنَا رَسُولُ اللَّهِ صلى الله عليه و سلم -وَهُ… | Forty Hadith of an-Nawawi 4 |
| 5 | [`audio/hadith/nawawi/05-rejecting-religious-innovation.mp3`](audio/hadith/nawawi/05-rejecting-religious-innovation.mp3) | Rejecting religious innovation | رَسُولُ اللَّهِ صلى الله عليه و سلم مَنْ أَحْدَثَ فِ… | Forty Hadith of an-Nawawi 5 |
| 6 | [`audio/hadith/nawawi/06-the-lawful-is-clear-and-the-unlawful-is-clear.mp3`](audio/hadith/nawawi/06-the-lawful-is-clear-and-the-unlawful-is-clear.mp3) | The lawful is clear and the unlawful is clear | إنَّ الْحَلَالَ بَيِّنٌ، وَإِنَّ الْحَرَامَ بَيِّنٌ،… | Forty Hadith of an-Nawawi 6 |
| 7 | [`audio/hadith/nawawi/07-the-religion-is-sincere-advice.mp3`](audio/hadith/nawawi/07-the-religion-is-sincere-advice.mp3) | The religion is sincere advice | الدِّينُ النَّصِيحَةُ." قُلْنَا: لِمَنْ؟ قَالَ: "لِل… | Forty Hadith of an-Nawawi 7 |
| 8 | [`audio/hadith/nawawi/08-the-sanctity-of-a-muslims-blood-and-wealth.mp3`](audio/hadith/nawawi/08-the-sanctity-of-a-muslims-blood-and-wealth.mp3) | The sanctity of a Muslim's blood and wealth | أُمِرْتُ أَنْ أُقَاتِلَ النَّاسَ حَتَّى يَشْهَدُوا أ… | Forty Hadith of an-Nawawi 8 |
| 9 | [`audio/hadith/nawawi/09-avoid-what-i-have-forbidden-and-do-what-i-have-commanded.mp3`](audio/hadith/nawawi/09-avoid-what-i-have-forbidden-and-do-what-i-have-commanded.mp3) | Avoid what I have forbidden and do what I have commanded | مَا نَهَيْتُكُمْ عَنْهُ فَاجْتَنِبُوهُ، وَمَا أَمَرْ… | Forty Hadith of an-Nawawi 9 |
| 10 | [`audio/hadith/nawawi/10-allah-is-pure-and-accepts-only-what-is-pure.mp3`](audio/hadith/nawawi/10-allah-is-pure-and-accepts-only-what-is-pure.mp3) | Allah is pure and accepts only what is pure | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم "إنَّ اللَ… | Forty Hadith of an-Nawawi 10 |
| 11 | [`audio/hadith/nawawi/11-leave-what-makes-you-doubt-for-what-does-not.mp3`](audio/hadith/nawawi/11-leave-what-makes-you-doubt-for-what-does-not.mp3) | Leave what makes you doubt for what does not | حَفِظْت مِنْ رَسُولِ اللَّهِ صلى الله عليه و سلم دَع… | Forty Hadith of an-Nawawi 11 |
| 12 | [`audio/hadith/nawawi/12-abandoning-what-does-not-concern-you.mp3`](audio/hadith/nawawi/12-abandoning-what-does-not-concern-you.mp3) | Abandoning what does not concern you | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم مِنْ حُسْن… | Forty Hadith of an-Nawawi 12 |
| 13 | [`audio/hadith/nawawi/13-loving-for-your-brother-what-you-love-for-yourself.mp3`](audio/hadith/nawawi/13-loving-for-your-brother-what-you-love-for-yourself.mp3) | Loving for your brother what you love for yourself | لَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا… | Forty Hadith of an-Nawawi 13 |
| 14 | [`audio/hadith/nawawi/14-the-sanctity-of-a-muslims-life.mp3`](audio/hadith/nawawi/14-the-sanctity-of-a-muslims-life.mp3) | The sanctity of a Muslim's life | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم لَا يَحِلُ… | Forty Hadith of an-Nawawi 14 |
| 15 | [`audio/hadith/nawawi/15-whoever-believes-in-allah-and-the-last-day.mp3`](audio/hadith/nawawi/15-whoever-believes-in-allah-and-the-last-day.mp3) | Whoever believes in Allah and the Last Day | مَنْ كَانَ يُؤْمِنُ بِاَللَّهِ وَالْيَوْمِ الْآخِرِ… | Forty Hadith of an-Nawawi 15 |
| 16 | [`audio/hadith/nawawi/16-do-not-become-angry.mp3`](audio/hadith/nawawi/16-do-not-become-angry.mp3) | Do not become angry | لَا تَغْضَبْ، فَرَدَّدَ مِرَارًا، قَالَ: لَا تَغْضَب… | Forty Hadith of an-Nawawi 16 |
| 17 | [`audio/hadith/nawawi/17-allah-has-prescribed-excellence-in-all-things.mp3`](audio/hadith/nawawi/17-allah-has-prescribed-excellence-in-all-things.mp3) | Allah has prescribed excellence in all things | إنَّ اللَّهَ كَتَبَ الْإِحْسَانَ عَلَى كُلِّ شَيْءٍ،… | Forty Hadith of an-Nawawi 17 |
| 18 | [`audio/hadith/nawawi/18-fear-allah-and-treat-people-with-good-character.mp3`](audio/hadith/nawawi/18-fear-allah-and-treat-people-with-good-character.mp3) | Fear Allah and treat people with good character | اتَّقِ اللَّهَ حَيْثُمَا كُنْت، وَأَتْبِعْ السَّيِّئ… | Forty Hadith of an-Nawawi 18 |
| 19 | [`audio/hadith/nawawi/19-be-mindful-of-allah-and-he-will-protect-you.mp3`](audio/hadith/nawawi/19-be-mindful-of-allah-and-he-will-protect-you.mp3) | Be mindful of Allah and He will protect you | كُنْت خَلْفَ رَسُولِ اللَّهِ صلى الله عليه و سلم يَو… | Forty Hadith of an-Nawawi 19 |
| 20 | [`audio/hadith/nawawi/20-modesty-is-part-of-faith.mp3`](audio/hadith/nawawi/20-modesty-is-part-of-faith.mp3) | Modesty is part of faith | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم إنَّ مِمَّ… | Forty Hadith of an-Nawawi 20 |
| 21 | [`audio/hadith/nawawi/21-adhere-to-truthfulness.mp3`](audio/hadith/nawawi/21-adhere-to-truthfulness.mp3) | Adhere to truthfulness | قُلْت: يَا رَسُولَ اللَّهِ! قُلْ لِي فِي الْإِسْلَام… | Forty Hadith of an-Nawawi 21 |
| 22 | [`audio/hadith/nawawi/22-whoever-believes-in-allah-and-the-last-day-should-honor-his-.mp3`](audio/hadith/nawawi/22-whoever-believes-in-allah-and-the-last-day-should-honor-his-.mp3) | Whoever believes in Allah and the Last Day should honor his guest | أَرَأَيْت إذَا صَلَّيْت الْمَكْتُوبَاتِ، وَصُمْت رَم… | Forty Hadith of an-Nawawi 22 |
| 23 | [`audio/hadith/nawawi/23-seeking-knowledge-is-a-path-to-paradise.mp3`](audio/hadith/nawawi/23-seeking-knowledge-is-a-path-to-paradise.mp3) | Seeking knowledge is a path to Paradise | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم الطَّهُورُ… | Forty Hadith of an-Nawawi 23 |
| 24 | [`audio/hadith/nawawi/24-do-not-wrong-one-another.mp3`](audio/hadith/nawawi/24-do-not-wrong-one-another.mp3) | Do not wrong one another | يَا عِبَادِي: إنِّي حَرَّمْت الظُّلْمَ عَلَى نَفْسِي… | Forty Hadith of an-Nawawi 24 |
| 25 | [`audio/hadith/nawawi/25-charity-is-due-on-every-joint-of-the-body.mp3`](audio/hadith/nawawi/25-charity-is-due-on-every-joint-of-the-body.mp3) | Charity is due on every joint of the body | أَوَلَيْسَ قَدْ جَعَلَ اللَّهُ لَكُمْ مَا تَصَّدَّقُ… | Forty Hadith of an-Nawawi 25 |
| 26 | [`audio/hadith/nawawi/26-every-act-of-kindness-is-charity.mp3`](audio/hadith/nawawi/26-every-act-of-kindness-is-charity.mp3) | Every act of kindness is charity | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم كُلُّ سُلَ… | Forty Hadith of an-Nawawi 26 |
| 27 | [`audio/hadith/nawawi/27-righteousness-is-good-character.mp3`](audio/hadith/nawawi/27-righteousness-is-good-character.mp3) | Righteousness is good character | الْبِرُّ حُسْنُ الْخُلُقِ، وَالْإِثْمُ مَا حَاكَ فِي… | Forty Hadith of an-Nawawi 27 |
| 28 | [`audio/hadith/nawawi/28-the-affair-of-the-believer-is-all-good.mp3`](audio/hadith/nawawi/28-the-affair-of-the-believer-is-all-good.mp3) | The affair of the believer is all good | وَعَظَنَا رَسُولُ اللَّهِ صلى الله عليه و سلم مَوْعِ… | Forty Hadith of an-Nawawi 28 |
| 29 | [`audio/hadith/nawawi/29-the-gate-of-paradise-and-the-deeds-that-admit-to-it.mp3`](audio/hadith/nawawi/29-the-gate-of-paradise-and-the-deeds-that-admit-to-it.mp3) | The gate of Paradise and the deeds that admit to it | قُلْت يَا رَسُولَ اللَّهِ! أَخْبِرْنِي بِعَمَلٍ يُدْ… | Forty Hadith of an-Nawawi 29 |
| 30 | [`audio/hadith/nawawi/30-allah-has-prescribed-the-limits-so-do-not-transgress-them.mp3`](audio/hadith/nawawi/30-allah-has-prescribed-the-limits-so-do-not-transgress-them.mp3) | Allah has prescribed the limits, so do not transgress them | إنَّ اللَّهَ تَعَالَى فَرَضَ فَرَائِضَ فَلَا تُضَيِّ… | Forty Hadith of an-Nawawi 30 |
| 31 | [`audio/hadith/nawawi/31-the-parable-of-the-heart-and-the-limbs.mp3`](audio/hadith/nawawi/31-the-parable-of-the-heart-and-the-limbs.mp3) | The parable of the heart and the limbs | جَاءَ رَجُلٌ إلَى النَّبِيِّ صلى الله عليه و سلم فَق… | Forty Hadith of an-Nawawi 31 |
| 32 | [`audio/hadith/nawawi/32-there-should-be-neither-harm-nor-reciprocating-harm.mp3`](audio/hadith/nawawi/32-there-should-be-neither-harm-nor-reciprocating-harm.mp3) | There should be neither harm nor reciprocating harm | لَا ضَرَرَ وَلَا ضِرَارَ" . حَدِيثٌ حَسَنٌ | Forty Hadith of an-Nawawi 32 |
| 33 | [`audio/hadith/nawawi/33-the-burden-of-proof-is-on-the-claimant.mp3`](audio/hadith/nawawi/33-the-burden-of-proof-is-on-the-claimant.mp3) | The burden of proof is on the claimant | لَوْ يُعْطَى النَّاسُ بِدَعْوَاهُمْ لَادَّعَى رِجَال… | Forty Hadith of an-Nawawi 33 |
| 34 | [`audio/hadith/nawawi/34-changing-evil-with-the-hand-tongue-or-heart.mp3`](audio/hadith/nawawi/34-changing-evil-with-the-hand-tongue-or-heart.mp3) | Changing evil with the hand, tongue or heart | مَنْ رَأَى مِنْكُمْ مُنْكَرًا فَلْيُغَيِّرْهُ بِيَدِ… | Forty Hadith of an-Nawawi 34 |
| 35 | [`audio/hadith/nawawi/35-the-rights-of-the-neighbor.mp3`](audio/hadith/nawawi/35-the-rights-of-the-neighbor.mp3) | The rights of the neighbor | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم لَا تَحَاس… | Forty Hadith of an-Nawawi 35 |
| 36 | [`audio/hadith/nawawi/36-the-believer-is-a-mirror-to-his-brother.mp3`](audio/hadith/nawawi/36-the-believer-is-a-mirror-to-his-brother.mp3) | The believer is a mirror to his brother | مَنْ نَفَّسَ عَنْ مُؤْمِنٍ كُرْبَةً مِنْ كُرَبِ الدُ… | Forty Hadith of an-Nawawi 36 |
| 37 | [`audio/hadith/nawawi/37-allah-looks-at-your-hearts-and-deeds-not-your-bodies.mp3`](audio/hadith/nawawi/37-allah-looks-at-your-hearts-and-deeds-not-your-bodies.mp3) | Allah looks at your hearts and deeds, not your bodies | إنَّ اللَّهَ كَتَبَ الْحَسَنَاتِ وَالسَّيِّئَاتِ، ثُ… | Forty Hadith of an-Nawawi 37 |
| 38 | [`audio/hadith/nawawi/38-the-most-beloved-deeds-to-allah-are-those-done-consistently.mp3`](audio/hadith/nawawi/38-the-most-beloved-deeds-to-allah-are-those-done-consistently.mp3) | The most beloved deeds to Allah are those done consistently | مَنْ عَادَى لِي وَلِيًّا فَقْد آذَنْتهُ بِالْحَرْبِ،… | Forty Hadith of an-Nawawi 38 |
| 39 | [`audio/hadith/nawawi/39-pardon-and-forgiveness.mp3`](audio/hadith/nawawi/39-pardon-and-forgiveness.mp3) | Pardon and forgiveness | إنَّ اللَّهَ تَجَاوَزَ لِي عَنْ أُمَّتِي الْخَطَأَ و… | Forty Hadith of an-Nawawi 39 |
| 40 | [`audio/hadith/nawawi/40-be-in-this-world-as-a-stranger-or-a-traveler.mp3`](audio/hadith/nawawi/40-be-in-this-world-as-a-stranger-or-a-traveler.mp3) | Be in this world as a stranger or a traveler | إذَا أَمْسَيْتَ فَلَا تَنْتَظِرْ الصَّبَاحَ، وَإِذَا… | Forty Hadith of an-Nawawi 40 |
| 41 | [`audio/hadith/nawawi/41-the-hearts-inclination-toward-what-is-lawful.mp3`](audio/hadith/nawawi/41-the-hearts-inclination-toward-what-is-lawful.mp3) | The heart's inclination toward what is lawful | قَالَ رَسُولُ اللَّهِ صلى الله عليه و سلم "لَا يُؤْم… | Forty Hadith of an-Nawawi 41 |
| 42 | [`audio/hadith/nawawi/42-allahs-mercy-and-the-believers-hope.mp3`](audio/hadith/nawawi/42-allahs-mercy-and-the-believers-hope.mp3) | Allah's mercy and the believer's hope | يَا ابْنَ آدَمَ! إِنَّكَ مَا دَعَوْتنِي وَرَجَوْتنِي… | Forty Hadith of an-Nawawi 42 |

</details>

<details>
<summary>40 Hadith Qudsi — 40 tracks</summary>

Folder: [`audio/hadith/qudsi/`](audio/hadith/qudsi/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/hadith/qudsi/01-when-allah-decreed-the-creation-he-pledged-himself-by-writin.mp3`](audio/hadith/qudsi/01-when-allah-decreed-the-creation-he-pledged-himself-by-writin.mp3) | When Allah decreed the Creation He pledged Himself by writing in His book which is laid do… | لَمَّا قَضَى اللَّهُ الْخَلْقَ، كَتَبَ فِي كِتَابِهِ… | Forty Hadith Qudsi 1 |
| 2 | [`audio/hadith/qudsi/02-the-son-of-adam-denied-me-and-he-had-no-right-to-do-so.mp3`](audio/hadith/qudsi/02-the-son-of-adam-denied-me-and-he-had-no-right-to-do-so.mp3) | The son of Adam denied Me and he had no right to do so | كَذَّبَنِي ابْنُ آدَمَ وَلَمْ يَكُنْ لَهُ ذَلِكَ، وَ… | Forty Hadith Qudsi 2 |
| 3 | [`audio/hadith/qudsi/03-we-have-been-given-rain-by-such-and-such-a-star-that-one-is-.mp3`](audio/hadith/qudsi/03-we-have-been-given-rain-by-such-and-such-a-star-that-one-is-.mp3) | We have been given rain by such-and-such a star, that one is a disbeliever in Me, a believ… | صَلَّى لَنَا رَسُولُ اللَّهِ صَلَّى اللَّهُ عَلَيْهِ… | Forty Hadith Qudsi 3 |
| 4 | [`audio/hadith/qudsi/04-sons-of-adam-inveigh-against-the-vicissitudes-of-time-and-i-.mp3`](audio/hadith/qudsi/04-sons-of-adam-inveigh-against-the-vicissitudes-of-time-and-i-.mp3) | Sons of Adam inveigh against [the vicissitudes of] Time, and I am Time, in My hand is the… | يَسُبُّ بَنُو آدَمَ الدَّهْرَ، وَأَنَا الدَّهْرُ، بِ… | Forty Hadith Qudsi 4 |
| 5 | [`audio/hadith/qudsi/05-i-am-so-self-sufficient-that-i-am-in-no-need-of-having-an-as.mp3`](audio/hadith/qudsi/05-i-am-so-self-sufficient-that-i-am-in-no-need-of-having-an-as.mp3) | I am so self-sufficient that I am in no need of having an associate | أَنَا أَغْنَى الشُّرَكَاءِ عَنْ الشِّرْكِ؛ مَنْ عَمِ… | Forty Hadith Qudsi 5 |
| 6 | [`audio/hadith/qudsi/06-i-heard-the-messenger-of-allah-say-the-first-of-people-again.mp3`](audio/hadith/qudsi/06-i-heard-the-messenger-of-allah-say-the-first-of-people-again.mp3) | I heard the Messenger of Allah (ﷺ) say: The first of people against whom judgment will be… | إِنَّ أَوَّلَ النَّاسِ يُقْضَى يَوْمَ الْقِيَامَةِ ع… | Forty Hadith Qudsi 6 |
| 7 | [`audio/hadith/qudsi/07-i-heard-the-messenger-of-allah-say-your-lord-delights-at-a-s.mp3`](audio/hadith/qudsi/07-i-heard-the-messenger-of-allah-say-your-lord-delights-at-a-s.mp3) | I heard the messenger of Allah (ﷺ) say: Your Lord delights at a shepherd who, on the peak… | يَعْجَبُ رَبُّكَ مِنْ رَاعِي غَنَمٍ، فِي رَأْسِ شَظِ… | Forty Hadith Qudsi 7 |
| 8 | [`audio/hadith/qudsi/08-my-servant-has-submitted-to-my-power.mp3`](audio/hadith/qudsi/08-my-servant-has-submitted-to-my-power.mp3) | My servant has submitted to My power | قَسَمْتُ الصَّلَاةَ بَيْنِي وَبَيْنَ عَبْدِي نِصْفَي… | Forty Hadith Qudsi 8 |
| 9 | [`audio/hadith/qudsi/09-allah-mighty-and-sublime-be-he-says-the-first-of-his-actions.mp3`](audio/hadith/qudsi/09-allah-mighty-and-sublime-be-he-says-the-first-of-his-actions.mp3) | Allah (mighty and sublime be He) says: The first of his actions for which a servant of All… | إِنَّ أَوَّلَ مَا يُحَاسَبُ بِهِ الْعَبْدُ يَوْمَ ال… | Forty Hadith Qudsi 9 |
| 10 | [`audio/hadith/qudsi/10-allah-mighty-and-sublime-be-he-says-fasting-is-mine-and-it-i.mp3`](audio/hadith/qudsi/10-allah-mighty-and-sublime-be-he-says-fasting-is-mine-and-it-i.mp3) | Allah (mighty and sublime be He) says: Fasting is Mine and it is I who give reward for it | يَقُولُ اللَّهُ عَزَّ وَجَلَّ: الصَّوْمُ لِي، وَأَنَ… | Forty Hadith Qudsi 10 |
| 11 | [`audio/hadith/qudsi/11-spend-on-charity-o-son-of-adam-and-i-shall-spend-on-you.mp3`](audio/hadith/qudsi/11-spend-on-charity-o-son-of-adam-and-i-shall-spend-on-you.mp3) | Spend (on charity), O son of Adam, and I shall spend on you | أَنْفِقْ يَا ابْنَ آدَمَ، أُنْفِقْ عَلَيْكَ | Forty Hadith Qudsi 11 |
| 12 | [`audio/hadith/qudsi/12-we-are-worthier-than-you-of-that-of-being-so-generous.mp3`](audio/hadith/qudsi/12-we-are-worthier-than-you-of-that-of-being-so-generous.mp3) | We are worthier than you of that (of being so generous) | نَحْنُ أَحَقُّ بِذَلِكَ مِنْكَ، تَجَاوَزُوا عَنْهُ | Forty Hadith Qudsi 12 |
| 13 | [`audio/hadith/qudsi/13-as-for-brigandry-it-will-be-but-a-short-time-before-a-carava.mp3`](audio/hadith/qudsi/13-as-for-brigandry-it-will-be-but-a-short-time-before-a-carava.mp3) | As for brigandry, it will be but a short time before a caravan will [be able to] go out of… | أَمَّا قَطْعُ السَّبِيلِ فَإِنَّهُ لَا يَأْتِي عَلَي… | Forty Hadith Qudsi 13 |
| 14 | [`audio/hadith/qudsi/14-and-he-says-and-to-him-too-i-have-given-forgiveness-he-who-s.mp3`](audio/hadith/qudsi/14-and-he-says-and-to-him-too-i-have-given-forgiveness-he-who-s.mp3) | And He says: And to him [too] I have given forgiveness: he who sits with such people shall… | قَدْ غَفَرْتُ لَهُمْ، وأَعْطَيْتُهُمْ مَا سَأَلُوا،… | Forty Hadith Qudsi 14 |
| 15 | [`audio/hadith/qudsi/15-i-am-as-my-servant-thinks-i-am-1.mp3`](audio/hadith/qudsi/15-i-am-as-my-servant-thinks-i-am-1.mp3) | I am as My servant thinks I am (1) | يَقُولُ اللَّهُ تَعَالَى: أَنَا عِنْدَ ظَنِّ عَبْدِي… | Forty Hadith Qudsi 15 |
| 16 | [`audio/hadith/qudsi/16-allah-has-written-down-the-good-deeds-and-the-bad-ones.mp3`](audio/hadith/qudsi/16-allah-has-written-down-the-good-deeds-and-the-bad-ones.mp3) | Allah has written down the good deeds and the bad ones | إِنَّ اللَّهَ كَتَبَ الْحَسَنَاتِ وَالسَّيِّئَاتِ، ث… | Forty Hadith Qudsi 16 |
| 17 | [`audio/hadith/qudsi/17-o-my-servants-i-have-forbidden-oppression-for-myself-and-hav.mp3`](audio/hadith/qudsi/17-o-my-servants-i-have-forbidden-oppression-for-myself-and-hav.mp3) | O My servants, I have forbidden oppression for Myself and have made it forbidden amongst y… | يَا عِبَادِي: إِنِّي حَرَّمْتُ الظُّلْمَ عَلَى نَفْس… | Forty Hadith Qudsi 17 |
| 18 | [`audio/hadith/qudsi/18-allah-mighty-and-sublime-be-he-will-say-on-the-day-of-resurr.mp3`](audio/hadith/qudsi/18-allah-mighty-and-sublime-be-he-will-say-on-the-day-of-resurr.mp3) | Allah (mighty and sublime be He) will say on the Day of Resurrection: O son of Adam, I fel… | إِنَّ اللَّهَ عَزَّ وَجَلَّ يَقُولُ يَوْمَ الْقِيَام… | Forty Hadith Qudsi 18 |
| 19 | [`audio/hadith/qudsi/19-pride-is-my-cloak-and-greatness-my-robe-and-he-who-competes-.mp3`](audio/hadith/qudsi/19-pride-is-my-cloak-and-greatness-my-robe-and-he-who-competes-.mp3) | Pride is my cloak and greatness My robe, and he who competes with Me in respect of either… | الْكِبْرِيَاءُ رِدَائِي، وَالْعَظَمَةُ إِزَارِي، فَم… | Forty Hadith Qudsi 19 |
| 20 | [`audio/hadith/qudsi/20-delay-these-two-until-they-are-reconciled-delay-these-two-un.mp3`](audio/hadith/qudsi/20-delay-these-two-until-they-are-reconciled-delay-these-two-un.mp3) | Delay these two until they are reconciled; delay these two until they are reconciled | تُفْتَحُ أَبْوَابُ الْجَنَّةِ يَوْمَ الِاثْنَيْنِ، و… | Forty Hadith Qudsi 20 |
| 21 | [`audio/hadith/qudsi/21-there-are-three-1-whose-adversary-i-shall-be-on-the-day-of-r.mp3`](audio/hadith/qudsi/21-there-are-three-1-whose-adversary-i-shall-be-on-the-day-of-r.mp3) | There are three (1) whose adversary I shall be on the Day of Resurrection: a man who has g… | ثَلَاثَةٌ أَنَا خَصْمُهُمْ يَوْمَ الْقِيَامَةِ: رَجُ… | Forty Hadith Qudsi 21 |
| 22 | [`audio/hadith/qudsi/22-he-finds-a-matter-concerning-allah-about-which-he-should-say.mp3`](audio/hadith/qudsi/22-he-finds-a-matter-concerning-allah-about-which-he-should-say.mp3) | He finds a matter concerning Allah about which he should say something, and he does not sa… | خَشْيَةُ النَّاسِ، فَيَقُولُ: فَإِيَّايَ كُنْتَ أَحَ… | Forty Hadith Qudsi 22 |
| 23 | [`audio/hadith/qudsi/23-allah-will-say-on-the-day-of-resurrection-where-are-those-wh.mp3`](audio/hadith/qudsi/23-allah-will-say-on-the-day-of-resurrection-where-are-those-wh.mp3) | Allah will say on the Day of Resurrection: Where are those who love one another through My… | إِنَّ اللَّهَ تَبَارَكَ وَتَعَالَى يَقُولُ يَوْمَ ال… | Forty Hadith Qudsi 23 |
| 24 | [`audio/hadith/qudsi/24-so-they-abhor-him-and-abhorrence-is-established-for-him-on-e.mp3`](audio/hadith/qudsi/24-so-they-abhor-him-and-abhorrence-is-established-for-him-on-e.mp3) | So they abhor him, and abhorrence is established for him on earth | إِنَّ اللَّهَ يُحِبُّ فُلَانًا فَأَحِبُّوهُ، فَيُحِب… | Forty Hadith Qudsi 24 |
| 25 | [`audio/hadith/qudsi/25-whosoever-shows-enmity-to-someone-devoted-to-me-i-shall-be-a.mp3`](audio/hadith/qudsi/25-whosoever-shows-enmity-to-someone-devoted-to-me-i-shall-be-a.mp3) | Whosoever shows enmity to someone devoted to Me, I shall be at war with him | إِنَّ اللَّهَ عَزَّ وَجَلَّ قَالَ: مَنْ عَادَى لِي و… | Forty Hadith Qudsi 25 |
| 26 | [`audio/hadith/qudsi/26-death-will-have-come-early-to-him-his-mourners-will-have-bee.mp3`](audio/hadith/qudsi/26-death-will-have-come-early-to-him-his-mourners-will-have-bee.mp3) | Death will have come early to him, his mourners will have been few, his estate scant | إِنَّ أَغْبَطَ أَوْلِيَائي عِنْدِي لَمُوْمِنُ خَفِيف… | Forty Hadith Qudsi 26 |
| 27 | [`audio/hadith/qudsi/27-o-lord-we-would-like-for-you-to-put-back-our-souls-into-our-.mp3`](audio/hadith/qudsi/27-o-lord-we-would-like-for-you-to-put-back-our-souls-into-our-.mp3) | O Lord, we would like for You to put back our souls into our bodies so that we might fight… | سَأَلْنَا ـ أَوْ سَأَلْتُ عَبْدَاللهِ (أَيْ ابْنَ مَ… | Forty Hadith Qudsi 27 |
| 28 | [`audio/hadith/qudsi/28-my-servant-has-himself-forestalled-me-i-have-forbidden-him-p.mp3`](audio/hadith/qudsi/28-my-servant-has-himself-forestalled-me-i-have-forbidden-him-p.mp3) | My servant has himself forestalled Me; I have forbidden him Paradise | بَادَرَنِي عَبْدِي بِنَفْسِهِ حَرَّمْتُ عَلَيْهِ الج… | Forty Hadith Qudsi 28 |
| 29 | [`audio/hadith/qudsi/29-allah-mighty-and-sublime-be-he-says-my-faithful-servants-rew.mp3`](audio/hadith/qudsi/29-allah-mighty-and-sublime-be-he-says-my-faithful-servants-rew.mp3) | Allah (mighty and sublime be He) says: My faithful servant's reward from Me, if I have tak… | عَنْ أبي هرَيرَةَ رَضِيَ اللهُ عَنْهُ أَنَّ رَسُولَ… | Forty Hadith Qudsi 29 |
| 30 | [`audio/hadith/qudsi/30-it-is-not-so-but-rather-it-is-that-when-the-believer-is-give.mp3`](audio/hadith/qudsi/30-it-is-not-so-but-rather-it-is-that-when-the-believer-is-give.mp3) | It is not so, but rather it is that when the believer is given news of Allah's mercy, His… | إِذا أَحَبَّ عَبْدِي لِقَائي ، أَحْبَبْتُ لِقَاءَهُ… | Forty Hadith Qudsi 30 |
| 31 | [`audio/hadith/qudsi/31-who-is-he-who-swears-by-me-that-i-will-not-forgive-so-and-so.mp3`](audio/hadith/qudsi/31-who-is-he-who-swears-by-me-that-i-will-not-forgive-so-and-so.mp3) | Who is he who swears by Me that I will not forgive So-and-so? Verily I have forgiven So-an… | واللهِ لا يَغْفِرُ اللهُ لِفُلانٍ وإِنَّ اللهَ تَعَا… | Forty Hadith Qudsi 31 |
| 32 | [`audio/hadith/qudsi/32-being-frightened-of-you-and-because-of-that-he-forgave-him.mp3`](audio/hadith/qudsi/32-being-frightened-of-you-and-because-of-that-he-forgave-him.mp3) | Being frightened of You) and because of that He forgave him | أَسْرَفَ رَجُلٌ عَلي نَفْسِهِ ، فَلَمَّا حَضَرَهُ ال… | Forty Hadith Qudsi 32 |
| 33 | [`audio/hadith/qudsi/33-my-servant-has-committed-a-sin-and-has-known-that-he-has-a-l.mp3`](audio/hadith/qudsi/33-my-servant-has-committed-a-sin-and-has-known-that-he-has-a-l.mp3) | My servant has committed a sin and has known that he has a Lord who forgives sins and puni… | أَذْنَبَ عَبْدٌ ذَنْبًا ، فَقَالَ : اللَّهُمَّ اغْفِ… | Forty Hadith Qudsi 33 |
| 34 | [`audio/hadith/qudsi/34-o-son-of-adam-so-long-as-you-call-upon-me-and-ask-of-me-i-sh.mp3`](audio/hadith/qudsi/34-o-son-of-adam-so-long-as-you-call-upon-me-and-ask-of-me-i-sh.mp3) | O son of Adam, so long as you call upon Me and ask of Me, I shall forgive you for what you… | يَا ابْنَ ادَمَ ، إِنَّكَ مَا دَعَوْتََنِي وَرَجَوْت… | Forty Hadith Qudsi 34 |
| 35 | [`audio/hadith/qudsi/35-our-lord-glorified-and-exalted-be-he-descends-each-night-to-.mp3`](audio/hadith/qudsi/35-our-lord-glorified-and-exalted-be-he-descends-each-night-to-.mp3) | Our Lord (glorified and exalted be He) descends each night to the earth's sky when there r… | عَنْ أَبي هُرَيْرَةَ رَضِيَ اللهُ عَنْهُ أَنَّ رَسُو… | Forty Hadith Qudsi 35 |
| 36 | [`audio/hadith/qudsi/36-there-is-no-god-but-allah-and-who-has-in-his-heart-goodness-.mp3`](audio/hadith/qudsi/36-there-is-no-god-but-allah-and-who-has-in-his-heart-goodness-.mp3) | There is no god but Allah and who has in his heart goodness weighing an atom | لَسْتُ هُنَاكُمْ ـ وَيَذْكُرُ ذَنْبَهُ ، فَيَسْتَحْي… | Forty Hadith Qudsi 36 |
| 37 | [`audio/hadith/qudsi/37-i-have-prepared-for-my-righteous-servants-what-no-eye-has-se.mp3`](audio/hadith/qudsi/37-i-have-prepared-for-my-righteous-servants-what-no-eye-has-se.mp3) | I have prepared for My righteous servants what no eye has seen and no ear has heard, not h… | قَالَ رَسُولَ اللهِ صَلَّى الله عَلَيْهِ وَ سَلَّمَ… | Forty Hadith Qudsi 37 |
| 38 | [`audio/hadith/qudsi/38-by-your-glory-i-am-frightened-that-no-one-will-escape-from-e.mp3`](audio/hadith/qudsi/38-by-your-glory-i-am-frightened-that-no-one-will-escape-from-e.mp3) | By Your glory, I am frightened that no one will escape from entering it | فَجَاءَهَا وَنَظَرَ إِلَيْهَا وَ إِلى مَا أَعَدَّالل… | Forty Hadith Qudsi 38 |
| 39 | [`audio/hadith/qudsi/39-in-me-are-the-weak-and-the-poor.mp3`](audio/hadith/qudsi/39-in-me-are-the-weak-and-the-poor.mp3) | In me are the weak and the poor | احْتَجَّتِ الجَنَّةُ والنَّارُ فَقَالتِ النَّارُ : ف… | Forty Hadith Qudsi 39 |
| 40 | [`audio/hadith/qudsi/40-allah-will-say-to-the-inhabitants-of-paradise-o-inhabitants-.mp3`](audio/hadith/qudsi/40-allah-will-say-to-the-inhabitants-of-paradise-o-inhabitants-.mp3) | Allah will say to the inhabitants of Paradise: O inhabitants of Paradise! They will say: O… | هَلْ رَضِيتُم ؟ فَيَقُولُونَ : وَما لَنا لَا نَرْضَى… | Forty Hadith Qudsi 40 |

</details>

### [Ruqyah & Healing](audio/ruqyah/) ([`audio/ruqyah/`](audio/ruqyah/) — 12 Tracks)

<details>
<summary>Ruqyah &amp; Healing — 12 tracks</summary>

Folder: [`audio/ruqyah/`](audio/ruqyah/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/ruqyah/01-bismillah-arkik.mp3`](audio/ruqyah/01-bismillah-arkik.mp3) | Bismillah — I recite ruqyah over you | بِسْمِ اللَّهِ أَرْقِيكَ مِنْ كُلِّ شَيْءٍ يُؤْذِيكَ… | Sahih Muslim 2186 |
| 2 | [`audio/ruqyah/02-allhumma-rabban-nas.mp3`](audio/ruqyah/02-allhumma-rabban-nas.mp3) | O Allah, Lord of mankind, remove the harm | اللَّهُمَّ رَبَّ النَّاسِ، أَذْهِبِ الْبَاسَ، اشْفِ… | Sahih Bukhari 5743 · Sahih Muslim 2191 |
| 3 | [`audio/ruqyah/03-asalu-allahal-adheem.mp3`](audio/ruqyah/03-asalu-allahal-adheem.mp3) | I ask Allah the Almighty, Lord of the Great Throne, to heal you | أَسْأَلُ اللَّهَ الْعَظِيمَ رَبَّ الْعَرْشِ الْعَظِي… | Sunan Abi Dawud 3106 · Tirmidhi 2083 |
| 4 | [`audio/ruqyah/04-aoudhu-bikalimatillah.mp3`](audio/ruqyah/04-aoudhu-bikalimatillah.mp3) | I seek refuge in the perfect words of Allah | أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ… | Sahih Muslim 2709 |
| 5 | [`audio/ruqyah/05-bismillahilladhi-la-yadurru.mp3`](audio/ruqyah/05-bismillahilladhi-la-yadurru.mp3) | In the name of Allah, nothing harms with His name | بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْ… | Sunan Abi Dawud 5088 · Tirmidhi 3388 |
| 6 | [`audio/ruqyah/06-hasbiyallahu-la-ilaha-illa-huwa.mp3`](audio/ruqyah/06-hasbiyallahu-la-ilaha-illa-huwa.mp3) | Allah is sufficient for me; there is no god but Him | حَسْبِيَ اللَّهُ لَا إِلَهَ إِلَّا هُوَ، عَلَيْهِ تَ… | Sunan Abi Dawud 5081 |
| 7 | [`audio/ruqyah/07-allhumma-inni-aoudhu-minal-hamm.mp3`](audio/ruqyah/07-allhumma-inni-aoudhu-minal-hamm.mp3) | Refuge from anxiety, grief, weakness and debt | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَ… | Sahih Bukhari 6369 |
| 8 | [`audio/ruqyah/08-la-ilaha-illa-anta-subhanaka.mp3`](audio/ruqyah/08-la-ilaha-illa-anta-subhanaka.mp3) | There is no god but You, glory be to You | لَا إِلَهَ إِلَّا أَنْتَ سُبْحَانَكَ إِنِّي كُنْتُ م… | Quran 21:87 · Tirmidhi 3505 |
| 9 | [`audio/ruqyah/09-aoudhu-billahi-minash-shaytan.mp3`](audio/ruqyah/09-aoudhu-billahi-minash-shaytan.mp3) | Refuge in Allah from Satan and his whisperings | أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ | Quran 16:98 |
| 10 | [`audio/ruqyah/10-allhumma-afini-fi-badani.mp3`](audio/ruqyah/10-allhumma-afini-fi-badani.mp3) | O Allah, grant health to my body, hearing and sight | اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي… | Sunan Abi Dawud 5090 |
| 11 | [`audio/ruqyah/11-allhumma-inni-aoudhu-mina-anna-ushrik.mp3`](audio/ruqyah/11-allhumma-inni-aoudhu-mina-anna-ushrik.mp3) | Refuge from associating anything with Allah | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أُشْرِكَ بِكَ وَ… | Musnad Ahmad 19606 |
| 12 | [`audio/ruqyah/12-allhumma-rabban-nas-shifa.mp3`](audio/ruqyah/12-allhumma-rabban-nas-shifa.mp3) | O Allah, heal with a healing that leaves no illness | اللَّهُمَّ اشْفِهِ وَأَنْتَ الشَّافِي، لَا شَافِيَ إ… | Sahih Bukhari 5743 |

</details>

### [Aqeedah & Worship Basics](audio/aqeedah/) ([`audio/aqeedah/`](audio/aqeedah/) — 6 Tracks)

<details>
<summary>Aqeedah &amp; Worship Basics — 6 tracks</summary>

Folder: [`audio/aqeedah/`](audio/aqeedah/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/aqeedah/01-iman-e-mufassal.mp3`](audio/aqeedah/01-iman-e-mufassal.mp3) | Iman-e-Mufassal (Detailed Faith) | آمَنْتُ بِاللَّهِ وَمَلَائِكَتِهِ وَكُتُبِهِ وَرُسُل… | Aqeedah of Ahl al-Sunnah wal-Jama'ah |
| 2 | [`audio/aqeedah/02-iman-e-mujmal.mp3`](audio/aqeedah/02-iman-e-mujmal.mp3) | Iman-e-Mujmal (Concise Faith) | آمَنْتُ بِاللَّهِ كَمَا هُوَ بِأَسْمَائِهِ وَصِفَاتِ… | Aqeedah of Ahl al-Sunnah wal-Jama'ah |
| 3 | [`audio/aqeedah/03-six-pillars-of-iman.mp3`](audio/aqeedah/03-six-pillars-of-iman.mp3) | The Six Pillars of Iman | أَرْكَانُ الْإِيمَانِ سِتَّةٌ: الْإِيمَانُ بِاللَّهِ… | Sahih Muslim 8 |
| 4 | [`audio/aqeedah/04-five-pillars-of-islam.mp3`](audio/aqeedah/04-five-pillars-of-islam.mp3) | The Five Pillars of Islam | أَرْكَانُ الْإِسْلَامِ خَمْسَةٌ: شَهَادَةُ أَنْ لَا… | Sahih Bukhari 8 · Sahih Muslim 16 |
| 5 | [`audio/aqeedah/05-meaning-of-islam.mp3`](audio/aqeedah/05-meaning-of-islam.mp3) | The Meaning of Islam | الْإِسْلَامُ أَنْ تَشْهَدَ أَنْ لَا إِلَهَ إِلَّا ال… | Sahih Muslim 8 |
| 6 | [`audio/aqeedah/06-meaning-of-ihsan.mp3`](audio/aqeedah/06-meaning-of-ihsan.mp3) | The Meaning of Ihsan | الْإِحْسَانُ أَنْ تَعْبُدَ اللَّهَ كَأَنَّكَ تَرَاهُ… | Sahih Muslim 8 |

</details>

### [Everyday Islamic Phrases](audio/phrases/) ([`audio/phrases/`](audio/phrases/) — 18 Tracks)

<details>
<summary>Everyday Islamic Phrases — 18 tracks</summary>

Folder: [`audio/phrases/`](audio/phrases/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/phrases/01-bismillah.mp3`](audio/phrases/01-bismillah.mp3) | Bismillah — In the name of Allah | بِسْمِ اللَّهِ | Quran 1:1 |
| 2 | [`audio/phrases/02-assalamu-alaikum.mp3`](audio/phrases/02-assalamu-alaikum.mp3) | Assalamu Alaikum — Peace be upon you | السَّلَامُ عَلَيْكُمْ | Sahih Muslim 54 |
| 3 | [`audio/phrases/03-wa-alaikumus-salam.mp3`](audio/phrases/03-wa-alaikumus-salam.mp3) | Wa Alaikumus Salam — And peace be upon you | وَعَلَيْكُمُ السَّلَامُ | Sahih Muslim 54 |
| 4 | [`audio/phrases/04-jazakallahu-khairan.mp3`](audio/phrases/04-jazakallahu-khairan.mp3) | JazakAllahu Khairan — May Allah reward you with good | جَزَاكَ اللَّهُ خَيْرًا | Sunan Ibn Majah 1519 |
| 5 | [`audio/phrases/05-wa-iyyakum.mp3`](audio/phrases/05-wa-iyyakum.mp3) | Wa Iyyakum — And you too | وَإِيَّاكُمْ | Common response to JazakAllahu Khairan |
| 6 | [`audio/phrases/06-inshaallah.mp3`](audio/phrases/06-inshaallah.mp3) | InshaAllah — If Allah wills | إِنْ شَاءَ اللَّهُ | Quran 18:23-24 |
| 7 | [`audio/phrases/07-mashaallah.mp3`](audio/phrases/07-mashaallah.mp3) | MashaAllah — What Allah has willed | مَا شَاءَ اللَّهُ | Sahih Bukhari 5425 |
| 8 | [`audio/phrases/08-barakallahu-feek.mp3`](audio/phrases/08-barakallahu-feek.mp3) | BarakAllahu Feek — May Allah bless you | بَارَكَ اللَّهُ فِيكَ | Sunan Abi Dawud 3585 |
| 9 | [`audio/phrases/09-fi-amanillah.mp3`](audio/phrases/09-fi-amanillah.mp3) | Fi Amanillah — In Allah's protection | فِي أَمَانِ اللَّهِ | Widely used farewell |
| 10 | [`audio/phrases/10-ameen.mp3`](audio/phrases/10-ameen.mp3) | Ameen — O Allah, accept | آمِينَ | Sahih Bukhari 780 |
| 11 | [`audio/phrases/11-labbayk-allahumma-labbayk.mp3`](audio/phrases/11-labbayk-allahumma-labbayk.mp3) | Labbayk Allahumma Labbayk — Here I am, O Allah | لَبَّيْكَ اللَّهُمَّ لَبَّيْكَ | Sahih Bukhari 1549 |
| 12 | [`audio/phrases/12-eid-mubarak.mp3`](audio/phrases/12-eid-mubarak.mp3) | Eid Mubarak — Blessed Eid | عِيدٌ مُبَارَكٌ | Customary greeting |
| 13 | [`audio/phrases/13-ramadan-mubarak.mp3`](audio/phrases/13-ramadan-mubarak.mp3) | Ramadan Mubarak — Blessed Ramadan | رَمَضَانُ مُبَارَكٌ | Customary greeting |
| 14 | [`audio/phrases/14-rahimahullah.mp3`](audio/phrases/14-rahimahullah.mp3) | Rahimahullah — May Allah have mercy on him | رَحِمَهُ اللَّهُ | Sahih Muslim 1631 |
| 15 | [`audio/phrases/15-radiyallahu-anhu.mp3`](audio/phrases/15-radiyallahu-anhu.mp3) | Radiyallahu Anhu — May Allah be pleased with him | رَضِيَ اللَّهُ عَنْهُ | Quran 9:100 |
| 16 | [`audio/phrases/16-sallallahu-alayhi-wa-sallam.mp3`](audio/phrases/16-sallallahu-alayhi-wa-sallam.mp3) | Sallallahu Alayhi wa Sallam — Peace and blessings upon him | صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ | Quran 33:56 |
| 17 | [`audio/phrases/17-inna-lillahi-wa-inna-ilayhi-rajiun.mp3`](audio/phrases/17-inna-lillahi-wa-inna-ilayhi-rajiun.mp3) | Inna Lillahi wa Inna Ilayhi Raji'un | إِنَّا لِلَّهِ وَإِنَّا إِلَيْهِ رَاجِعُونَ | Quran 2:156 |
| 18 | [`audio/phrases/18-tawakkalna-ala-allah.mp3`](audio/phrases/18-tawakkalna-ala-allah.mp3) | Tawakkalna 'ala Allah — We trust in Allah | تَوَكَّلْنَا عَلَى اللَّهِ | Quran 7:89 |

</details>

### [Kids 3× Repeat Editions](audio/kids/) ([`audio/kids/`](audio/kids/) — 50 Tracks)

<details>
<summary>Repeated 3× for Children — 50 tracks</summary>

Folder: [`audio/kids/3x/`](audio/kids/3x/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/kids/3x/01-glory-be-to-allah.mp3`](audio/kids/3x/01-glory-be-to-allah.mp3) | Glory be to Allah (3x repeat) | سُبْحَانَ اللَّهِ . . . سُبْحَانَ اللَّهِ . . . سُبْ… | Authentic Daily Tasbihat |
| 2 | [`audio/kids/3x/02-all-praise-is-due-to-allah.mp3`](audio/kids/3x/02-all-praise-is-due-to-allah.mp3) | All praise is due to Allah (3x repeat) | الْحَمْدُ لِلَّهِ . . . الْحَمْدُ لِلَّهِ . . . الْح… | Authentic Daily Tasbihat |
| 3 | [`audio/kids/3x/03-allah-is-the-greatest.mp3`](audio/kids/3x/03-allah-is-the-greatest.mp3) | Allah is the Greatest (3x repeat) | اللَّهُ أَكْبَرُ . . . اللَّهُ أَكْبَرُ . . . اللَّه… | Authentic Daily Tasbihat |
| 4 | [`audio/kids/3x/04-i-seek-forgiveness-from-allah-the-almighty.mp3`](audio/kids/3x/04-i-seek-forgiveness-from-allah-the-almighty.mp3) | I seek forgiveness from Allah the Almighty (3x repeat) | أَسْتَغْفِرُ اللَّهَ الْعَظِيمَ . . . أَسْتَغْفِرُ ا… | Authentic Daily Tasbihat |
| 5 | [`audio/kids/3x/05-there-is-no-deity-except-allah-alone-without-partn.mp3`](audio/kids/3x/05-there-is-no-deity-except-allah-alone-without-partn.mp3) | There is no deity except Allah alone without partner (3x repeat) | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ… | Authentic Daily Tasbihat |
| 6 | [`audio/kids/3x/06-glory-and-praise-be-to-allah-glory-be-to-allah-the.mp3`](audio/kids/3x/06-glory-and-praise-be-to-allah-glory-be-to-allah-the.mp3) | Glory and praise be to Allah, Glory be to Allah the Supreme (3x repeat) | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ ال… | Authentic Daily Tasbihat |
| 7 | [`audio/kids/3x/07-there-is-no-power-nor-might-except-with-allah.mp3`](audio/kids/3x/07-there-is-no-power-nor-might-except-with-allah.mp3) | There is no power nor might except with Allah (3x repeat) | لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ . . . لَا… | Authentic Daily Tasbihat |
| 8 | [`audio/kids/3x/08-hasbunallahu-wa-nimal-wakeel.mp3`](audio/kids/3x/08-hasbunallahu-wa-nimal-wakeel.mp3) | HasbunAllahu wa Ni'mal Wakeel (3x repeat) | حَسْبُنَا اللَّهُ وَنِعْمَ الْوَكِيلُ . . . حَسْبُنَ… | Quran 3:173 &amp; Sahih Bukhari 4563 |
| 9 | [`audio/kids/3x/09-ya-hayyu-ya-qayyum-bi-rahmatika-astaghith.mp3`](audio/kids/3x/09-ya-hayyu-ya-qayyum-bi-rahmatika-astaghith.mp3) | Ya Hayyu Ya Qayyum Bi-Rahmatika Astaghith (3x repeat) | يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ . .… | Jami at-Tirmidhi 3524 |
| 10 | [`audio/kids/3x/10-ya-latif-the-subtle-kind.mp3`](audio/kids/3x/10-ya-latif-the-subtle-kind.mp3) | Ya Latif (The Subtle &amp; Kind) (3x repeat) | يَا لَطِيفُ . . . يَا لَطِيفُ . . . يَا لَطِيفُ | Invocation by Asma-ul-Husna |
| 11 | [`audio/kids/3x/11-ya-razzaq-ya-fattah.mp3`](audio/kids/3x/11-ya-razzaq-ya-fattah.mp3) | Ya Razzaq, Ya Fattah (3x repeat) | يَا رَزَّاقُ يَا فَتَّاحُ . . . يَا رَزَّاقُ يَا فَت… | Invocation by Asma-ul-Husna |
| 12 | [`audio/kids/3x/12-ya-shafi-healing-invocation.mp3`](audio/kids/3x/12-ya-shafi-healing-invocation.mp3) | Ya Shafi (Healing Invocation) (3x repeat) | يَا شَافِي اِشْفِ أَنْتَ الشَّافِي لَا شِفَاءَ إِلَّ… | Sahih Bukhari &amp; Muslim |
| 13 | [`audio/kids/3x/13-1st-kalima-tayyibah-purity.mp3`](audio/kids/3x/13-1st-kalima-tayyibah-purity.mp3) | 1st Kalima — Tayyibah (Purity) (3x repeat) | لَا إِلَٰهَ إِلَّا اللَّهُ مُحَمَّدٌ رَسُولُ اللَّهِ… | Six Kalimas of Islam |
| 14 | [`audio/kids/3x/14-2nd-kalima-shahadah-testimony.mp3`](audio/kids/3x/14-2nd-kalima-shahadah-testimony.mp3) | 2nd Kalima — Shahadah (Testimony) (3x repeat) | أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَ… | Six Kalimas of Islam |
| 15 | [`audio/kids/3x/15-3rd-kalima-tamjid-glorification.mp3`](audio/kids/3x/15-3rd-kalima-tamjid-glorification.mp3) | 3rd Kalima — Tamjid (Glorification) (3x repeat) | سُبْحَانَ اللَّهِ وَالْحَمْدُ لِلَّهِ وَلَا إِلَٰهَ… | Six Kalimas of Islam |
| 16 | [`audio/kids/3x/16-4th-kalima-tawhid-oneness.mp3`](audio/kids/3x/16-4th-kalima-tawhid-oneness.mp3) | 4th Kalima — Tawhid (Oneness) (3x repeat) | لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ… | Six Kalimas of Islam |
| 17 | [`audio/kids/3x/17-5th-kalima-istighfar-penitence.mp3`](audio/kids/3x/17-5th-kalima-istighfar-penitence.mp3) | 5th Kalima — Istighfar (Penitence) (3x repeat) | أَسْتَغْفِرُ اللَّهَ رَبِّي مِنْ كُلِّ ذَنْبٍ أَذْنَ… | Six Kalimas of Islam |
| 18 | [`audio/kids/3x/18-durood-e-ibrahimi-in-salah.mp3`](audio/kids/3x/18-durood-e-ibrahimi-in-salah.mp3) | Durood-e-Ibrahimi (In Salah) (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 |
| 19 | [`audio/kids/3x/19-short-prophetic-salawat.mp3`](audio/kids/3x/19-short-prophetic-salawat.mp3) | Short Prophetic Salawat (3x repeat) | صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ . . . صَلَّى اللَّ… | Sahih Muslim 408 |
| 20 | [`audio/kids/3x/20-salawat-on-the-unlettered-prophet.mp3`](audio/kids/3x/20-salawat-on-the-unlettered-prophet.mp3) | Salawat on the Unlettered Prophet (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ النَّبِيِّ الْأُمِّ… | Sahih Ibn Khuzaymah |
| 21 | [`audio/kids/3x/21-salawat-entering-the-mosque.mp3`](audio/kids/3x/21-salawat-entering-the-mosque.mp3) | Salawat Entering the Mosque (3x repeat) | بِسْمِ اللَّهِ وَالصَّلَاةُ وَالسَّلَامُ عَلَى رَسُو… | Sunan Abi Dawud 465 |
| 22 | [`audio/kids/3x/22-salawat-on-the-prophet-his-wives-and-descendants.mp3`](audio/kids/3x/22-salawat-on-the-prophet-his-wives-and-descendants.mp3) | Salawat on the Prophet, his wives and descendants (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَأَزْوَاجِهِ وَذُر… | Sahih Bukhari 3369 |
| 23 | [`audio/kids/3x/23-salawat-your-servant-and-messenger.mp3`](audio/kids/3x/23-salawat-your-servant-and-messenger.mp3) | Salawat: Your servant and Messenger (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ عَبْدِكَ وَرَسُولِك… | Sahih Bukhari 3370 |
| 24 | [`audio/kids/3x/24-short-salawat-on-the-prophet-and-his-family.mp3`](audio/kids/3x/24-short-salawat-on-the-prophet-and-his-family.mp3) | Short Salawat on the Prophet and his family (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 (wording) |
| 25 | [`audio/kids/3x/25-salawat-before-supplication.mp3`](audio/kids/3x/25-salawat-before-supplication.mp3) | Salawat before supplication (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 |
| 26 | [`audio/kids/3x/26-salawat-and-peace-upon-the-prophet.mp3`](audio/kids/3x/26-salawat-and-peace-upon-the-prophet.mp3) | Salawat and peace upon the Prophet (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَسَلِّمْ . . . الل… | Sahih Muslim 408 (meaning) |
| 27 | [`audio/kids/3x/27-quranic-verse-on-salawat-33-56.mp3`](audio/kids/3x/27-quranic-verse-on-salawat-33-56.mp3) | Quranic verse on Salawat (33:56) (3x repeat) | إِنَّ اللَّهَ وَمَلَائِكَتَهُ يُصَلُّونَ عَلَى النَّ… | Quran 33:56 |
| 28 | [`audio/kids/3x/28-salawat-al-fatih-the-opening.mp3`](audio/kids/3x/28-salawat-al-fatih-the-opening.mp3) | Salawat al-Fatih (The Opening) (3x repeat) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ الْفَاتِ… | Popular Salawat — widely recited, no direct hadith narration |
| 29 | [`audio/kids/3x/29-durood-e-shifa-salawat-of-healing.mp3`](audio/kids/3x/29-durood-e-shifa-salawat-of-healing.mp3) | Durood-e-Shifa (Salawat of Healing) (3x repeat) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ طِبِّ ال… | Popular Salawat — widely recited, no direct hadith narration |
| 30 | [`audio/kids/3x/30-durood-e-lakhi-salawat-of-countless-rewards.mp3`](audio/kids/3x/30-durood-e-lakhi-salawat-of-countless-rewards.mp3) | Durood-e-Lakhi (Salawat of Countless Rewards) (3x repeat) | اللَّهُمَّ صَلِّ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى… | Popular Salawat — widely recited, no direct hadith narration |
| 31 | [`audio/kids/3x/31-salawat-on-the-unlettered-prophet-and-his-family.mp3`](audio/kids/3x/31-salawat-on-the-unlettered-prophet-and-his-family.mp3) | Salawat on the Unlettered Prophet and his family (3x repeat) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ النَّبِيِّ الْأُمِّ… | Sahih Ibn Khuzaymah — authentic wording |
| 32 | [`audio/kids/3x/32-surah-al-faatiha-the-opening.mp3`](audio/kids/3x/32-surah-al-faatiha-the-opening.mp3) | Surah Al-Faatiha (The Opening) (3x repeat) | ﻿بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ٱلْحَمْدُ لِ… | Quran 1:1-7 |
| 33 | [`audio/kids/3x/33-surah-ash-sharh-the-consolation.mp3`](audio/kids/3x/33-surah-ash-sharh-the-consolation.mp3) | Surah Ash-Sharh (The Consolation) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَلَمْ نَشْرَ… | Quran 94:1-8 |
| 34 | [`audio/kids/3x/34-surah-al-qadr-the-power-fate.mp3`](audio/kids/3x/34-surah-al-qadr-the-power-fate.mp3) | Surah Al-Qadr (The Power, Fate) (3x repeat) | بِّسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِنَّآ أَنز… | Quran 97:1-5 |
| 35 | [`audio/kids/3x/35-surah-at-takaathur-competition.mp3`](audio/kids/3x/35-surah-at-takaathur-competition.mp3) | Surah At-Takaathur (Competition) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَلْهَىٰكُمُ… | Quran 102:1-8 |
| 36 | [`audio/kids/3x/36-surah-al-asr-the-declining-day-epoch.mp3`](audio/kids/3x/36-surah-al-asr-the-declining-day-epoch.mp3) | Surah Al-Asr (The Declining Day, Epoch) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَٱلْعَصْرِ إ… | Quran 103:1-3 |
| 37 | [`audio/kids/3x/37-surah-al-humaza-the-traducer.mp3`](audio/kids/3x/37-surah-al-humaza-the-traducer.mp3) | Surah Al-Humaza (The Traducer) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ وَيْلٌۭ لِّكُ… | Quran 104:1-9 |
| 38 | [`audio/kids/3x/38-surah-al-fil-the-elephant.mp3`](audio/kids/3x/38-surah-al-fil-the-elephant.mp3) | Surah Al-Fil (The Elephant) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَلَمْ تَرَ ك… | Quran 105:1-5 |
| 39 | [`audio/kids/3x/39-surah-quraish-quraysh.mp3`](audio/kids/3x/39-surah-quraish-quraysh.mp3) | Surah Quraish (Quraysh) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ لِإِيلَٰفِ قُ… | Quran 106:1-4 |
| 40 | [`audio/kids/3x/40-surah-al-maaun-almsgiving.mp3`](audio/kids/3x/40-surah-al-maaun-almsgiving.mp3) | Surah Al-Maa'un (Almsgiving) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ أَرَءَيْتَ ٱل… | Quran 107:1-7 |
| 41 | [`audio/kids/3x/41-surah-al-kawthar-abundance.mp3`](audio/kids/3x/41-surah-al-kawthar-abundance.mp3) | Surah Al-Kawthar (Abundance) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِنَّآ أَعْط… | Quran 108:1-3 |
| 42 | [`audio/kids/3x/42-surah-al-kaafiroon-the-disbelievers.mp3`](audio/kids/3x/42-surah-al-kaafiroon-the-disbelievers.mp3) | Surah Al-Kaafiroon (The Disbelievers) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ قُلْ يَٰٓأَيّ… | Quran 109:1-6 |
| 43 | [`audio/kids/3x/43-surah-an-nasr-divine-support.mp3`](audio/kids/3x/43-surah-an-nasr-divine-support.mp3) | Surah An-Nasr (Divine Support) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ إِذَا جَآءَ… | Quran 110:1-3 |
| 44 | [`audio/kids/3x/44-surah-al-masad-the-palm-fibre.mp3`](audio/kids/3x/44-surah-al-masad-the-palm-fibre.mp3) | Surah Al-Masad (The Palm Fibre) (3x repeat) | بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ تَبَّتْ يَدَا… | Quran 111:1-5 |
| 45 | [`audio/kids/3x/45-surah-al-ikhlas-pure-monotheism.mp3`](audio/kids/3x/45-surah-al-ikhlas-pure-monotheism.mp3) | Surah Al-Ikhlas (Pure Monotheism) (3x repeat) | قُلْ هُوَ اللَّهُ أَحَدٌ ۝ اللَّهُ الصَّمَدُ ۝ لَمْ… | Al-Ikhlas 112:1-4 |
| 46 | [`audio/kids/3x/46-surah-al-falaq-the-daybreak.mp3`](audio/kids/3x/46-surah-al-falaq-the-daybreak.mp3) | Surah Al-Falaq (The Daybreak) (3x repeat) | قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ ۝ مِن شَرِّ مَا خَلَق… | Al-Falaq 113:1-5 |
| 47 | [`audio/kids/3x/47-surah-an-nas-mankind.mp3`](audio/kids/3x/47-surah-an-nas-mankind.mp3) | Surah An-Nas (Mankind) (3x repeat) | قُلْ أَعُوذُ بِرَبِّ النَّاسِ ۝ مَلِكِ النَّاسِ ۝ إِ… | An-Nas 114:1-6 |
| 48 | [`audio/kids/3x/48-before-eating.mp3`](audio/kids/3x/48-before-eating.mp3) | Before Eating (3x repeat) | بِسْمِ اللَّهِ وَعَلَى بَرَكَةِ اللَّهِ . . . بِسْمِ… | Sunan Abi Dawud 3767 |
| 49 | [`audio/kids/3x/49-after-eating.mp3`](audio/kids/3x/49-after-eating.mp3) | After Eating (3x repeat) | الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا وَج… | Sunan Abi Dawud 3850 |
| 50 | [`audio/kids/3x/50-leaving-home.mp3`](audio/kids/3x/50-leaving-home.mp3) | Leaving Home (3x repeat) | بِسْمِ اللَّهِ تَوَكَّلْتُ عَلَى اللَّهِ، لَا حَوْلَ… | Sunan Abi Dawud 5095 |

</details>

### [Seasonal & Occasion Duas](audio/seasonal/) ([`audio/seasonal/`](audio/seasonal/) — 15 Tracks)

<details>
<summary>Eid — 3 tracks</summary>

Folder: [`audio/seasonal/eid/`](audio/seasonal/eid/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/seasonal/eid/07-takbir-e-tashreeq.mp3`](audio/seasonal/eid/07-takbir-e-tashreeq.mp3) | Takbir-e-Tashreeq | اللَّهُ أَكْبَرُ، اللَّهُ أَكْبَرُ، لَا إِلَهَ إِلَّ… | Widely narrated Takbir of Tashreeq |
| 2 | [`audio/seasonal/eid/08-eid-greeting.mp3`](audio/seasonal/eid/08-eid-greeting.mp3) | Eid greeting — May Allah accept from us and from you | تَقَبَّلَ اللَّهُ مِنَّا وَمِنْكُمْ | Companion practice (Sahih narration of greeting) |
| 3 | [`audio/seasonal/eid/09-accept-our-fasting-and-prayer.mp3`](audio/seasonal/eid/09-accept-our-fasting-and-prayer.mp3) | O Allah, accept our fasting, prayer, bowing and prostration | اللَّهُمَّ تَقَبَّلْ مِنَّا صِيَامَنَا وَقِيَامَنَا… | Widely recited supplication |

</details>

<details>
<summary>Friday — 2 tracks</summary>

Folder: [`audio/seasonal/friday/`](audio/seasonal/friday/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/seasonal/friday/13-friday-provision-dua.mp3`](audio/seasonal/friday/13-friday-provision-dua.mp3) | O Allah, suffice me with what is lawful | اللَّهُمَّ أَغْنِنِي بِحَلَالِكَ عَنْ حَرَامِكَ، وَأ… | Jami' at-Tirmidhi 3563 |
| 2 | [`audio/seasonal/friday/14-friday-salwat.mp3`](audio/seasonal/friday/14-friday-salwat.mp3) | Friday Salawat | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُحَمَّ… | Sahih Bukhari 3370 (meaning) |

</details>

<details>
<summary>General — 1 tracks</summary>

Folder: [`audio/seasonal/general/`](audio/seasonal/general/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/seasonal/general/15-last-words-la-ilaha-illallah.mp3`](audio/seasonal/general/15-last-words-la-ilaha-illallah.mp3) | Make our last words the testimony of faith | اللَّهُمَّ اجْعَلْ آخِرَ كَلَامِنَا لَا إِلَهَ إِلَّ… | Sunan Abi Dawud 3116 |

</details>

<details>
<summary>Hajj &amp; Umrah — 3 tracks</summary>

Folder: [`audio/seasonal/hajj/`](audio/seasonal/hajj/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/seasonal/hajj/10-tawaf-remembrance.mp3`](audio/seasonal/hajj/10-tawaf-remembrance.mp3) | Tawaf remembrance | سُبْحَانَ اللَّهِ وَالْحَمْدُ لِلَّهِ وَلَا إِلَهَ إ… | Widely narrated Tawaf dhikr |
| 2 | [`audio/seasonal/hajj/11-zamzam-dua.mp3`](audio/seasonal/hajj/11-zamzam-dua.mp3) | Dua when drinking Zamzam | اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا وَرِزْ… | Sunan Ibn Majah 3062 (Hasan) |
| 3 | [`audio/seasonal/hajj/12-qurbani-dua.mp3`](audio/seasonal/hajj/12-qurbani-dua.mp3) | Dua at the time of sacrifice | بِسْمِ اللَّهِ وَاللَّهُ أَكْبَرُ، اللَّهُمَّ تَقَبَ… | Sahih Muslim 1966 |

</details>

<details>
<summary>Ramadan — 6 tracks</summary>

Folder: [`audio/seasonal/ramadan/`](audio/seasonal/ramadan/)

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | [`audio/seasonal/ramadan/01-allahumma-ballighna-ramadan.mp3`](audio/seasonal/ramadan/01-allahumma-ballighna-ramadan.mp3) | O Allah, let us reach Ramadan | اللَّهُمَّ بَلِّغْنَا رَمَضَانَ | Widely recited supplication |
| 2 | [`audio/seasonal/ramadan/02-ramadan-barakah.mp3`](audio/seasonal/ramadan/02-ramadan-barakah.mp3) | O Allah, bless Rajab and Shaban and let us reach Ramadan | اللَّهُمَّ بَارِكْ لَنَا فِي رَجَبَ وَشَعْبَانَ وَبَ… | Widely recited supplication (weak chain; recite as general dua) |
| 3 | [`audio/seasonal/ramadan/03-after-iftar.mp3`](audio/seasonal/ramadan/03-after-iftar.mp3) | After breaking the fast | ذَهَبَ الظَّمَأُ وَابْتَلَّتِ الْعُرُوقُ وَثَبَتَ ال… | Sunan Abi Dawud 2357 |
| 4 | [`audio/seasonal/ramadan/04-mercy-that-encompasses-all.mp3`](audio/seasonal/ramadan/04-mercy-that-encompasses-all.mp3) | By Your mercy that encompasses all things, forgive me | اللَّهُمَّ إِنِّي أَسْأَلُكَ بِرَحْمَتِكَ الَّتِي وَ… | Jami' at-Tirmidhi 3541 |
| 5 | [`audio/seasonal/ramadan/05-dua-for-the-host.mp3`](audio/seasonal/ramadan/05-dua-for-the-host.mp3) | Dua for the one who feeds you | اللَّهُمَّ بَارِكْ لَهُمْ فِيمَا رَزَقْتَهُمْ وَاغْف… | Sahih Muslim 2042 |
| 6 | [`audio/seasonal/ramadan/06-dua-for-the-fasting-person.mp3`](audio/seasonal/ramadan/06-dua-for-the-fasting-person.mp3) | Dua for a fasting person who breaks fast with you | أَفْطَرَ عِنْدَكُمُ الصَّائِمُونَ، وَأَكَلَ طَعَامَك… | Sunan Abi Dawud 3854 |

</details>


---

## Technical Specifications

- **Audio Format**: MP3, mono, 24 kHz, 48 kbps (fast mobile & offline PWA delivery)
- **Voice Profile**: `ar-SA-HamedNeural` (Saudi Arabic male studio neural voice, rate `-8%`; kids editions `-20%`)
- **Catalog Files**: `catalog.json` (human-readable), `catalog.min.json` (production), `llms.txt` (LLM/agent discovery), `catalog.schema.json` (JSON Schema)
- **Per-track integrity**: every entry now includes `sha256`, `durationSeconds`, `bitrateKbps`, `sampleRateHz`, `channels`, `repeat` and `rate` where applicable
- **Text provenance**: Quran from AlQuran Cloud (Uthmani), Nawawi/Qudsi from `fawazahmed0/hadith-api`, Hisn al-Muslim from `rn0x/Adhkar-json`; curated packs live in `data/expansion/`
- **Verification**: see [`docs/VERIFICATION.md`](docs/VERIFICATION.md) and [`docs/EXPANSION.md`](docs/EXPANSION.md)

---

## Regenerating & Adding New Audio Tracks (`scripts/`)

This repository includes the full Python & Node.js generation pipeline so anyone can regenerate tracks, switch voices, or add new authentic Arabic recitations:

```
scripts/
├── requirements.txt       # Python dependency (edge-tts)
├── import_sources.py      # Caches Quran, Nawawi/Qudsi and Hisn al-Muslim texts
├── build_expansion.py     # Builds v2 pack entries into catalog.json (idempotent)
├── generate_audio.py      # Async studio male Arabic MP3 generator (ar-SA-HamedNeural)
├── rebuild_catalog.mjs    # Validates MP3s, adds sha256/duration, rebuilds catalogs
├── audit_audio.py         # Flags missing, truncated, silent or duplicate audio
└── build_readme.py        # Regenerates the README index and llms.txt
```

### Setup
```bash
pip install -r scripts/requirements.txt
```

### Common Commands
```bash
# One-time: cache canonical Arabic source texts
python scripts/import_sources.py

# Build all v2 expansion packs into catalog.json (safe to re-run)
python scripts/build_expansion.py --pack all

# Generate only missing tracks (48 parallel requests; RAM is not the limit)
python scripts/generate_audio.py --concurrency 48 --batch-size 128

# Regenerate a specific category (e.g., hadith, adhkar, duas, kalimas)
python scripts/generate_audio.py --category hadith --force

# Generate a single track by id or legacyId
python scripts/generate_audio.py --id sayyidul_istighfar --force

# Generate a brand-new custom Arabic MP3 clip
python scripts/generate_audio.py --text "سُبْحَانَ اللَّهِ وَبِحَمْدِهِ" --out audio/tasbih/custom.mp3

# List all available Arabic neural voices
python scripts/generate_audio.py --list-voices

# Validate every MP3 on disk and refresh catalog.json / catalog.min.json stats
node scripts/rebuild_catalog.mjs

# Audit durations and flag truncated or suspiciously fast files
python scripts/audit_audio.py

# Refresh the README track index and llms.txt from the catalog
python scripts/build_readme.py
```

## Contributing & Fixes (Pull Requests Welcome)

Since all audio files are generated via automated Python scripts, errors, mis-audio, mispronunciations, or text issues can happen. If you spot any mistake in any audio track, Arabic text, transliteration, translation, or metadata, **please create a Pull Request** with the fix — every contribution helps keep this free resource accurate and beneficial for all.

## License (100% Free — Public Domain / No Copyright)

This repository is dedicated to the **Public Domain under CC0 1.0 Universal** (see [LICENSE](LICENSE)). **There is no copyright and no restrictions whatsoever** — anyone and everyone is completely free to copy, modify, bundle, sell, redistribute, train AI/chatbots on, or use these files for **any kind of personal, educational, non-profit, or commercial purpose**, with **no attribution or permission required**.

*May Allah ﷻ accept this humble effort on behalf of Yasin Ullah (and everyone who uses, shares, or improves it) with complete 'afiyah (well-being, ease, and acceptance) in this world and the Hereafter. Ameen.*


---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
