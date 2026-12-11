# 🎙️ Islamic Audio Library

**An open, offline-ready collection of 340 studio-quality male Arabic MP3 recitations (9.21 MB total) with full multilingual metadata — built for the Muslim ummah, web & mobile developers, PWAs, and AI chatbots.**

<p>
  <img alt="Tracks" src="https://img.shields.io/badge/tracks-340%20MP3s-0F766E?style=flat-square">
  <img alt="Size" src="https://img.shields.io/badge/total%20size-9.21%20MB-15803D?style=flat-square">
  <img alt="Voice" src="https://img.shields.io/badge/voice-ar--SA--HamedNeural%20(Male)-B45309?style=flat-square">
  <img alt="AI Ready" src="https://img.shields.io/badge/AI%20%26%20Chatbots-catalog.json%20%2B%20llms.txt-0F172A?style=flat-square">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2563EB?style=flat-square"></a>
</p>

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
| `audio/quran-short/` | Short Quranic Recitations | 4 | Ayat al-Kursi, Surah Al-Ikhlas, Al-Falaq, An-Nas |
| `audio/asma-ul-husna/` | 99 Names of Allah | 99 | Complete 001–099 with 4-language meanings |
| `audio/asma-un-nabi/` | 99 Names of Prophet ﷺ | 99 | Complete 001–099 noble titles |
| `audio/kalimas/` | Six Kalimas of Islam | 6 | All 6 Kalimas with transliteration & translations |
| `audio/durood/` | Durood & Salawat | 4 | Durood-e-Ibrahimi & Prophetic Salawat |
| `audio/tasbih/` | Daily Tasbihat & Invocations | 12 | SubhanAllah, Alhamdulillah, Allahu Akbar, Istighfar, Tahlil, Hawqala, HasbunAllah, Ya Hayyu, Ya Shafi |
| `audio/adhkar/` | Hisn al-Muslim Adhkar | 32 | Morning, Evening, After Salah, Before Sleep & Waking |
| `audio/duas/` | Masnoon Duas | 19 | Authentic daily Prophetic supplications |
| `audio/hadith/` | Authentic Hadiths | 65 | 65 core Hadiths with narrators & authenticity grades |
| **Total** | **All Categories** | **340** | **9.21 MB total** |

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

### Short Quranic Recitations (`audio/quran-short/`)
| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/quran-short/01-ayat-al-kursi.mp3` | Ayat al-Kursi (2:255) | اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ الْحَيُّ الْقَيُ… | Al-Baqarah 2:255 |
| 2 | `audio/quran-short/02-surah-al-ikhlas.mp3` | Surah Al-Ikhlas (Pure Monotheism) | قُلْ هُوَ اللَّهُ أَحَدٌ ۝ اللَّهُ الصَّمَدُ ۝ ل… | Al-Ikhlas 112:1-4 |
| 3 | `audio/quran-short/03-surah-al-falaq.mp3` | Surah Al-Falaq (The Daybreak) | قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ ۝ مِن شَرِّ مَا خ… | Al-Falaq 113:1-5 |
| 4 | `audio/quran-short/04-surah-an-nas.mp3` | Surah An-Nas (Mankind) | قُلْ أَعُوذُ بِرَبِّ النَّاسِ ۝ مَلِكِ النَّاسِ … | An-Nas 114:1-6 |

### Six Kalimas (`audio/kalimas/`)
| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/kalimas/01-tayyibah-purity.mp3` | 1st Kalima — Tayyibah (Purity) | لَا إِلَٰهَ إِلَّا اللَّهُ مُحَمَّدٌ رَسُولُ الل… | Six Kalimas of Islam |
| 2 | `audio/kalimas/02-shahadah-testimony.mp3` | 2nd Kalima — Shahadah (Testimony) | أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَه… | Six Kalimas of Islam |
| 3 | `audio/kalimas/03-tamjid-glorification.mp3` | 3rd Kalima — Tamjid (Glorification) | سُبْحَانَ اللَّهِ وَالْحَمْدُ لِلَّهِ وَلَا إِلَ… | Six Kalimas of Islam |
| 4 | `audio/kalimas/04-tawhid-oneness.mp3` | 4th Kalima — Tawhid (Oneness) | لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ … | Six Kalimas of Islam |
| 5 | `audio/kalimas/05-istighfar-penitence.mp3` | 5th Kalima — Istighfar (Penitence) | أَسْتَغْفِرُ اللَّهَ رَبِّي مِنْ كُلِّ ذَنْبٍ أَ… | Six Kalimas of Islam |
| 6 | `audio/kalimas/06-radd-ul-kufr-rejection-of-disbelief.mp3` | 6th Kalima — Radd-ul-Kufr (Rejection of Disbelief) | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ أَنْ أُشْرِك… | Six Kalimas of Islam |

### Durood & Salawat (`audio/durood/`)
| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/durood/01-durood-e-ibrahimi-in-salah.mp3` | Durood-e-Ibrahimi (In Salah) | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ وَعَلَى آلِ مُح… | Sahih Bukhari 3370 |
| 2 | `audio/durood/02-short-prophetic-salawat.mp3` | Short Prophetic Salawat | صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ | Sahih Muslim 408 |
| 3 | `audio/durood/03-salawat-on-the-unlettered-prophet.mp3` | Salawat on the Unlettered Prophet | اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ النَّبِيِّ الْأ… | Sahih Ibn Khuzaymah |
| 4 | `audio/durood/04-salawat-entering-the-mosque.mp3` | Salawat Entering the Mosque | بِسْمِ اللَّهِ وَالصَّلَاةُ وَالسَّلَامُ عَلَى ر… | Sunan Abi Dawud 465 |

### Daily Tasbihat & Invocations (`audio/tasbih/`)
| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/tasbih/01-subhanallah.mp3` | Glory be to Allah | سُبْحَانَ اللَّهِ | Authentic Daily Tasbihat |
| 2 | `audio/tasbih/02-alhamdulillah.mp3` | All praise is due to Allah | الْحَمْدُ لِلَّهِ | Authentic Daily Tasbihat |
| 3 | `audio/tasbih/03-allahu-akbar.mp3` | Allah is the Greatest | اللَّهُ أَكْبَرُ | Authentic Daily Tasbihat |
| 4 | `audio/tasbih/04-astaghfirullah.mp3` | I seek forgiveness from Allah the Almighty | أَسْتَغْفِرُ اللَّهَ الْعَظِيمَ | Authentic Daily Tasbihat |
| 5 | `audio/tasbih/05-la-ilaha-illallah-wahdahu.mp3` | There is no deity except Allah alone without partner | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ ل… | Authentic Daily Tasbihat |
| 6 | `audio/tasbih/06-subhanallahi-wa-bihamdihi.mp3` | Glory and praise be to Allah, Glory be to Allah the Supreme | سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّه… | Authentic Daily Tasbihat |
| 7 | `audio/tasbih/07-la-hawla-wa-la-quwwata-illa-billah.mp3` | There is no power nor might except with Allah | لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ | Authentic Daily Tasbihat |
| 8 | `audio/tasbih/08-hasbunallahu-wa-nimal-wakeel.mp3` | HasbunAllahu wa Ni'mal Wakeel | حَسْبُنَا اللَّهُ وَنِعْمَ الْوَكِيلُ | Quran 3:173 & Sahih Bukhari 4563 |
| 9 | `audio/tasbih/09-ya-hayyu-ya-qayyum-bi-rahmatika-astaghith.mp3` | Ya Hayyu Ya Qayyum Bi-Rahmatika Astaghith | يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ | Jami at-Tirmidhi 3524 |
| 10 | `audio/tasbih/10-ya-latif.mp3` | Ya Latif (The Subtle & Kind) | يَا لَطِيفُ | Invocation by Asma-ul-Husna |
| 11 | `audio/tasbih/11-ya-razzaq-ya-fattah.mp3` | Ya Razzaq, Ya Fattah | يَا رَزَّاقُ يَا فَتَّاحُ | Invocation by Asma-ul-Husna |
| 12 | `audio/tasbih/12-ya-shafi-healing-invocation.mp3` | Ya Shafi (Healing Invocation) | يَا شَافِي اِشْفِ أَنْتَ الشَّافِي لَا شِفَاءَ إ… | Sahih Bukhari & Muslim |

### Hisn al-Muslim Adhkar (`audio/adhkar/`)
| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/adhkar/morning/13-alimal-ghaybi-wash-shahadah.mp3` | Dua 'Alimal-Ghaybi wash-Shahadah | اللَّهُمَّ عَالِمَ الْغَيْبِ وَالشَّهَادَةِ فَاط… | Jami at-Tirmidhi 3392 (Sahih) |
| 2 | `audio/adhkar/evening/07-refuge-from-kufr-poverty-and-grave.mp3` | Refuge from Disbelief, Poverty & Punishment of the Grave | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْكُفْرِ، و… | Sunan Abi Dawud 5090 |
| 3 | `audio/adhkar/evening/08-evening-witnessing-oneness-of-allah.mp3` | Evening Witnessing of Allahs Oneness (4x) | اللَّهُمَّ إِنِّي أَمْسَيْتُ أُشْهِدُكَ، وَأُشْه… | Sunan Abi Dawud 5069 |
| 4 | `audio/adhkar/morning/01-comprehensive-morning-supplication-asbahna.mp3` | Comprehensive Morning Supplication (Asbahna) | أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْح… | Sahih Muslim 2723 |
| 5 | `audio/adhkar/morning/02-by-you-we-enter-the-morning.mp3` | By You We Enter the Morning | اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا،… | Jami' at-Tirmidhi 3391 |
| 6 | `audio/adhkar/morning/03-sayyidul-istighfar-master-of-forgiveness.mp3` | Sayyidul Istighfar (Master of Forgiveness) | اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَهَ إِلَّا أَنْت… | Sahih Bukhari 6306 |
| 7 | `audio/adhkar/morning/04-witnessing-allahs-oneness-prophethood-4x.mp3` | Witnessing Allah's Oneness & Prophethood (4x) | اللَّهُمَّ إِنِّي أَصْبَحْتُ أُشْهِدُكَ، وَأُشْه… | Sunan Abi Dawud 5069 |
| 8 | `audio/adhkar/morning/05-morning-gratitude-for-every-blessing.mp3` | Morning Gratitude for Every Blessing | اللَّهُمَّ مَا أَصْبَحَ بِي مِنْ نِعْمَةٍ أَوْ ب… | Sunan Abi Dawud 5073 |
| 9 | `audio/adhkar/morning/06-health-of-body-hearing-sight-3x.mp3` | Health of Body, Hearing & Sight (3x) | اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَاف… | Sunan Abi Dawud 5090 |
| 10 | `audio/adhkar/morning/07-allah-is-sufficient-for-me-7x.mp3` | Allah Is Sufficient for Me (7x) | حَسْبِيَ اللَّهُ لَا إِلَهَ إِلَّا هُوَ عَلَيْهِ… | Sunan Abi Dawud 5081 |
| 11 | `audio/adhkar/morning/08-protection-from-every-harm-3x.mp3` | Protection From Every Harm (3x) | بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ … | Sunan Abi Dawud 5088 · Tirmidhi 3388 |
| 12 | `audio/adhkar/morning/09-contentment-with-allah-islam-muhammad-3x.mp3` | Contentment with Allah, Islam & Muhammad ﷺ (3x) | رَضِيتُ بِاللَّهِ رَبًّا، وَبِالْإِسْلَامِ دِينً… | Musnad Ahmad 18967 · Abu Dawud 5072 |
| 13 | `audio/adhkar/morning/10-comprehensive-dua-for-well-being.mp3` | Comprehensive Dua for Well-being & Protection | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَاف… | Sunan Ibn Majah 3871 · Abu Dawud 5074 |
| 14 | `audio/adhkar/morning/11-o-ever-living-o-sustainer-ya-hayyu-ya.mp3` | O Ever-Living, O Sustainer (Ya Hayyu Ya Qayyum) | يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ … | Al-Hakim · Sahih al-Targhib 661 |
| 15 | `audio/adhkar/morning/12-upon-the-fitrah-of-islam-beneficial.mp3` | Upon the Fitrah of Islam & Beneficial Knowledge | أَصْبَحْنَا عَلَى فِطْرَةِ الْإِسْلَامِ، وَعَلَى… | Sunan Ibn Majah 925 · Musnad Ahmad |
| 16 | `audio/adhkar/evening/01-comprehensive-evening-supplication-amsayna.mp3` | Comprehensive Evening Supplication (Amsayna) | أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ، وَالْحَ… | Sahih Muslim 2723 |
| 17 | `audio/adhkar/evening/02-by-you-we-enter-the-evening.mp3` | By You We Enter the Evening | اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا،… | Jami' at-Tirmidhi 3391 |
| 18 | `audio/adhkar/evening/03-refuge-from-all-evil-of-creation-3x.mp3` | Refuge from All Evil of Creation (3x) | أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَ… | Sahih Muslim 2709 |
| 19 | `audio/adhkar/evening/04-evening-dua-for-well-being-protection.mp3` | Evening Dua for Well-being & Protection | اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَاف… | Sunan Abi Dawud 5074 |
| 20 | `audio/adhkar/evening/05-evening-gratitude-for-every-blessing.mp3` | Evening Gratitude for Every Blessing | اللَّهُمَّ مَا أَمْسَى بِي مِنْ نِعْمَةٍ أَوْ بِ… | Sunan Abi Dawud 5073 |
| 21 | `audio/adhkar/after-salah/01-o-allah-you-are-peace-antas-salam.mp3` | O Allah, You Are Peace (Antas-Salam) | اللَّهُمَّ أَنْتَ السَّلَامُ وَمِنْكَ السَّلَامُ… | Sahih Muslim 591 |
| 22 | `audio/adhkar/after-salah/02-none-can-withhold-what-you-give.mp3` | None Can Withhold What You Give | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ ل… | Sahih Bukhari 844 · Muslim 593 |
| 23 | `audio/adhkar/after-salah/03-help-me-remember-thank-worship-you-well.mp3` | Help Me Remember, Thank & Worship You Well | اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ، وَشُكْرِكَ، … | Sunan Abi Dawud 1522 · Nasa'i 1303 |
| 24 | `audio/adhkar/sleep/01-before-sleeping-dua-bismikallahumma.mp3` | Before Sleeping Dua (Bismikallahumma) | بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا | Sahih Bukhari 6324 |
| 25 | `audio/adhkar/sleep/02-laying-down-my-side-bismika-rabbi.mp3` | Laying Down My Side (Bismika Rabbi) | بِاسْمِكَ رَبِّي وَضَعْتُ جَنْبِي، وَبِكَ أَرْفَ… | Sahih Bukhari 6320 · Muslim 2714 |
| 26 | `audio/adhkar/sleep/03-protection-on-the-day-of-resurrection-3x.mp3` | Protection on the Day of Resurrection (3x) | اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَا… | Sunan Abi Dawud 5045 (Sahih) |
| 27 | `audio/adhkar/waking/01-upon-waking-up-from-sleep.mp3` | Upon Waking Up From Sleep | الْحَمْدُ لِلَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا … | Sahih Bukhari 6312 |
| 28 | `audio/adhkar/waking/02-gratitude-for-health-returning-of-soul.mp3` | Gratitude for Health & Returning of Soul | الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي فِي جَسَدِي،… | Jami' at-Tirmidhi 3401 (Hasan) |
| 29 | `audio/adhkar/waking/03-waking-up-during-the-night-guaranteed.mp3` | Waking Up During the Night (Guaranteed Acceptance) | لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ ل… | Sahih Bukhari 1154 |
| 30 | `audio/adhkar/waking/04-supplication-after-completing-wudu.mp3` | Supplication After Completing Wudu | أَشْهَدُ أَنْ لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ… | Sahih Muslim 234 · Tirmidhi 55 |
| 31 | `audio/adhkar/waking/05-supplication-after-the-adhan.mp3` | Supplication After the Adhan | اللَّهُمَّ رَبَّ هَذِهِ الدَّعْوَةِ التَّامَّةِ،… | Sahih Bukhari 614 |
| 32 | `audio/adhkar/waking/06-expiation-of-a-gathering-kaffarat-al.mp3` | Expiation of a Gathering (Kaffarat al-Majlis) | سُبْحَانَكَ اللَّهُمَّ وَبِحَمْدِكَ، أَشْهَدُ أَ… | Sunan Abi Dawud 4859 · Tirmidhi 3433 |

### Masnoon Duas (`audio/duas/`)
| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/duas/01-before-eating.mp3` | Before Eating | بِسْمِ اللَّهِ وَعَلَى بَرَكَةِ اللَّهِ | Sunan Abi Dawud 3767 |
| 2 | `audio/duas/02-after-eating.mp3` | After Eating | الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا… | Sunan Abi Dawud 3850 |
| 3 | `audio/duas/03-leaving-home.mp3` | Leaving Home | بِسْمِ اللَّهِ تَوَكَّلْتُ عَلَى اللَّهِ، لَا حَ… | Sunan Abi Dawud 5095 |
| 4 | `audio/duas/04-dua-for-travel.mp3` | Dua for Travel | سُبْحَانَ الَّذِي سَخَّرَ لَنَا هَذَا وَمَا كُنَ… | Sahih Muslim 1342 |
| 5 | `audio/duas/05-entering-the-mosque.mp3` | Entering the Mosque | اللَّهُمَّ افْتَحْ لِي أَبْوَابَ رَحْمَتِكَ | Sahih Muslim 713 |
| 6 | `audio/duas/06-leaving-the-mosque.mp3` | Leaving the Mosque | اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ فَضْلِكَ | Sahih Muslim 713 |
| 7 | `audio/duas/07-beneficial-knowledge-provision-after-fajr.mp3` | Beneficial Knowledge & Provision (After Fajr) | اللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا، و… | Sunan Ibn Majah 925 |
| 8 | `audio/duas/08-comprehensive-quranic-dua.mp3` | Comprehensive Quranic Dua | رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً وَفِي ال… | Quran 2:201 & Sahih Bukhari 6389 |
| 9 | `audio/duas/09-dua-for-parents.mp3` | Dua for Parents | رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا | Quran 17:24 |
| 10 | `audio/duas/10-dua-in-distress.mp3` | Dua in Distress | لَا إِلَهَ إِلَّا أَنْتَ سُبْحَانَكَ إِنِّي كُنْ… | Quran 21:87 & Tirmidhi 3505 |
| 11 | `audio/duas/11-steadfastness-of-heart.mp3` | Steadfastness of Heart | يَا مُقَلِّبَ الْقُلُوبِ ثَبِّتْ قَلْبِي عَلَى د… | Jami' at-Tirmidhi 2140 |
| 12 | `audio/duas/12-increase-in-knowledge.mp3` | Increase in Knowledge | رَبِّ زِدْنِي عِلْمًا | Quran 20:114 |
| 13 | `audio/duas/13-dua-for-healing-the-sick.mp3` | Dua for Healing the Sick | اللَّهُمَّ رَبَّ النَّاسِ أَذْهِبِ الْبَاسَ، اشْ… | Sahih Bukhari 5743 |
| 14 | `audio/duas/14-refuge-from-anxiety-grief-debt.mp3` | Refuge from Anxiety, Grief & Debt | اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَا… | Sahih Bukhari 6369 |
| 15 | `audio/duas/15-when-it-rains.mp3` | When It Rains | اللَّهُمَّ صَيِّبًا نَافِعًا | Sahih Bukhari 1032 |
| 16 | `audio/duas/16-dua-of-laylat-al-qadr-pardon.mp3` | Dua of Laylat al-Qadr & Pardon | اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ فَا… | Jami' at-Tirmidhi 3513 |
| 17 | `audio/duas/17-entering-home.mp3` | Entering Home | بِسْمِ اللَّهِ وَلَجْنَا، وَبِسْمِ اللَّهِ خَرَج… | Sunan Abi Dawud 5096 |
| 18 | `audio/duas/18-dua-for-ease-in-all-affairs.mp3` | Dua for Ease in All Affairs | اللَّهُمَّ لَا سَهْلَ إِلَّا مَا جَعَلْتَهُ سَهْ… | Sahih Ibn Hibban 974 |
| 19 | `audio/duas/19-quranic-dua-for-righteous-family.mp3` | Quranic Dua for Righteous Family | رَبَّنَا هَبْ لَنَا مِنْ أَزْوَاجِنَا وَذُرِّيَّ… | Quran 25:74 |

### Authentic Hadiths (`audio/hadith/` — 65 Tracks)
<details>
<summary>Expand all 65 Hadiths</summary>

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/hadith/01-whoever-sends-blessings-upon-me-once-allah.mp3` | Whoever sends blessings upon me once, Allah sends blessings upon him ten | مَنْ صَلَّى عَلَيَّ وَاحِدَةً صَلَّى اللَّهُ عَل… | Sahih Muslim 408 |
| 2 | `audio/hadith/02-actions-are-judged-only-by-intentions-and.mp3` | Actions are judged only by intentions, and every person shall have only  | إِنَّمَا الأَعْمَالُ بِالنِّيَّاتِ، وَإِنَّمَا ل… | Sahih Bukhari 1 · Muslim 1907 |
| 3 | `audio/hadith/03-none-of-you-truly-believes-until-i-am-more.mp3` | None of you truly believes until I am more beloved to him than his fathe | لاَ يُؤْمِنُ أَحَدُكُمْ حَتَّى أَكُونَ أَحَبَّ إ… | Sahih Bukhari 15 · Muslim 44 |
| 4 | `audio/hadith/04-the-merciful-are-shown-mercy-by-the-most.mp3` | The merciful are shown mercy by the Most Merciful | الرَّاحِمُونَ يَرْحَمُهُمُ الرَّحْمَنُ، ارْحَمُو… | Jami' at-Tirmidhi 1924 |
| 5 | `audio/hadith/05-indeed-i-was-sent-solely-to-perfect-noble.mp3` | Indeed, I was sent solely to perfect noble moral character | إِنَّمَا بُعِثْتُ لِأُتَمِّمَ صَالِحَ الْأَخْلَا… | Musnad Ahmad 8952 · Al-Adab al-Mufrad 273 |
| 6 | `audio/hadith/06-the-best-of-you-are-those-who-are-best-to.mp3` | The best of you are those who are best to their families, and I am the b | خَيْرُكُمْ خَيْرُكُمْ لِأَهْلِهِ، وَأَنَا خَيْرُ… | Jami' at-Tirmidhi 3895 |
| 7 | `audio/hadith/07-the-best-among-you-are-those-who-learn-the.mp3` | The best among you are those who learn the Quran and teach it | خَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ | Sahih Bukhari 5027 |
| 8 | `audio/hadith/08-the-closest-of-people-to-me-on-the-day-of.mp3` | The closest of people to me on the Day of Resurrection will be those who | أَوْلَى النَّاسِ بِي يَوْمَ الْقِيَامَةِ أَكْثَر… | Jami' at-Tirmidhi 484 |
| 9 | `audio/hadith/09-two-words-are-light-on-the-tongue-heavy-on.mp3` | Two words are light on the tongue, heavy on the Scale, and beloved to th | كَلِمَتَانِ خَفِيفَتَانِ عَلَى اللِّسَانِ، ثَقِي… | Sahih Bukhari 6406 · Muslim 2694 |
| 10 | `audio/hadith/10-a-true-muslim-is-one-from-whose-tongue-and.mp3` | A true Muslim is one from whose tongue and hand others are safe | الْمُسْلِمُ مَنْ سَلِمَ الْمُسْلِمُونَ مِنْ لِسَ… | Sahih Bukhari 10 · Muslim 40 |
| 11 | `audio/hadith/11-none-of-you-truly-believes-until-he-loves-for.mp3` | None of you truly believes until he loves for his brother what he loves  | لاَ يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لأَخِيهِ … | Sahih Bukhari 13 · Muslim 45 |
| 12 | `audio/hadith/12-your-smile-in-the-face-of-your-brother-is-an.mp3` | Your smile in the face of your brother is an act of charity | تَبَسُّمُكَ فِي وَجْهِ أَخِيكَ لَكَ صَدَقَةٌ | Jami' at-Tirmidhi 1956 |
| 13 | `audio/hadith/13-be-in-this-world-as-if-you-were-a-stranger-or.mp3` | Be in this world as if you were a stranger or a traveler passing along a | كُنْ فِي الدُّنْيَا كَأَنَّكَ غَرِيبٌ أَوْ عَابِ… | Sahih Bukhari 6416 |
| 14 | `audio/hadith/14-whoever-treads-a-path-seeking-knowledge-allah.mp3` | Whoever treads a path seeking knowledge, Allah makes easy for him a path | مَنْ سَلَكَ طَرِيقًا يَلْتَمِسُ فِيهِ عِلْمًا سَ… | Sahih Muslim 2699 |
| 15 | `audio/hadith/15-whoever-relieves-a-believers-distress-in-this.mp3` | Whoever relieves a believer's distress in this world, Allah will relieve | مَنْ نَفَّسَ عَنْ مُؤْمِنٍ كُرْبَةً مِنْ كُرَبِ … | Sahih Muslim 2699 |
| 16 | `audio/hadith/16-the-strong-person-is-not-the-one-who.mp3` | The strong person is not the one who overcomes others in wrestling | لَيْسَ الشَّدِيدُ بِالصُّرَعَةِ، إِنَّمَا الشَّد… | Sahih Bukhari 6114 · Muslim 2609 |
| 17 | `audio/hadith/17-the-most-beloved-deeds-to-allah-are-those.mp3` | The most beloved deeds to Allah are those done consistently, even if sma | أَحَبُّ الأَعْمَالِ إِلَى اللَّهِ أَدْوَمُهَا وَ… | Sahih Bukhari 6464 · Muslim 782 |
| 18 | `audio/hadith/18-charity-never-decreases-wealth-and-allah-only.mp3` | Charity never decreases wealth, and Allah only increases a servant in ho | مَا نَقَصَتْ صَدَقَةٌ مِنْ مَالٍ، وَمَا زَادَ ال… | Sahih Muslim 2588 |
| 19 | `audio/hadith/19-wondrous-is-the-affair-of-the-believer-for.mp3` | Wondrous is the affair of the believer, for all his affairs are good: if | عَجَبًا لِأَمْرِ الْمُؤْمِنِ، إِنَّ أَمْرَهُ كُل… | Sahih Muslim 2999 |
| 20 | `audio/hadith/20-the-true-miser-is-the-one-in-whose-presence-i.mp3` | The true miser is the one in whose presence I am mentioned and he does n | الْبَخِيلُ الَّذِي مَنْ ذُكِرْتُ عِنْدَهُ فَلَمْ… | Jami' at-Tirmidhi 3546 |
| 21 | `audio/hadith/21-supplication-dua-is-the-very-essence-of.mp3` | Supplication (Dua) is the very essence of worship | الدُّعَاءُ هُوَ الْعِبَادَةُ | Sunan Abi Dawud 1479 · Tirmidhi 2969 |
| 22 | `audio/hadith/22-a-good-kind-word-is-charity.mp3` | A good, kind word is charity | الْكَلِمَةُ الطَّيِّبَةُ صَدَقَةٌ | Sahih Bukhari 2989 · Muslim 1009 |
| 23 | `audio/hadith/23-make-things-easy-and-do-not-make-them.mp3` | Make things easy and do not make them difficult | يَسِّرُوا وَلاَ تُعَسِّرُوا، وَبَشِّرُوا وَلاَ ت… | Sahih Bukhari 69 · Muslim 1734 |
| 24 | `audio/hadith/24-whomever-allah-intends-goodness-for-he-grants.mp3` | Whomever Allah intends goodness for, He grants him deep understanding of | مَنْ يُرِدِ اللَّهُ بِهِ خَيْرًا يُفَقِّهْهُ فِي… | Sahih Bukhari 71 · Muslim 1037 |
| 25 | `audio/hadith/25-purity-is-half-of-faith-alhamdulillah-fills.mp3` | Purity is half of faith, Alhamdulillah fills the Scale, and SubhanAllah  | الطُّهُورُ شَطْرُ الْإِيمَانِ، وَالْحَمْدُ لِلَّ… | Sahih Muslim 223 |
| 26 | `audio/hadith/26-part-of-the-perfection-of-ones-islam-is.mp3` | Part of the perfection of one's Islam is leaving alone that which does n | مِنْ حُسْنِ إِسْلَامِ الْمَرْءِ تَرْكُهُ مَا لَا… | Jami' at-Tirmidhi 2317 |
| 27 | `audio/hadith/27-fear-allah-wherever-you-are-follow-a-bad-deed.mp3` | Fear Allah wherever you are, follow a bad deed with a good deed to erase | اتَّقِ اللَّهَ حَيْثُمَا كُنْتَ، وَأَتْبِعِ السَ… | Jami' at-Tirmidhi 1987 |
| 28 | `audio/hadith/28-do-not-envy-one-another-do-not-hate-one.mp3` | Do not envy one another, do not hate one another, do not turn away from  | لَا تَحَاسَدُوا، وَلَا تَبَاغَضُوا، وَلَا تَدَاب… | Sahih Muslim 2564 |
| 29 | `audio/hadith/29-allah-will-not-show-mercy-to-one-who-does-not.mp3` | Allah will not show mercy to one who does not show mercy to people | لَا يَرْحَمُ اللَّهُ مَنْ لَا يَرْحَمُ النَّاسَ | Sahih Bukhari 7376 · Muslim 2319 |
| 30 | `audio/hadith/30-indeed-allah-does-not-look-at-your.mp3` | Indeed, Allah does not look at your appearances or wealth, but He looks  | إِنَّ اللَّهَ لَا يَنْظُرُ إِلَى صُوَرِكُمْ وَأَ… | Sahih Muslim 2564 |
| 31 | `audio/hadith/31-indeed-among-the-best-of-your-days-is-friday.mp3` | Indeed, among the best of your days is Friday | إِنَّ مِنْ أَفْضَلِ أَيَّامِكُمْ يَوْمَ الْجُمُع… | Sunan Abi Dawud 1047 |
| 32 | `audio/hadith/32-seeking-knowledge-is-an-obligation-upon-every.mp3` | Seeking knowledge is an obligation upon every Muslim | طَلَبُ الْعِلْمِ فَرِيضَةٌ عَلَى كُلِّ مُسْلِمٍ | Sunan Ibn Majah 224 |
| 33 | `audio/hadith/33-the-closest-a-servant-comes-to-his-lord-is.mp3` | The closest a servant comes to his Lord is while prostrating, so increas | أَقْرَبُ مَا يَكُونُ الْعَبْدُ مِنْ رَبِّهِ وَهُ… | Sahih Muslim 482 |
| 34 | `audio/hadith/34-modesty-haya-is-a-branch-of-faith.mp3` | Modesty (Haya) is a branch of faith | الْحَيَاءُ شُعْبَةٌ مِنَ الْإِيمَانِ | Sahih Bukhari 9 · Muslim 35 |
| 35 | `audio/hadith/35-the-best-of-people-are-those-who-are-most.mp3` | The best of people are those who are most beneficial to people | خَيْرُ النَّاسِ أَنْفَعُهُمْ لِلنَّاسِ | Al-Mu'jam al-Awsat 5787 |
| 36 | `audio/hadith/36-say-i-believe-in-allah-and-then-remain.mp3` | Say: I believe in Allah, and then remain steadfast | قُلْ آمَنْتُ بِاللَّهِ ثُمَّ اسْتَقِمْ | Sahih Muslim 38 |
| 37 | `audio/hadith/37-whoever-fasts-ramadan-out-of-faith-and.mp3` | Whoever fasts Ramadan out of faith and seeking reward, his previous sins | مَنْ صَامَ رَمَضَانَ إِيمَانًا وَاحْتِسَابًا غُف… | Sahih Bukhari 38 · Muslim 760 |
| 38 | `audio/hadith/38-whoever-believes-in-allah-and-the-last-day.mp3` | Whoever believes in Allah and the Last Day should speak good or remain s | مَنْ كَانَ يُؤْمِنُ بِاللَّهِ وَالْيَوْمِ الْآخِ… | Sahih Bukhari 6018 · Muslim 47 |
| 39 | `audio/hadith/39-no-muslim-plants-a-tree-or-sows-a-seed-from.mp3` | No Muslim plants a tree or sows a seed from which a bird, human, or anim | مَا مِنْ مُسْلِمٍ يَغْرِسُ غَرْسًا أَوْ يَزْرَعُ… | Sahih Bukhari 2320 · Muslim 1553 |
| 40 | `audio/hadith/40-indeed-allah-has-angels-who-travel-throughout.mp3` | Indeed, Allah has angels who travel throughout the earth conveying to me | إِنَّ لِلَّهِ مَلَائِكَةً سَيَّاحِينَ فِي الْأَر… | Sunan an-Nasa'i 1282 |
| 41 | `audio/hadith/41-a-man-asked-the-messenger-of-allah-who-is.mp3` | A man asked the Messenger of Allah ﷺ: "Who is most deserving of my good  | جَاءَ رَجُلٌ إِلَى رَسُولِ اللَّهِ ﷺ فَقَالَ: مَ… | Sahih Bukhari 5971 · Muslim 2548 |
| 42 | `audio/hadith/42-the-pleasure-of-the-lord-lies-in-the-pleasure.mp3` | The pleasure of the Lord lies in the pleasure of the parent, and the dis | رِضَا الرَّبِّ فِي رِضَا الْوَالِدِ، وَسَخَطُ ال… | Jami' at-Tirmidhi 1899 |
| 43 | `audio/hadith/43-whoever-wishes-for-his-provision-to-be.mp3` | Whoever wishes for his provision to be expanded and his lifespan blessed | مَنْ أَحَبَّ أَنْ يُبْسَطَ لَهُ فِي رِزْقِهِ، وَ… | Sahih Bukhari 5986 · Muslim 2557 |
| 44 | `audio/hadith/44-islam-is-built-upon-five-pillars-testifying.mp3` | Islam is built upon five pillars: testifying that none has the right to  | بُنِيَ الإِسْلاَمُ عَلَى خَمْسٍ: شَهَادَةِ أَنْ … | Sahih Bukhari 8 · Muslim 16 |
| 45 | `audio/hadith/45-the-religion-is-sincerity-and-sincere-well.mp3` | The religion is sincerity and sincere well-wishing—to Allah, His Book, H | الدِّينُ النَّصِيحَةُ، قُلْنَا: لِمَنْ؟ قَالَ: ل… | Sahih Muslim 55 |
| 46 | `audio/hadith/46-truly-in-the-body-there-is-a-morsel-of-flesh.mp3` | Truly, in the body there is a morsel of flesh | أَلَا وَإِنَّ فِي الْجَسَدِ مُضْغَةً، إِذَا صَلَ… | Sahih Bukhari 52 · Muslim 1599 |
| 47 | `audio/hadith/47-be-mindful-of-allah-and-he-will-protect-you.mp3` | Be mindful of Allah and He will protect you | احْفَظِ اللَّهَ يَحْفَظْكَ، احْفَظِ اللَّهَ تَجِ… | Jami' at-Tirmidhi 2516 |
| 48 | `audio/hadith/48-by-allah-i-seek-allahs-forgiveness-and-turn.mp3` | By Allah, I seek Allah's forgiveness and turn to Him in repentance more  | وَاللَّهِ إِنِّي لَأَسْتَغْفِرُ اللَّهَ وَأَتُوب… | Sahih Bukhari 6307 |
| 49 | `audio/hadith/49-every-child-of-adam-makes-mistakes-and-the.mp3` | Every child of Adam makes mistakes, and the best of those who err are th | كُلُّ ابْنِ آدَمَ خَطَّاءٌ، وَخَيْرُ الْخَطَّائِ… | Jami' at-Tirmidhi 2499 · Ibn Majah 4251 |
| 50 | `audio/hadith/50-indeed-allah-extends-his-mercy-by-night-so.mp3` | Indeed, Allah extends His mercy by night so the sinner of the day may re | إِنَّ اللَّهَ عَزَّ وَجَلَّ يَبْسُطُ يَدَهُ بِال… | Sahih Muslim 2759 |
| 51 | `audio/hadith/51-hadith-qudsi-i-am-as-my-servant-thinks-of-me.mp3` | (Hadith Qudsi) I am as My servant thinks of Me, and I am with him whenev | أَنَا عِنْدَ ظَنِّ عَبْدِي بِي، وَأَنَا مَعَهُ إ… | Sahih Bukhari 7405 · Muslim 2675 |
| 52 | `audio/hadith/52-the-five-daily-prayers-from-one-friday-to-the.mp3` | The five daily prayers, from one Friday to the next, and from one Ramada | الصَّلَوَاتُ الْخَمْسُ، وَالْجُمُعَةُ إِلَى الْج… | Sahih Muslim 233 |
| 53 | `audio/hadith/53-recite-the-quran-for-on-the-day-of.mp3` | Recite the Quran, for on the Day of Resurrection it will come as an inte | اقْرَءُوا الْقُرْآنَ فَإِنَّهُ يَأْتِي يَوْمَ ال… | Sahih Muslim 804 |
| 54 | `audio/hadith/54-when-a-person-dies-their-deeds-end-except-for.mp3` | When a person dies, their deeds end except for three: ongoing charity (S | إِذَا مَاتَ الإِنْسَانُ انْقَطَعَ عَمَلُهُ إِلَّ… | Sahih Muslim 1631 |
| 55 | `audio/hadith/55-adhere-to-truthfulness-for-truthfulness-leads.mp3` | Adhere to truthfulness, for truthfulness leads to righteousness, and rig | عَلَيْكُمْ بِالصِّدْقِ، فَإِنَّ الصِّدْقَ يَهْدِ… | Sahih Bukhari 6094 · Muslim 2607 |
| 56 | `audio/hadith/56-nothing-will-be-heavier-on-the-believers.mp3` | Nothing will be heavier on the believer's Scale on the Day of Resurrecti | مَا شَيْءٌ أَثْقَلُ فِي مِيزَانِ الْمُؤْمِنِ يَو… | Jami' at-Tirmidhi 2002 |
| 57 | `audio/hadith/57-indeed-gentleness-is-not-found-in-anything.mp3` | Indeed, gentleness is not found in anything except that it adorns it, an | إِنَّ الرِّفْقَ لَا يَكُونُ فِي شَيْءٍ إِلَّا زَ… | Sahih Muslim 2594 |
| 58 | `audio/hadith/58-the-parable-of-the-believers-in-their-mutual.mp3` | The parable of the believers in their mutual affection, mercy, and compa | مَثَلُ الْمُؤْمِنِينَ فِي تَوَادِّهِمْ وَتَرَاحُ… | Sahih Bukhari 6011 · Muslim 2586 |
| 59 | `audio/hadith/59-i-and-the-one-who-cares-for-an-orphan-will-be.mp3` | I and the one who cares for an orphan will be together in Paradise like  | أَنَا وَكَافِلُ الْيَتِيمِ فِي الْجَنَّةِ هَكَذَ… | Sahih Bukhari 5304 |
| 60 | `audio/hadith/60-there-should-be-neither-harming-nor.mp3` | There should be neither harming nor reciprocating harm | لَا ضَرَرَ وَلَا ضِرَارَ | Sunan Ibn Majah 2340 · Muwatta Malik |
| 61 | `audio/hadith/61-convey-from-me-even-if-it-is-just-a-single.mp3` | Convey from me, even if it is just a single verse | بَلِّغُوا عَنِّي وَلَوْ آيَةً | Sahih Bukhari 3461 |
| 62 | `audio/hadith/62-true-richness-is-not-having-many-possessions.mp3` | True richness is not having many possessions, but true richness is conte | لَيْسَ الْغِنَى عَنْ كَثْرَةِ الْعَرَضِ، وَلَكِن… | Sahih Bukhari 6446 · Muslim 1051 |
| 63 | `audio/hadith/63-every-single-one-of-you-is-a-shepherd-and.mp3` | Every single one of you is a shepherd, and every single one of you is re | كُلُّكُمْ رَاعٍ وَكُلُّكُمْ مَسْئُولٌ عَنْ رَعِي… | Sahih Bukhari 893 · Muslim 1829 |
| 64 | `audio/hadith/64-whoever-says-subhanallahi-wa-bihamdihi-one.mp3` | Whoever says "SubhanAllahi wa bihamdihi" one hundred times in a day will | مَنْ قَالَ سُبْحَانَ اللَّهِ وَبِحَمْدِهِ فِي يَ… | Sahih Bukhari 6405 · Muslim 2691 |
| 65 | `audio/hadith/65-ubayy-ibn-kab-ra-asked-shall-i-devote-all-of.mp3` | Ubayy ibn Ka'b (RA) asked: "Shall I devote all of my supplication time t | قَالَ أُبَيٌّ: أَجْعَلُ لَكَ صَلَاتِي كُلَّهَا؟ … | Jami' at-Tirmidhi 2457 |

</details>

### 99 Names of Allah (`audio/asma-ul-husna/` — 99 Tracks)
<details>
<summary>Expand all 99 Names of Allah (001–099)</summary>

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/asma-ul-husna/001-ar-rahman.mp3` | Ar-Rahman | الرَّحْمَنُ | Al-Asma al-Husna (99 Names of Allah) |
| 2 | `audio/asma-ul-husna/002-ar-rahim.mp3` | Ar-Rahim | الرَّحِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 3 | `audio/asma-ul-husna/003-al-malik.mp3` | Al-Malik | الْمَلِكُ | Al-Asma al-Husna (99 Names of Allah) |
| 4 | `audio/asma-ul-husna/004-al-quddus.mp3` | Al-Quddus | الْقُدُّوسُ | Al-Asma al-Husna (99 Names of Allah) |
| 5 | `audio/asma-ul-husna/005-as-salam.mp3` | As-Salam | السَّلَامُ | Al-Asma al-Husna (99 Names of Allah) |
| 6 | `audio/asma-ul-husna/006-al-mumin.mp3` | Al-Mu'min | الْمُؤْمِنُ | Al-Asma al-Husna (99 Names of Allah) |
| 7 | `audio/asma-ul-husna/007-al-muhaymin.mp3` | Al-Muhaymin | الْمُهَيْمِنُ | Al-Asma al-Husna (99 Names of Allah) |
| 8 | `audio/asma-ul-husna/008-al-aziz.mp3` | Al-Aziz | الْعَزِيزُ | Al-Asma al-Husna (99 Names of Allah) |
| 9 | `audio/asma-ul-husna/009-al-jabbar.mp3` | Al-Jabbar | الْجَبَّارُ | Al-Asma al-Husna (99 Names of Allah) |
| 10 | `audio/asma-ul-husna/010-al-mutakabbir.mp3` | Al-Mutakabbir | الْمُتَكَبِّرُ | Al-Asma al-Husna (99 Names of Allah) |
| 11 | `audio/asma-ul-husna/011-al-khaliq.mp3` | Al-Khaliq | الْخَالِقُ | Al-Asma al-Husna (99 Names of Allah) |
| 12 | `audio/asma-ul-husna/012-al-bari.mp3` | Al-Bari | الْبَارِئُ | Al-Asma al-Husna (99 Names of Allah) |
| 13 | `audio/asma-ul-husna/013-al-musawwir.mp3` | Al-Musawwir | الْمُصَوِّرُ | Al-Asma al-Husna (99 Names of Allah) |
| 14 | `audio/asma-ul-husna/014-al-ghaffar.mp3` | Al-Ghaffar | الْغَفَّارُ | Al-Asma al-Husna (99 Names of Allah) |
| 15 | `audio/asma-ul-husna/015-al-qahhar.mp3` | Al-Qahhar | الْقَهَّارُ | Al-Asma al-Husna (99 Names of Allah) |
| 16 | `audio/asma-ul-husna/016-al-wahhab.mp3` | Al-Wahhab | الْوَهَّابُ | Al-Asma al-Husna (99 Names of Allah) |
| 17 | `audio/asma-ul-husna/017-ar-razzaq.mp3` | Ar-Razzaq | الرَّزَّاقُ | Al-Asma al-Husna (99 Names of Allah) |
| 18 | `audio/asma-ul-husna/018-al-fattah.mp3` | Al-Fattah | الْفَتَّاحُ | Al-Asma al-Husna (99 Names of Allah) |
| 19 | `audio/asma-ul-husna/019-al-alim.mp3` | Al-Alim | الْعَلِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 20 | `audio/asma-ul-husna/020-al-qabid.mp3` | Al-Qabid | الْقَابِضُ | Al-Asma al-Husna (99 Names of Allah) |
| 21 | `audio/asma-ul-husna/021-al-basit.mp3` | Al-Basit | الْبَاسِطُ | Al-Asma al-Husna (99 Names of Allah) |
| 22 | `audio/asma-ul-husna/022-al-khafid.mp3` | Al-Khafid | الْخَافِضُ | Al-Asma al-Husna (99 Names of Allah) |
| 23 | `audio/asma-ul-husna/023-ar-rafi.mp3` | Ar-Rafi | الرَّافِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 24 | `audio/asma-ul-husna/024-al-muizz.mp3` | Al-Mu'izz | الْمُعِزُّ | Al-Asma al-Husna (99 Names of Allah) |
| 25 | `audio/asma-ul-husna/025-al-mudhill.mp3` | Al-Mudhill | الْمُذِلُّ | Al-Asma al-Husna (99 Names of Allah) |
| 26 | `audio/asma-ul-husna/026-as-sami.mp3` | As-Sami | السَّمِيعُ | Al-Asma al-Husna (99 Names of Allah) |
| 27 | `audio/asma-ul-husna/027-al-basir.mp3` | Al-Basir | الْبَصِيرُ | Al-Asma al-Husna (99 Names of Allah) |
| 28 | `audio/asma-ul-husna/028-al-hakam.mp3` | Al-Hakam | الْحَكَمُ | Al-Asma al-Husna (99 Names of Allah) |
| 29 | `audio/asma-ul-husna/029-al-adl.mp3` | Al-Adl | الْعَدْلُ | Al-Asma al-Husna (99 Names of Allah) |
| 30 | `audio/asma-ul-husna/030-al-latif.mp3` | Al-Latif | اللَّطِيفُ | Al-Asma al-Husna (99 Names of Allah) |
| 31 | `audio/asma-ul-husna/031-al-khabir.mp3` | Al-Khabir | الْخَبِيرُ | Al-Asma al-Husna (99 Names of Allah) |
| 32 | `audio/asma-ul-husna/032-al-halim.mp3` | Al-Halim | الْحَلِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 33 | `audio/asma-ul-husna/033-al-azim.mp3` | Al-Azim | الْعَظِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 34 | `audio/asma-ul-husna/034-al-ghafur.mp3` | Al-Ghafur | الْغَفُورُ | Al-Asma al-Husna (99 Names of Allah) |
| 35 | `audio/asma-ul-husna/035-ash-shakur.mp3` | Ash-Shakur | الشَّكُورُ | Al-Asma al-Husna (99 Names of Allah) |
| 36 | `audio/asma-ul-husna/036-al-ali.mp3` | Al-Ali | الْعَلِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 37 | `audio/asma-ul-husna/037-al-kabir.mp3` | Al-Kabir | الْكَبِيرُ | Al-Asma al-Husna (99 Names of Allah) |
| 38 | `audio/asma-ul-husna/038-al-hafiz.mp3` | Al-Hafiz | الْحَفِيظُ | Al-Asma al-Husna (99 Names of Allah) |
| 39 | `audio/asma-ul-husna/039-al-muqit.mp3` | Al-Muqit | الْمُقِيتُ | Al-Asma al-Husna (99 Names of Allah) |
| 40 | `audio/asma-ul-husna/040-al-hasib.mp3` | Al-Hasib | الْحَسِيبُ | Al-Asma al-Husna (99 Names of Allah) |
| 41 | `audio/asma-ul-husna/041-al-jalil.mp3` | Al-Jalil | الْجَلِيلُ | Al-Asma al-Husna (99 Names of Allah) |
| 42 | `audio/asma-ul-husna/042-al-karim.mp3` | Al-Karim | الْكَرِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 43 | `audio/asma-ul-husna/043-ar-raqib.mp3` | Ar-Raqib | الرَّقِيبُ | Al-Asma al-Husna (99 Names of Allah) |
| 44 | `audio/asma-ul-husna/044-al-mujib.mp3` | Al-Mujib | الْمُجِيبُ | Al-Asma al-Husna (99 Names of Allah) |
| 45 | `audio/asma-ul-husna/045-al-wasi.mp3` | Al-Wasi | الْوَاسِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 46 | `audio/asma-ul-husna/046-al-hakim.mp3` | Al-Hakim | الْحَكِيمُ | Al-Asma al-Husna (99 Names of Allah) |
| 47 | `audio/asma-ul-husna/047-al-wadud.mp3` | Al-Wadud | الْوَدُودُ | Al-Asma al-Husna (99 Names of Allah) |
| 48 | `audio/asma-ul-husna/048-al-majid.mp3` | Al-Majid | الْمَجِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 49 | `audio/asma-ul-husna/049-al-baith.mp3` | Al-Ba'ith | الْبَاعِثُ | Al-Asma al-Husna (99 Names of Allah) |
| 50 | `audio/asma-ul-husna/050-ash-shahid.mp3` | Ash-Shahid | الشَّهِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 51 | `audio/asma-ul-husna/051-al-haqq.mp3` | Al-Haqq | الْحَقُّ | Al-Asma al-Husna (99 Names of Allah) |
| 52 | `audio/asma-ul-husna/052-al-wakil.mp3` | Al-Wakil | الْوَكِيلُ | Al-Asma al-Husna (99 Names of Allah) |
| 53 | `audio/asma-ul-husna/053-al-qawiyy.mp3` | Al-Qawiyy | الْقَوِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 54 | `audio/asma-ul-husna/054-al-matin.mp3` | Al-Matin | الْمَتِينُ | Al-Asma al-Husna (99 Names of Allah) |
| 55 | `audio/asma-ul-husna/055-al-waliyy.mp3` | Al-Waliyy | الْوَلِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 56 | `audio/asma-ul-husna/056-al-hamid.mp3` | Al-Hamid | الْحَمِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 57 | `audio/asma-ul-husna/057-al-muhsi.mp3` | Al-Muhsi | الْمُحْصِي | Al-Asma al-Husna (99 Names of Allah) |
| 58 | `audio/asma-ul-husna/058-al-mubdi.mp3` | Al-Mubdi | الْمُبْدِئُ | Al-Asma al-Husna (99 Names of Allah) |
| 59 | `audio/asma-ul-husna/059-al-muid.mp3` | Al-Mu'id | الْمُعِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 60 | `audio/asma-ul-husna/060-al-muhyi.mp3` | Al-Muhyi | الْمُحْيِي | Al-Asma al-Husna (99 Names of Allah) |
| 61 | `audio/asma-ul-husna/061-al-mumit.mp3` | Al-Mumit | الْمُمِيتُ | Al-Asma al-Husna (99 Names of Allah) |
| 62 | `audio/asma-ul-husna/062-al-hayy.mp3` | Al-Hayy | الْحَيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 63 | `audio/asma-ul-husna/063-al-qayyum.mp3` | Al-Qayyum | الْقَيُّومُ | Al-Asma al-Husna (99 Names of Allah) |
| 64 | `audio/asma-ul-husna/064-al-wajid.mp3` | Al-Wajid | الْوَاجِدُ | Al-Asma al-Husna (99 Names of Allah) |
| 65 | `audio/asma-ul-husna/065-al-majid.mp3` | Al-Majid | الْمَاجِدُ | Al-Asma al-Husna (99 Names of Allah) |
| 66 | `audio/asma-ul-husna/066-al-wahid.mp3` | Al-Wahid | الْوَاحِدُ | Al-Asma al-Husna (99 Names of Allah) |
| 67 | `audio/asma-ul-husna/067-al-ahad.mp3` | Al-Ahad | الْأَحَدُ | Al-Asma al-Husna (99 Names of Allah) |
| 68 | `audio/asma-ul-husna/068-as-samad.mp3` | As-Samad | الصَّمَدُ | Al-Asma al-Husna (99 Names of Allah) |
| 69 | `audio/asma-ul-husna/069-al-qadir.mp3` | Al-Qadir | الْقَادِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 70 | `audio/asma-ul-husna/070-al-muqtadir.mp3` | Al-Muqtadir | الْمُقْتَدِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 71 | `audio/asma-ul-husna/071-al-muqaddim.mp3` | Al-Muqaddim | الْمُقَدِّمُ | Al-Asma al-Husna (99 Names of Allah) |
| 72 | `audio/asma-ul-husna/072-al-muakhkhir.mp3` | Al-Mu'akhkhir | الْمُؤَخِّرُ | Al-Asma al-Husna (99 Names of Allah) |
| 73 | `audio/asma-ul-husna/073-al-awwal.mp3` | Al-Awwal | الْأَوَّلُ | Al-Asma al-Husna (99 Names of Allah) |
| 74 | `audio/asma-ul-husna/074-al-akhir.mp3` | Al-Akhir | الْآخِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 75 | `audio/asma-ul-husna/075-az-zahir.mp3` | Az-Zahir | الظَّاهِرُ | Al-Asma al-Husna (99 Names of Allah) |
| 76 | `audio/asma-ul-husna/076-al-batin.mp3` | Al-Batin | الْبَاطِنُ | Al-Asma al-Husna (99 Names of Allah) |
| 77 | `audio/asma-ul-husna/077-al-wali.mp3` | Al-Wali | الْوَالِي | Al-Asma al-Husna (99 Names of Allah) |
| 78 | `audio/asma-ul-husna/078-al-mutaali.mp3` | Al-Muta'ali | الْمُتَعَالِي | Al-Asma al-Husna (99 Names of Allah) |
| 79 | `audio/asma-ul-husna/079-al-barr.mp3` | Al-Barr | الْبَرُّ | Al-Asma al-Husna (99 Names of Allah) |
| 80 | `audio/asma-ul-husna/080-at-tawwab.mp3` | At-Tawwab | التَّوَّابُ | Al-Asma al-Husna (99 Names of Allah) |
| 81 | `audio/asma-ul-husna/081-al-muntaqim.mp3` | Al-Muntaqim | الْمُنْتَقِمُ | Al-Asma al-Husna (99 Names of Allah) |
| 82 | `audio/asma-ul-husna/082-al-afuww.mp3` | Al-Afuww | الْعَفُوُّ | Al-Asma al-Husna (99 Names of Allah) |
| 83 | `audio/asma-ul-husna/083-ar-rauf.mp3` | Ar-Ra'uf | الرَّءُوفُ | Al-Asma al-Husna (99 Names of Allah) |
| 84 | `audio/asma-ul-husna/084-malik-ul-mulk.mp3` | Malik-ul-Mulk | مَالِكُ الْمُلْكِ | Al-Asma al-Husna (99 Names of Allah) |
| 85 | `audio/asma-ul-husna/085-dhul-jalali-wal-ikram.mp3` | Dhul-Jalali wal-Ikram | ذُو الْجَلَالِ وَالْإِكْرَامِ | Al-Asma al-Husna (99 Names of Allah) |
| 86 | `audio/asma-ul-husna/086-al-muqsit.mp3` | Al-Muqsit | الْمُقْسِطُ | Al-Asma al-Husna (99 Names of Allah) |
| 87 | `audio/asma-ul-husna/087-al-jami.mp3` | Al-Jami | الْجَامِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 88 | `audio/asma-ul-husna/088-al-ghaniyy.mp3` | Al-Ghaniyy | الْغَنِيُّ | Al-Asma al-Husna (99 Names of Allah) |
| 89 | `audio/asma-ul-husna/089-al-mughni.mp3` | Al-Mughni | الْمُغْنِي | Al-Asma al-Husna (99 Names of Allah) |
| 90 | `audio/asma-ul-husna/090-al-mani.mp3` | Al-Mani | الْمَانِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 91 | `audio/asma-ul-husna/091-ad-darr.mp3` | Ad-Darr | الضَّارُّ | Al-Asma al-Husna (99 Names of Allah) |
| 92 | `audio/asma-ul-husna/092-an-nafi.mp3` | An-Nafi | النَّافِعُ | Al-Asma al-Husna (99 Names of Allah) |
| 93 | `audio/asma-ul-husna/093-an-nur.mp3` | An-Nur | النُّورُ | Al-Asma al-Husna (99 Names of Allah) |
| 94 | `audio/asma-ul-husna/094-al-hadi.mp3` | Al-Hadi | الْهَادِي | Al-Asma al-Husna (99 Names of Allah) |
| 95 | `audio/asma-ul-husna/095-al-badi.mp3` | Al-Badi | الْبَدِيعُ | Al-Asma al-Husna (99 Names of Allah) |
| 96 | `audio/asma-ul-husna/096-al-baqi.mp3` | Al-Baqi | الْبَاقِي | Al-Asma al-Husna (99 Names of Allah) |
| 97 | `audio/asma-ul-husna/097-al-warith.mp3` | Al-Warith | الْوَارِثُ | Al-Asma al-Husna (99 Names of Allah) |
| 98 | `audio/asma-ul-husna/098-ar-rashid.mp3` | Ar-Rashid | الرَّشِيدُ | Al-Asma al-Husna (99 Names of Allah) |
| 99 | `audio/asma-ul-husna/099-as-sabur.mp3` | As-Sabur | الصَّبُورُ | Al-Asma al-Husna (99 Names of Allah) |

</details>

### 99 Names of Prophet Muhammad ﷺ (`audio/asma-un-nabi/` — 99 Tracks)
<details>
<summary>Expand all 99 Names of Prophet Muhammad ﷺ (001–099)</summary>

| # | File | Title (EN) | Arabic Preview | Source |
|---:|---|---|---|---|
| 1 | `audio/asma-un-nabi/001-muhammad.mp3` | Muhammad | مُحَمَّدٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 2 | `audio/asma-un-nabi/002-ahmad.mp3` | Ahmad | أَحْمَدُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 3 | `audio/asma-un-nabi/003-al-mustafa.mp3` | Al-Mustafa | الْمُصْطَفَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 4 | `audio/asma-un-nabi/004-al-amin.mp3` | Al-Amin | الْأَمِينُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 5 | `audio/asma-un-nabi/005-as-sadiq.mp3` | As-Sadiq | الصَّادِقُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 6 | `audio/asma-un-nabi/006-rasulullah.mp3` | Rasulullah | رَسُولُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 7 | `audio/asma-un-nabi/007-nabiyyur-rahmah.mp3` | Nabiyyur-Rahmah | نَبِيُّ الرَّحْمَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 8 | `audio/asma-un-nabi/008-rahmatul-lil-alamin.mp3` | Rahmatul-lil-'Alamin | رَحْمَةٌ لِّلْعَالَمِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 9 | `audio/asma-un-nabi/009-khatamun-nabiyyin.mp3` | Khatamun-Nabiyyin | خَاتَمُ النَّبِيِّينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 10 | `audio/asma-un-nabi/010-al-mahi.mp3` | Al-Mahi | الْمَاحِي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 11 | `audio/asma-un-nabi/011-al-hashir.mp3` | Al-Hashir | الْحَاشِرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 12 | `audio/asma-un-nabi/012-al-aqib.mp3` | Al-Aqib | الْعَاقِبُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 13 | `audio/asma-un-nabi/013-as-sirajul-munir.mp3` | As-Sirajul-Munir | السِّرَاجُ الْمُنِيرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 14 | `audio/asma-un-nabi/014-al-bashir.mp3` | Al-Bashir | الْبَشِيرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 15 | `audio/asma-un-nabi/015-an-nadhir.mp3` | An-Nadhir | النَّذِيرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 16 | `audio/asma-un-nabi/016-ash-shahid.mp3` | Ash-Shahid | الشَّاهِدُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 17 | `audio/asma-un-nabi/017-ash-shafi.mp3` | Ash-Shafi | الشَّافِعُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 18 | `audio/asma-un-nabi/018-al-mushaffa.mp3` | Al-Mushaffa | الْمُشَفَّعُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 19 | `audio/asma-un-nabi/019-ar-rauf.mp3` | Ar-Ra'uf | الرَّءُوفُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 20 | `audio/asma-un-nabi/020-ar-rahim.mp3` | Ar-Rahim | الرَّحِيمُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 21 | `audio/asma-un-nabi/021-al-mujtaba.mp3` | Al-Mujtaba | الْمُجْتَبَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 22 | `audio/asma-un-nabi/022-al-murtada.mp3` | Al-Murtada | الْمُرْتَضَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 23 | `audio/asma-un-nabi/023-habibullah.mp3` | Habibullah | حَبِيبُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 24 | `audio/asma-un-nabi/024-khalilullah.mp3` | Khalilullah | خَلِيلُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 25 | `audio/asma-un-nabi/025-safiyyullah.mp3` | Safiyyullah | صَفِيُّ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 26 | `audio/asma-un-nabi/026-abdullah.mp3` | Abdullah | عَبْدُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 27 | `audio/asma-un-nabi/027-an-nabiyyul-ummi.mp3` | An-Nabiyyul-Ummi | النَّبِيُّ الْأُمِّيُّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 28 | `audio/asma-un-nabi/028-sayyidul-mursalin.mp3` | Sayyidul-Mursalin | سَيِّدُ الْمُرْسَلِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 29 | `audio/asma-un-nabi/029-imamul-muttaqin.mp3` | Imamul-Muttaqin | إِمَامُ الْمُتَّقِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 30 | `audio/asma-un-nabi/030-qaidul-ghurril-muhajjalin.mp3` | Qa'idul-Ghurril-Muhajjalin | قَائِدُ الْغُرِّ الْمُحَجَّلِينَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 31 | `audio/asma-un-nabi/031-al-muzzammil.mp3` | Al-Muzzammil | الْمُزَّمِّلُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 32 | `audio/asma-un-nabi/032-al-muddaththir.mp3` | Al-Muddaththir | الْمُدَّثِّرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 33 | `audio/asma-un-nabi/033-ta-ha.mp3` | Ta-Ha | طٰهٰ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 34 | `audio/asma-un-nabi/034-ya-sin.mp3` | Ya-Sin | يٰسٓ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 35 | `audio/asma-un-nabi/035-ad-dai-ilallah.mp3` | Ad-Da'i ilallah | الدَّاعِي إِلَى اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 36 | `audio/asma-un-nabi/036-al-hadi.mp3` | Al-Hadi | الْهَادِي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 37 | `audio/asma-un-nabi/037-al-mahdi.mp3` | Al-Mahdi | الْمَهْدِيُّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 38 | `audio/asma-un-nabi/038-an-nur.mp3` | An-Nur | النُّورُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 39 | `audio/asma-un-nabi/039-nabiyyut-tawbah.mp3` | Nabiyyut-Tawbah | نَبِيُّ التَّوْبَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 40 | `audio/asma-un-nabi/040-sahibush-shafaah.mp3` | Sahibush-Shafa'ah | صَاحِبُ الشَّفَاعَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 41 | `audio/asma-un-nabi/041-sahibul-kawthar.mp3` | Sahibul-Kawthar | صَاحِبُ الْكَوْثَرِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 42 | `audio/asma-un-nabi/042-sahibul-maqamil-mahmud.mp3` | Sahibul-Maqamil-Mahmud | صَاحِبُ الْمَقَامِ الْمَحْمُودِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 43 | `audio/asma-un-nabi/043-sahibul-liwa.mp3` | Sahibul-Liwa | صَاحِبُ اللِّوَاءِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 44 | `audio/asma-un-nabi/044-al-mansur.mp3` | Al-Mansur | الْمَنْصُورُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 45 | `audio/asma-un-nabi/045-al-muayyad.mp3` | Al-Mu'ayyad | الْمُؤَيَّدُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 46 | `audio/asma-un-nabi/046-al-mukhtar.mp3` | Al-Mukhtar | الْمُخْتَارُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 47 | `audio/asma-un-nabi/047-al-karim.mp3` | Al-Karim | الْكَرِيمُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 48 | `audio/asma-un-nabi/048-al-halim.mp3` | Al-Halim | الْحَلِيمُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 49 | `audio/asma-un-nabi/049-al-mubashshir.mp3` | Al-Mubashshir | الْمُبَشِّرُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 50 | `audio/asma-un-nabi/050-sayyidu-waladi-adam.mp3` | Sayyidu Waladi Adam | سَيِّدُ وَلَدِ آدَمَ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 51 | `audio/asma-un-nabi/051-hamid.mp3` | Hamid | حَامِدٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 52 | `audio/asma-un-nabi/052-mahmud.mp3` | Mahmud | مَحْمُودٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 53 | `audio/asma-un-nabi/053-qasim.mp3` | Qasim | قَاسِمٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 54 | `audio/asma-un-nabi/054-fatih.mp3` | Fatih | فَاتِحٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 55 | `audio/asma-un-nabi/055-tahir.mp3` | Tahir | طَاهِرٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 56 | `audio/asma-un-nabi/056-mutahhar.mp3` | Mutahhar | مُطَهَّرٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 57 | `audio/asma-un-nabi/057-tayyib.mp3` | Tayyib | طَيِّبٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 58 | `audio/asma-un-nabi/058-sayyid.mp3` | Sayyid | سَيِّدٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 59 | `audio/asma-un-nabi/059-rasulur-rahmah.mp3` | Rasulur-Rahmah | رَسُولُ الرَّحْمَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 60 | `audio/asma-un-nabi/060-qayyim.mp3` | Qayyim | قَيِّمٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 61 | `audio/asma-un-nabi/061-jami.mp3` | Jami | جَامِعٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 62 | `audio/asma-un-nabi/062-muqtafi.mp3` | Muqtafi | مُقْتَفِي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 63 | `audio/asma-un-nabi/063-muqaffi.mp3` | Muqaffi | مُقَفِّي | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 64 | `audio/asma-un-nabi/064-rasulul-malahim.mp3` | Rasulul-Malahim | رَسُولُ الْمَلَاحِمِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 65 | `audio/asma-un-nabi/065-rasulur-rahah.mp3` | Rasulur-Rahah | رَسُولُ الرَّاحَةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 66 | `audio/asma-un-nabi/066-kamil.mp3` | Kamil | كَامِلٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 67 | `audio/asma-un-nabi/067-iklil.mp3` | Iklil | إِكْلِيلٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 68 | `audio/asma-un-nabi/068-musaddiq.mp3` | Musaddiq | مُصَدِّقٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 69 | `audio/asma-un-nabi/069-dhu-quwwah.mp3` | Dhu Quwwah | ذُو قُوَّةٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 70 | `audio/asma-un-nabi/070-dhu-hurmah.mp3` | Dhu Hurmah | ذُو حُرْمَةٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 71 | `audio/asma-un-nabi/071-dhu-makanah.mp3` | Dhu Makanah | ذُو مَكَانَةٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 72 | `audio/asma-un-nabi/072-dhu-izz.mp3` | Dhu Izz | ذُو عِزٍّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 73 | `audio/asma-un-nabi/073-dhu-fadl.mp3` | Dhu Fadl | ذُو فَضْلٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 74 | `audio/asma-un-nabi/074-muta.mp3` | Muta' | مُطَاعٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 75 | `audio/asma-un-nabi/075-muti.mp3` | Muti' | مُطِيعٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 76 | `audio/asma-un-nabi/076-qadamu-sidq.mp3` | Qadamu Sidq | قَدَمُ صِدْقٍ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 77 | `audio/asma-un-nabi/077-rahmah.mp3` | Rahmah | رَحْمَةٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 78 | `audio/asma-un-nabi/078-bushra.mp3` | Bushra | بُشْرَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 79 | `audio/asma-un-nabi/079-ghawth.mp3` | Ghawth | غَوْثٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 80 | `audio/asma-un-nabi/080-ghayth.mp3` | Ghayth | غَيْثٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 81 | `audio/asma-un-nabi/081-ghiyath.mp3` | Ghiyath | غِيَاثٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 82 | `audio/asma-un-nabi/082-nimatullah.mp3` | Ni'matullah | نِعْمَةُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 83 | `audio/asma-un-nabi/083-hadiyyatullah.mp3` | Hadiyyatullah | هَدِيَّةُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 84 | `audio/asma-un-nabi/084-urwah-wuthqa.mp3` | Urwah Wuthqa | عُرْوَةٌ وُثْقَى | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 85 | `audio/asma-un-nabi/085-siratullah.mp3` | Siratullah | صِرَاطُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 86 | `audio/asma-un-nabi/086-sirat-mustaqim.mp3` | Sirat Mustaqim | صِرَاطٌ مُسْتَقِيمٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 87 | `audio/asma-un-nabi/087-dhikrullah.mp3` | Dhikrullah | ذِكْرُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 88 | `audio/asma-un-nabi/088-sayfullah.mp3` | Sayfullah | سَيْفُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 89 | `audio/asma-un-nabi/089-hizbullah.mp3` | Hizbullah | حِزْبُ اللَّهِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 90 | `audio/asma-un-nabi/090-an-najmuth-thaqib.mp3` | An-Najmuth-Thaqib | النَّجْمُ الثَّاقِبُ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 91 | `audio/asma-un-nabi/091-mubin.mp3` | Mubin | مُبِينٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 92 | `audio/asma-un-nabi/092-muqarrab.mp3` | Muqarrab | مُقَرَّبٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 93 | `audio/asma-un-nabi/093-sahibul-buraq.mp3` | Sahibul-Buraq | صَاحِبُ الْبُرَاقِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 94 | `audio/asma-un-nabi/094-sahibul-miraj.mp3` | Sahibul-Mi'raj | صَاحِبُ الْمِعْرَاجِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 95 | `audio/asma-un-nabi/095-sahibul-hujjah.mp3` | Sahibul-Hujjah | صَاحِبُ الْحُجَّةِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 96 | `audio/asma-un-nabi/096-sahibul-bayan.mp3` | Sahibul-Bayan | صَاحِبُ الْبَيَانِ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 97 | `audio/asma-un-nabi/097-waliyy.mp3` | Waliyy | وَلِيٌّ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 98 | `audio/asma-un-nabi/098-nasih.mp3` | Nasih | نَاصِحٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |
| 99 | `audio/asma-un-nabi/099-uswatun-hasanah.mp3` | Uswatun Hasanah | أُسْوَةٌ حَسَنَةٌ | Asma un-Nabi (99 Noble Titles of Prophet Muhammad ﷺ) |

</details>

---

## Technical Specifications

- **Audio Format**: MP3, mono, 24 kHz, 48 kbps (fast mobile & offline PWA delivery)
- **Voice Profile**: `ar-SA-HamedNeural` (Saudi Arabic male studio neural voice, rate `-8%`)
- **Catalog Files**: `catalog.json` (human-readable), `catalog.min.json` (production), `llms.txt` (LLM/agent discovery)

---

## Regenerating & Adding New Audio Tracks (`scripts/`)

This repository includes the full Python & Node.js generation pipeline so anyone can regenerate tracks, switch voices, or add new authentic Arabic recitations:

```
scripts/
├── requirements.txt      # Python dependency (edge-tts)
├── generate_audio.py     # Async studio male Arabic MP3 generator (ar-SA-HamedNeural)
└── rebuild_catalog.mjs   # Validates all MP3s on disk and rebuilds catalog.json + catalog.min.json
```

### Setup
```bash
pip install -r scripts/requirements.txt
```

### Common Commands
```bash
# Generate only missing tracks from catalog.json
python scripts/generate_audio.py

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
```

## License & Attribution

Released under the **MIT License** (see [LICENSE](LICENSE)) so developers, educators, chatbots, and the general public may freely use, bundle, and share these audio resources as *Sadaqah Jariyah*. Attribution to **Yasin Ullah (Bannu Software Solutions, Pakistan)** and a link back to this repository are warmly appreciated.
