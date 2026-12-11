"""Build v2.0 expansion tracks and append them to catalog.json.

Design goals
------------
- Idempotent: re-running never duplicates tracks (id + file are unique).
- Canonical text: Quran and hadith are pulled from the cached sources created by
  scripts/import_sources.py, never typed from memory.
- Deterministic: categories are appended in a fixed pack order.
- English-first metadata: Arabic, transliteration, English, Urdu and Indonesian
  are filled from the Quran API wherever the source provides them.

Usage
-----
    python scripts/build_expansion.py --pack quran
    python scripts/build_expansion.py --pack rabbana
    python scripts/build_expansion.py --pack hadith
    python scripts/build_expansion.py --pack all
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from datetime import date

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_PATH = os.path.join(ROOT_DIR, 'catalog.json')
DATA_DIR = os.path.join(ROOT_DIR, 'data', 'expansion')
CACHE_DIR = os.path.join(ROOT_DIR, 'data', 'cache')
QURAN_CACHE = os.path.join(CACHE_DIR, 'quran')
HADITH_CACHE = os.path.join(CACHE_DIR, 'hadith')

RAW_BASE = 'https://raw.githubusercontent.com/yasinULLAH/islamic-audio-library/main/'
QURAN_API = 'https://api.alquran.cloud/v1'
EDITIONS = 'quran-uthmani,en.sahih,ur.jalandhry,id.indonesian'

ARABIC_DIACRITICS = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]')
NON_SLUG = re.compile(r'[^a-z0-9]+')

# ---------------------------------------------------------------------------
# Quran pack definition
# ---------------------------------------------------------------------------
# Existing quran-short tracks that must not be duplicated.
EXISTING_QURAN_SURAHS = {112, 113, 114}

JUZ_AMMA = [n for n in range(78, 112) if n not in EXISTING_QURAN_SURAHS]
DAILY_SURAHS = [1, 18, 36, 55, 56, 67]
VERSE_GROUPS = [
    ('002-285-286', [('2:285', '2:286')], 'Last Two Verses of Al-Baqarah'),
    ('059-022-024', [('59:22', '59:24')], 'Last Three Verses of Al-Hashr'),
    ('002-001-005', [('2:1', '2:5')], 'Opening of Al-Baqarah'),
]


def slugify(value: str) -> str:
    value = (value or '').lower().replace("'", '').replace('’', '')
    return NON_SLUG.sub('-', value).strip('-')


def load_json(path: str):
    with open(path, 'r', encoding='utf-8') as fh:
        return json.load(fh)


def write_json(path: str, data) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write('\n')


def load_catalog() -> dict:
    return load_json(CATALOG_PATH)


def add_tracks(catalog: dict, tracks: list[dict]) -> int:
    existing_ids = {t.get('id') for t in catalog['tracks']}
    existing_files = {t.get('file') for t in catalog['tracks']}
    added = 0
    for track in tracks:
        if track['id'] in existing_ids or track['file'] in existing_files:
            continue
        catalog['tracks'].append(track)
        existing_ids.add(track['id'])
        existing_files.add(track['file'])
        added += 1
    return added


def fetch_json(url: str, cache_path: str | None = None) -> dict:
    if cache_path and os.path.exists(cache_path):
        return load_json(cache_path)
    req = urllib.request.Request(url, headers={'User-Agent': 'islamic-audio-library/2.0'})
    with urllib.request.urlopen(req, timeout=90) as resp:
        payload = json.loads(resp.read().decode('utf-8'))
    if cache_path:
        write_json(cache_path, payload)
    return payload


def quran_surah_editions(number: int) -> dict:
    cache = os.path.join(QURAN_CACHE, f'surah-{number:03d}-editions.json')
    payload = fetch_json(
        f'{QURAN_API}/surah/{number}/editions/{EDITIONS}', cache)
    editions = {}
    for item in payload['data']:
        editions[item['edition']['identifier']] = item
    return editions


def quran_ayah_editions(ref: str) -> dict:
    cache = os.path.join(QURAN_CACHE, f'ayah-{ref.replace(":", "-")}-editions.json')
    payload = fetch_json(
        f'{QURAN_API}/ayah/{ref}/editions/{EDITIONS}', cache)
    editions = {}
    for item in payload['data']:
        editions[item['edition']['identifier']] = item
    return editions


def join_ayahs(edition: dict) -> str:
    return ' '.join(a['text'].strip() for a in edition.get('ayahs', [])).strip()


def quran_meta() -> dict:
    payload = fetch_json(f'{QURAN_API}/meta', os.path.join(QURAN_CACHE, 'meta.json'))
    return {s['number']: s for s in payload['data']['surahs']['references']}


def build_quran(catalog: dict) -> list[dict]:
    meta = quran_meta()
    tracks: list[dict] = []

    def make(number: int, subcategory: str, order: int) -> dict:
        editions = quran_surah_editions(number)
        ar = join_ayahs(editions['quran-uthmani'])
        en = join_ayahs(editions['en.sahih'])
        ur = join_ayahs(editions['ur.jalandhry'])
        ind = join_ayahs(editions['id.indonesian'])
        info = meta[number]
        english_name = info['englishName']
        meaning = info['englishNameTranslation']
        count = info['numberOfAyahs']
        if subcategory == 'juz-amma':
            folder = 'audio/quran-short/juz-amma'
        elif subcategory == 'daily':
            folder = 'audio/quran-short/daily'
        else:
            folder = 'audio/quran-short'
        filename = f'{number:03d}-{slugify(english_name)}.mp3'
        return {
            'id': f'quran_{subcategory.replace("-", "_")}_{number:03d}_{slugify(english_name).replace("-", "_")}',
            'category': 'quran-short',
            'subcategory': subcategory,
            'file': f'{folder}/{filename}',
            'rawUrl': f'{RAW_BASE}{folder}/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': f'Surah {english_name} ({meaning})',
                'ur': info['name'],
                'ar': info['name'],
                'id': f'Surah {english_name}',
            },
            'arabic': ar,
            'transliteration': None,
            'translation': {'en': en, 'ur': ur, 'id': ind},
            'source': f'Quran {number}:1-{count}',
            'legacyIds': [f'surah_{number}', f'quran_{number}'],
            'usedIn': ['islamic-audio-library'],
        }

    for number in JUZ_AMMA:
        tracks.append(make(number, 'juz-amma', number))
    for number in DAILY_SURAHS:
        tracks.append(make(number, 'daily', number))

    # Verse groups (2:285-286 etc.)
    for index, (slug, ranges, title_en) in enumerate(VERSE_GROUPS, start=1):
        ar_parts, en_parts, ur_parts, id_parts = [], [], [], []
        for first, last in ranges:
            a = quran_ayah_editions(first)
            b = quran_ayah_editions(last)
            # fetch every ayah in between using the first edition metadata is
            # unnecessary here because each group is a contiguous short range.
            start = int(first.split(':')[1])
            end = int(last.split(':')[1])
            surah = first.split(':')[0]
            for ayah in range(start, end + 1):
                ref = f'{surah}:{ayah}'
                ed = a if ref == first else (b if ref == last else quran_ayah_editions(ref))
                ar_parts.append(ed['quran-uthmani']['text'].strip())
                en_parts.append(ed['en.sahih']['text'].strip())
                ur_parts.append(ed['ur.jalandhry']['text'].strip())
                id_parts.append(ed['id.indonesian']['text'].strip())
        filename = f'{slug}-{slugify(title_en)}.mp3'
        tracks.append({
            'id': f'quran_verses_{slug.replace("-", "_")}',
            'category': 'quran-short',
            'subcategory': 'verses',
            'file': f'audio/quran-short/verses/{filename}',
            'rawUrl': f'{RAW_BASE}audio/quran-short/verses/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': title_en,
                'ur': title_en,
                'ar': title_en,
                'id': title_en,
            },
            'arabic': ' '.join(ar_parts),
            'transliteration': None,
            'translation': {
                'en': ' '.join(en_parts),
                'ur': ' '.join(ur_parts),
                'id': ' '.join(id_parts),
            },
            'source': f'Quran {first}-{last}',
            'legacyIds': [f'quran_{slug}'],
            'usedIn': ['islamic-audio-library'],
        })
    return tracks


# ---------------------------------------------------------------------------
# 40 Rabbana pack
# ---------------------------------------------------------------------------
def build_rabbana(catalog: dict) -> list[dict]:
    spec = load_json(os.path.join(DATA_DIR, 'rabbana.json'))
    tracks = []
    for item in spec['items']:
        ref = item['ref']
        editions = quran_ayah_editions(ref)
        ar = editions['quran-uthmani']['text'].strip()
        en = editions['en.sahih']['text'].strip()
        ur = editions['ur.jalandhry']['text'].strip()
        ind = editions['id.indonesian']['text'].strip()
        num = item['order']
        filename = f'{num:02d}-{item["slug"]}.mp3'
        tracks.append({
            'id': f'duas_rabbana_{num:02d}_{item["slug"].replace("-", "_")}',
            'category': 'duas',
            'subcategory': 'rabbana',
            'file': f'audio/duas/rabbana/{filename}',
            'rawUrl': f'{RAW_BASE}audio/duas/rabbana/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': item['en'],
                'ur': item.get('ur', item['en']),
                'ar': item.get('ar', ar[:60]),
                'id': item.get('id', item['en']),
            },
            'arabic': ar,
            'transliteration': item.get('transliteration'),
            'translation': {'en': en, 'ur': ur, 'id': ind},
            'source': f'Quran {ref}',
            'legacyIds': [f'rabbana_{num:02d}'],
            'usedIn': ['islamic-audio-library'],
        })
    return tracks


# ---------------------------------------------------------------------------
# Hadith packs (Nawawi 40 + Qudsi 40)
# ---------------------------------------------------------------------------
ISNAD_CUTS = ['يَقُولُ:', 'يَقُولُ :', 'قَالَ رَسُولُ اللَّهِ', 'قَالَ رَسُولُ اللهِ']
TAKHRIJ_MARKERS = ['رَوَاهُ', 'رَوَاهُ إِمَامَا', 'أَخْرَجَهُ', 'مُتَّفَقٌ عَلَيْهِ']

AR_DIACRITICS = '\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED'


def flex_phrase(phrase: str) -> str:
    """Build a regex that matches an undiacritized Arabic phrase with any
    vowel marks between its letters (the datasets are not normalized)."""
    words = []
    for word in phrase.split():
        words.append(''.join(ch + f'[{AR_DIACRITICS}]*' for ch in word))
    return r'\s+'.join(words)


RE_YAQUL = re.compile(flex_phrase('يقول') + r'\s*:\s*')
RE_PROPHET = re.compile(flex_phrase('قال رسول الله') + r'[^:]{0,80}:\s*')
RE_NABI = re.compile(flex_phrase('قال النبي') + r'[^:]{0,80}:\s*')
RE_ALLAH = re.compile(flex_phrase('قال الله') + r'[^:]{0,80}:\s*')
RE_QAALA = re.compile(flex_phrase('قال') + r'\s*:\s*["«]?')
RE_TAKHRIJ = re.compile(
    r'(?:' + '|'.join(flex_phrase(m) for m in ['رواه', 'أخرجه', 'متفق عليه']) + r').*$',
    re.S)


def clean_hadith_matn(text: str) -> str:
    text = text.replace('<br>', ' ').replace('<br/>', ' ')
    text = re.sub(r'\(\d+\)', ' ', text)
    text = text.strip()
    text = RE_TAKHRIJ.sub('', text).strip(' .،')

    # Prefer the speech-introduction markers. The last one before the matn wins,
    # which correctly handles ''قال رسول الله ﷺ: قال الله تعالى: ...''.
    matches = [m for m in (RE_YAQUL.search(text), RE_PROPHET.search(text),
                           RE_NABI.search(text), RE_ALLAH.search(text)) if m]
    if matches:
        last = max(matches, key=lambda m: m.end())
        candidate = text[last.end():].strip()
        if len(candidate) > 30:
            text = candidate
    else:
        # Narrator chain followed by a simple ''قال:''
        m = RE_QAALA.search(text)
        if m and len(text[m.end():].strip()) > 30:
            text = text[m.end():].strip()

    text = text.strip().strip('"“”«»').strip()
    return re.sub(r'\s+', ' ', text)


def clean_english_title(text: str, limit: int = 105) -> str:
    for marker in ('said:', 'said,', 'says:', 'that he said:'):
        idx = text.rfind(marker)
        if idx != -1:
            text = text[idx + len(marker):].strip().strip('"“”')
            break
    text = re.sub(r'\s+', ' ', text).strip()
    cut = text.find('. ')
    if 20 < cut < limit:
        text = text[:cut]
    return text[:limit].rstrip(' ,;:')


def build_hadith_collection(edition_ar: str, edition_en: str, subcategory: str,
                            titles: dict | None, source_name: str) -> list[dict]:
    ar_data = load_json(os.path.join(HADITH_CACHE, f'{edition_ar}.json'))
    en_data = load_json(os.path.join(HADITH_CACHE, f'{edition_en}.json'))
    en_by_num = {h['hadithnumber']: h['text'] for h in en_data['hadiths']}
    tracks = []
    for hadith in ar_data['hadiths']:
        num = hadith['hadithnumber']
        original = hadith['text'].strip()
        matn = clean_hadith_matn(original)
        en = en_by_num.get(num, '')
        if titles and str(num) in titles:
            title_en = titles[str(num)]
        else:
            title_en = clean_english_title(en)
        filename = f'{num:02d}-{slugify(title_en)[:60]}.mp3'
        tracks.append({
            'id': f'hadith_{subcategory}_{num:02d}_{slugify(title_en)[:40].replace("-", "_")}',
            'category': 'hadith',
            'subcategory': subcategory,
            'file': f'audio/hadith/{subcategory}/{filename}',
            'rawUrl': f'{RAW_BASE}audio/hadith/{subcategory}/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': title_en,
                'ur': title_en,
                'ar': matn[:80],
                'id': title_en,
            },
            'arabic': matn,
            'transliteration': None,
            'translation': {'en': en},
            'source': f'{source_name} {num}',
            'legacyIds': [f'{subcategory}_{num}'],
            'usedIn': ['islamic-audio-library'],
            'hadithCategory': subcategory,
            'grade': {'en': 'Sahih', 'ur': 'صحیح', 'ar': 'صحيح', 'id': 'Shahih'},
            'notes': {'en': f'Full narrated text retained in the catalog fullText field.'},
            'fullText': original,
        })
    return tracks


def build_hadith(catalog: dict) -> list[dict]:
    titles_path = os.path.join(DATA_DIR, 'nawawi_titles.json')
    titles = load_json(titles_path) if os.path.exists(titles_path) else None
    return (
        build_hadith_collection('ara-nawawi', 'eng-nawawi', 'nawawi', titles,
                                'Forty Hadith of an-Nawawi')
        + build_hadith_collection('ara-qudsi', 'eng-qudsi', 'qudsi', None,
                                  'Forty Hadith Qudsi')
    )


# ---------------------------------------------------------------------------
# Ruqyah pack
# ---------------------------------------------------------------------------
def build_ruqyah(catalog: dict) -> list[dict]:
    spec = load_json(os.path.join(DATA_DIR, 'ruqyah.json'))
    tracks = []
    for item in spec['items']:
        ref = item.get('ref')
        editions = quran_ayah_editions(ref) if ref and ':' in ref else None
        if editions:
            ar = editions['quran-uthmani']['text'].strip()
            en = editions['en.sahih']['text'].strip()
            ur = editions['ur.jalandhry']['text'].strip()
            ind = editions['id.indonesian']['text'].strip()
        else:
            ar = item.get('arabic') or item.get('ar', '')
            en = item.get('en_translation') or item.get('en', '')
            ur = item.get('ur', '')
            ind = item.get('id', '')
        num = item['order']
        filename = f'{num:02d}-{item["slug"]}.mp3'
        tracks.append({
            'id': f'ruqyah_{num:02d}_{item["slug"].replace("-", "_")}',
            'category': 'ruqyah',
            'subcategory': item.get('subcategory'),
            'file': f'audio/ruqyah/{filename}',
            'rawUrl': f'{RAW_BASE}audio/ruqyah/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {'en': item['en'], 'ur': item.get('ur', ''), 'ar': item.get('ar', ''), 'id': item.get('id', '')},
            'arabic': ar,
            'transliteration': item.get('transliteration'),
            'translation': {'en': en, 'ur': ur, 'id': ind},
            'source': item['source'],
            'legacyIds': [f'ruqyah_{num:02d}'],
            'usedIn': ['islamic-audio-library'],
        })
    return tracks


# ---------------------------------------------------------------------------
# Hisn al-Muslim adhkar pack
# ---------------------------------------------------------------------------
ADHKAR_INSTRUCTION = re.compile(r'[\(\[]([^\)\]]*(?:مرة|مرات|مرّات|أو|أوِ|\d)[^\)\]]*)[\)\]]')
QURAN_DUPLICATE_MARKERS = (
    'الله لا إله إلا هو الحي القيوم',
    'قل هو الله أحد',
    'قل أعوذ برب الفلق',
    'قل أعوذ برب الناس',
)


def normalize_arabic(text: str) -> str:
    text = ARABIC_DIACRITICS.sub('', text)
    text = re.sub(r'[^\u0621-\u064A\u0671\s]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()


def clean_adhkar_text(text: str) -> str:
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\[[^\]]*\]', ' ', text)          # alternate wordings / notes
    text = text.replace('﴿', ' ').replace('﴾', ' ')
    text = ADHKAR_INSTRUCTION.sub(' ', text)
    text = re.sub(r'\(\d+\)', ' ', text)
    text = text.replace('((', ' ').replace('))', ' ')
    text = re.sub(r'[()]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip(' .،')


def build_adhkar(catalog: dict) -> list[dict]:
    chapters = load_json(os.path.join(CACHE_DIR, 'adhkar.json'))
    titles = load_json(os.path.join(DATA_DIR, 'adhkar_titles.json'))
    tracks: list[dict] = []
    seen_texts: set[str] = set()

    for chapter in chapters:
        chapter_id = str(chapter['id'])
        meta = titles.get(chapter_id, {'en': chapter['category'], 'sub': 'misc'})
        items = chapter.get('array', [])
        for item in items:
            cleaned = clean_adhkar_text(item.get('text', ''))
            key = normalize_arabic(cleaned)
            if not key or key in seen_texts:
                continue
            # Quranic passages already exist canonically in audio/quran-short/
            if all(marker in key for marker in ('قل هو الله أحد', 'قل أعوذ برب الفلق', 'قل أعوذ برب الناس')):
                continue
            if 'الله لا إله إلا هو الحي القيوم' in key and 'قل هو الله أحد' not in key:
                continue
            seen_texts.add(key)

            item_id = int(item.get('id', 1))
            count = int(item.get('count', 1) or 1)
            number = len(tracks) + 1
            slug = slugify(meta['en'])[:55]
            filename = f'{chapter_id.zfill(3)}-{item_id:02d}-{slug}.mp3'
            sub = meta['sub']
            title_en = meta['en'] if len(items) == 1 else f"{meta['en']} ({item_id})"

            tracks.append({
                'id': f'adhkar_{sub.replace("-", "_")}_{chapter_id.zfill(3)}_{item_id:02d}',
                'category': 'adhkar',
                'subcategory': sub,
                'file': f'audio/adhkar/{sub}/{filename}',
                'rawUrl': f'{RAW_BASE}audio/adhkar/{sub}/{filename}',
                'sizeBytes': 0,
                'voice': 'ar-SA-HamedNeural',
                'language': 'ar',
                'title': {'en': title_en, 'ur': chapter['category'], 'ar': chapter['category'], 'id': meta['en']},
                'arabic': cleaned,
                'transliteration': None,
                'translation': {'en': f"{meta['en']} — authentic supplication from Hisn al-Muslim."},
                'source': f"Hisn al-Muslim — {chapter['category']}",
                'legacyIds': [f'hisn_{chapter_id}_{item_id}'],
                'usedIn': ['islamic-audio-library'],
                'repeat': count if count > 1 else None,
            })
    return tracks


# ---------------------------------------------------------------------------
# Generic curated packs (durood, tasbih, aqeedah, phrases, seasonal)
# ---------------------------------------------------------------------------
def build_curated(spec_file: str, category: str) -> list[dict]:
    spec = load_json(os.path.join(DATA_DIR, spec_file))
    tracks = []
    for item in spec['items']:
        arabic = item.get('arabic') or item['ar']
        sub = item.get('subcategory')
        folder = f'audio/{category}/{sub}' if sub else f'audio/{category}'
        filename = f"{item['order']:02d}-{item['slug']}.mp3"
        title_en = item['en']
        tracks.append({
            'id': f"{category}_{item['order']:02d}_{item['slug'].replace('-', '_')}",
            'category': category,
            'subcategory': sub,
            'file': f'{folder}/{filename}',
            'rawUrl': f'{RAW_BASE}{folder}/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': title_en,
                'ur': item.get('ur') or title_en,
                'ar': item.get('ar_title') or arabic[:70],
                'id': item.get('id') or title_en,
            },
            'arabic': arabic,
            'transliteration': item.get('transliteration'),
            'translation': {
                'en': item.get('en_translation') or title_en,
                'ur': item.get('ur_translation') or item.get('en_translation') or title_en,
                'id': item.get('id_translation') or item.get('en_translation') or title_en,
            },
            'source': item.get('source', 'Authentic Islamic supplication'),
            'legacyIds': [f"{category}_{item['slug']}"],
            'usedIn': ['islamic-audio-library'],
            'repeat': item.get('repeat'),
            'rate': item.get('rate'),
        })
    return tracks


def build_durood(catalog: dict) -> list[dict]:
    return build_curated('durood.json', 'durood')


def build_tasbih(catalog: dict) -> list[dict]:
    return build_curated('tasbih.json', 'tasbih')


def build_basics(catalog: dict) -> list[dict]:
    return build_curated('aqeedah.json', 'aqeedah') + build_curated('phrases.json', 'phrases')


def build_seasonal(catalog: dict) -> list[dict]:
    return build_curated('seasonal.json', 'seasonal')


# ---------------------------------------------------------------------------
# 99 Names with meanings (long-form tracks derived from the existing 99)
# ---------------------------------------------------------------------------
def build_names_meanings(catalog: dict) -> list[dict]:
    tracks = []
    sources = [t for t in catalog['tracks']
               if t.get('category') == 'asma-ul-husna' and not t.get('subcategory')]
    sources.sort(key=lambda t: t['file'])
    for source in sources:
        match = re.search(r'/(\d{3})-', source['file'])
        if not match:
            continue
        num = match.group(1)
        meaning_ar = (source.get('translation') or {}).get('ar')
        if not meaning_ar:
            continue
        slug = source['file'].rsplit('/', 1)[-1].rsplit('.', 1)[0]
        short = slug.split('-', 1)[1] if '-' in slug else slug
        en_meaning = (source.get('translation') or {}).get('en', '')
        filename = f'{num}-{short}-meaning.mp3'
        tracks.append({
            'id': f'asma_ul_husna_meaning_{num}_{short.replace("-", "_")}',
            'category': 'asma-ul-husna',
            'subcategory': 'with-meaning',
            'file': f'audio/asma-ul-husna/meanings/{filename}',
            'rawUrl': f'{RAW_BASE}audio/asma-ul-husna/meanings/{filename}',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': f"{source['title']['en']} — {en_meaning}",
                'ur': source['title'].get('ur', ''),
                'ar': f"{source['title'].get('ar', '')} — {meaning_ar}",
                'id': f"{source['title'].get('id', '')} — {en_meaning}",
            },
            'arabic': f"{source['arabic']}، {meaning_ar}",
            'transliteration': source.get('transliteration'),
            'translation': source.get('translation', {}),
            'source': source.get('source', 'Al-Asma al-Husna'),
            'legacyIds': [source['id'], f'allahu_{num}'],
            'usedIn': ['islamic-audio-library'],
            'repeat': None,
        })
    return tracks


# ---------------------------------------------------------------------------
# Kids 3x repeat editions
# ---------------------------------------------------------------------------
KIDS_CATEGORY_ORDER = ['tasbih', 'kalimas', 'durood', 'quran-short', 'rabbana', 'duas']


def build_kids(catalog: dict) -> list[dict]:
    candidates = [t for t in catalog['tracks']
                  if t.get('category') in KIDS_CATEGORY_ORDER
                  and not t.get('subcategory') == 'with-meaning'
                  and 10 <= len(t.get('arabic', '')) <= 350]
    candidates.sort(key=lambda t: (KIDS_CATEGORY_ORDER.index(t['category']), t['id']))
    tracks = []
    for order, source in enumerate(candidates[:50], start=1):
        slug = slugify(source['title']['en'])[:50] or f'track-{order}'
        repeated = ' . . . '.join([source['arabic']] * 3)
        tracks.append({
            'id': f'kids_3x_{order:02d}_{slug.replace("-", "_")}',
            'category': 'kids',
            'subcategory': 'repeat-3x',
            'file': f'audio/kids/3x/{order:02d}-{slug}.mp3',
            'rawUrl': f'{RAW_BASE}audio/kids/3x/{order:02d}-{slug}.mp3',
            'sizeBytes': 0,
            'voice': 'ar-SA-HamedNeural',
            'language': 'ar',
            'title': {
                'en': f"{source['title']['en']} (3x repeat)",
                'ur': source['title'].get('ur', ''),
                'ar': source['title'].get('ar', ''),
                'id': f"{source['title'].get('id', '')} (3x)",
            },
            'arabic': repeated,
            'transliteration': source.get('transliteration'),
            'translation': source.get('translation', {}),
            'source': source.get('source', ''),
            'legacyIds': [source['id']],
            'usedIn': ['islamic-audio-library'],
            'repeat': 3,
            'rate': '-20%',
        })
    return tracks


PACKS = {
    'quran': build_quran,
    'rabbana': build_rabbana,
    'hadith': build_hadith,
    'ruqyah': build_ruqyah,
    'adhkar': build_adhkar,
    'durood': build_durood,
    'tasbih': build_tasbih,
    'basics': build_basics,
    'names': build_names_meanings,
    'kids': build_kids,
    'seasonal': build_seasonal,
}


def main() -> int:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pack', default='all', choices=sorted(PACKS) + ['all'])
    args = parser.parse_args()

    catalog = load_catalog()
    before = len(catalog['tracks'])
    selected = sorted(PACKS) if args.pack == 'all' else [args.pack]
    for name in selected:
        tracks = PACKS[name](catalog)
        added = add_tracks(catalog, tracks)
        print(f'{name}: built {len(tracks)}, added {added}')

    if len(catalog['tracks']) != before:
        catalog['version'] = '2.0.0'
        catalog['generatedAt'] = date.today().isoformat()
        catalog['stats']['totalTracks'] = len(catalog['tracks'])
        write_json(CATALOG_PATH, catalog)
    print(f'Catalog tracks: {before} -> {len(catalog["tracks"])}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
