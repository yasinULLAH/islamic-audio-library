"""Regenerate the README overview, full track index and llms.txt from catalog.json.

The README is split on two stable headings so the hand-written introduction,
usage examples and technical notes are preserved:

    ## Collection Overview   ... ## Quick Usage
    ## Complete Track Index  ... ## Technical Specifications

Run after scripts/rebuild_catalog.mjs so sizes and durations are current.
"""
from __future__ import annotations

import json
import os
import re
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_PATH = os.path.join(ROOT_DIR, 'catalog.json')
README_PATH = os.path.join(ROOT_DIR, 'README.md')
LLMS_PATH = os.path.join(ROOT_DIR, 'llms.txt')

CATEGORY_ORDER = [
    'quran-short', 'asma-ul-husna', 'asma-un-nabi', 'kalimas', 'durood',
    'tasbih', 'adhkar', 'duas', 'hadith', 'ruqyah', 'aqeedah', 'phrases',
    'kids', 'seasonal',
]

CATEGORY_LABELS = {
    'quran-short': ('Short Quran & Juz Amma', 'Al-Fatiha, Juz Amma (78–111), Yasin, Al-Mulk, Ar-Rahman, Al-Waqi\'ah, Al-Kahf and key verses'),
    'asma-ul-husna': ('99 Names of Allah', '99 names + 99 long-form name-and-meaning tracks'),
    'asma-un-nabi': ('99 Names of Prophet ﷺ', 'Complete 001–099 noble titles'),
    'kalimas': ('Six Kalimas of Islam', 'All 6 Kalimas with transliteration and translations'),
    'durood': ('Durood & Salawat', 'Ibrahimi plus 15 authentic and popular Salawat forms'),
    'tasbih': ('Daily Tasbihat & Invocations', '30 core dhikr, tasbih and takbir tracks'),
    'adhkar': ('Hisn al-Muslim Adhkar', 'Complete Hisn al-Muslim corpus by occasion'),
    'duas': ('Masnoon & Quranic Duas', '19 daily duas + all 40 Rabbana supplications'),
    'hadith': ('Authentic Hadiths', '65 core hadiths + 42 Nawawi + 40 Qudsi'),
    'ruqyah': ('Ruqyah & Healing', 'Unique healing supplications; Quranic portions cross-referenced'),
    'aqeedah': ('Aqeedah & Worship Basics', 'Iman Mufassal/Mujmal, pillars of Islam and Iman, Ihsan'),
    'phrases': ('Everyday Islamic Phrases', 'Greetings, replies and daily expressions'),
    'kids': ('Kids 3× Repeat Editions', 'Short adhkar repeated three times with pauses'),
    'seasonal': ('Seasonal & Occasion Duas', 'Ramadan, Eid, Hajj, Friday and general occasions'),
}

SUB_LABELS = {
    'juz-amma': 'Juz Amma (Surah 78–111)',
    'daily': 'Daily & Friday Recitations',
    'verses': 'Key Quranic Verses',
    'with-meaning': 'Name + Meaning (Long Form)',
    'rabbana': '40 Rabbana from the Quran',
    'nawawi': '40 Hadith of An-Nawawi',
    'qudsi': '40 Hadith Qudsi',
    'repeat-3x': 'Repeated 3× for Children',
    'morning-evening': 'Morning & Evening',
    'sleep': 'Sleep', 'waking': 'Waking', 'toilet': 'Toilet & Wudu',
    'wudu': 'Wudu', 'home': 'Home', 'mosque': 'Mosque', 'adhan': 'Adhan & Iqamah',
    'clothing': 'Clothing', 'prayer': 'Prayer', 'after-salah': 'After Salah',
    'distress': 'Distress & Anxiety', 'fear': 'Fear & Protection',
    'shaytan': 'Shaytan & Whisperings', 'debt': 'Debt', 'repentance': 'Repentance',
    'newborn': 'Newborn & Children', 'illness': 'Illness & Healing',
    'death': 'Death', 'funeral': 'Funeral & Graves', 'weather': 'Weather',
    'moon': 'Moon', 'fasting': 'Fasting & Ramadan', 'food': 'Food & Drink',
    'sneezing': 'Sneezing', 'marriage': 'Marriage & Family', 'anger': 'Anger',
    'gatherings': 'Gatherings', 'social': 'Social Etiquette',
    'protection': 'Protection', 'travel': 'Travel', 'market': 'Market',
    'animals': 'Animals', 'hajj': 'Hajj & Umrah', 'praise': 'Praise & Joy',
    'etiquette': 'Etiquette', 'tasbih': 'Tasbih', 'durood': 'Salawat',
    'ramadan': 'Ramadan', 'eid': 'Eid', 'friday': 'Friday', 'general': 'General',
}


def esc(value) -> str:
    return (str(value or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('|', '\\|'))


def truncate(value: str, size: int = 58) -> str:
    value = re.sub(r'\s+', ' ', str(value or '')).strip()
    return value if len(value) <= size else value[:size].rstrip() + '…'


def group(tracks: list[dict]) -> dict:
    out: dict[str, dict[str, list[dict]]] = {}
    for track in tracks:
        out.setdefault(track['category'], {}).setdefault(track.get('subcategory') or '', []).append(track)
    return out


def overview_table(catalog: dict) -> str:
    counts = catalog['stats']['categories']
    rows = [
        '| Folder | Category | Tracks | Highlights |',
        '|---|---|---:|---|',
    ]
    for category in CATEGORY_ORDER:
        if category not in counts:
            continue
        label, highlight = CATEGORY_LABELS.get(category, (category, ''))
        rows.append(f'| `audio/{category}/` | {label} | {counts[category]} | {highlight} |')
    rows.append(f"| **Total** | **All Categories** | **{catalog['stats']['totalTracks']}** | "
                f"**{catalog['stats']['totalSizeMB']} MB · ~{catalog['stats']['totalDurationMinutes']} min** |")
    return '\n'.join(rows)


def index_section(catalog: dict) -> str:
    grouped = group(catalog['tracks'])
    parts = []
    for category in CATEGORY_ORDER:
        if category not in grouped:
            continue
        label, _ = CATEGORY_LABELS.get(category, (category, ''))
        total = sum(len(v) for v in grouped[category].values())
        parts.append(f"### {label} (`audio/{category}/` — {total} Tracks)\n")
        for sub in sorted(grouped[category], key=lambda s: (s != '', s)):
            items = grouped[category][sub]
            title = SUB_LABELS.get(sub, sub.replace('-', ' ').title()) if sub else label
            parts.append(f"<details>\n<summary>{esc(title)} — {len(items)} tracks</summary>\n")
            parts.append('| # | File | Title (EN) | Arabic Preview | Source |')
            parts.append('|---:|---|---|---|---|')
            for number, track in enumerate(items, start=1):
                parts.append(
                    f"| {number} | `{track['file']}` | {esc(truncate(track['title'].get('en', ''), 90))} "
                    f"| {esc(truncate(track.get('arabic', ''), 52))} | {esc(track.get('source', ''))} |"
                )
            parts.append('\n</details>\n')
    return '\n'.join(parts)


def update_readme(catalog: dict) -> None:
    with open(README_PATH, 'r', encoding='utf-8') as fh:
        text = fh.read()
    stats = catalog['stats']

    text = re.sub(
        r'\*\*An open, offline-ready collection of .*?\*\*',
        f"**An open, offline-ready collection of {stats['totalTracks']} studio-quality male Arabic MP3 "
        f"recitations ({stats['totalSizeMB']} MB total, ~{stats['totalDurationMinutes']} minutes) with full "
        f"multilingual metadata — built for the Muslim ummah, web & mobile developers, PWAs, and AI chatbots.**",
        text, count=1)
    text = re.sub(r'tracks-\d+%20MP3s', f"tracks-{stats['totalTracks']}%20MP3s", text)
    text = re.sub(r'total%20size-[\d.]+%20MB', f"total%20size-{stats['totalSizeMB']}%20MB", text)

    text = re.sub(
        r'(## Collection Overview\n\n).*?(\n\n---\n\n## Quick Usage)',
        lambda m: m.group(1) + overview_table(catalog) + m.group(2),
        text, flags=re.S)
    text = re.sub(
        r'(## Complete Track Index\n\n).*?(\n\n---\n\n## Technical Specifications)',
        lambda m: m.group(1) + index_section(catalog) + m.group(2),
        text, flags=re.S)

    with open(README_PATH, 'w', encoding='utf-8') as fh:
        fh.write(text)


def update_llms(catalog: dict) -> None:
    stats = catalog['stats']
    with open(LLMS_PATH, 'r', encoding='utf-8') as fh:
        text = fh.read()

    text = re.sub(r'collection of \d+ studio-quality', f"collection of {stats['totalTracks']} studio-quality", text, count=1)
    text = re.sub(r'\(\d+(?:\.\d+)? MB total[^)]*\)', f"({stats['totalSizeMB']} MB total, ~{stats['totalDurationMinutes']} minutes)", text, count=1)

    lines = []
    for category in CATEGORY_ORDER:
        if category in stats['categories']:
            label, _ = CATEGORY_LABELS.get(category, (category, ''))
            lines.append(f"- `audio/{category}/` — **{stats['categories'][category]} tracks** — {label}")
    text = re.sub(
        r'## Categories & Track Counts\n.*?(?=\n## )',
        '## Categories & Track Counts\n' + '\n'.join(lines) + '\n',
        text, flags=re.S)
    text = re.sub(r'Total Audio Tracks\*\*: \d+ unique MP3 files \([^)]*\)',
                  f"Total Audio Tracks**: {stats['totalTracks']} unique MP3 files ({stats['totalSizeMB']} MB)", text)
    with open(LLMS_PATH, 'w', encoding='utf-8') as fh:
        fh.write(text)


def main() -> int:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    with open(CATALOG_PATH, 'r', encoding='utf-8') as fh:
        catalog = json.load(fh)
    update_readme(catalog)
    update_llms(catalog)
    print(f"README + llms.txt regenerated for {catalog['stats']['totalTracks']} tracks.")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
