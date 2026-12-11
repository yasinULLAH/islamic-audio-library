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
    'meanings': 'Name + Meaning (Long Form)',
    'rabbana': '40 Rabbana from the Quran',
    'nawawi': '40 Hadith of An-Nawawi',
    'qudsi': '40 Hadith Qudsi',
    'repeat-3x': 'Repeated 3× for Children',
    '3x': 'Repeated 3× for Children',
    'morning-evening': 'Morning & Evening',
    'morning': 'Morning',
    'evening': 'Evening',
    'sleep': 'Sleep',
    'waking': 'Waking',
    'toilet': 'Toilet & Wudu',
    'wudu': 'Wudu',
    'home': 'Home',
    'mosque': 'Mosque',
    'adhan': 'Adhan & Iqamah',
    'clothing': 'Clothing',
    'prayer': 'Prayer',
    'after-salah': 'After Salah',
    'distress': 'Distress & Anxiety',
    'fear': 'Fear & Protection',
    'shaytan': 'Shaytan & Whisperings',
    'debt': 'Debt',
    'repentance': 'Repentance',
    'newborn': 'Newborn & Children',
    'illness': 'Illness & Healing',
    'death': 'Death',
    'funeral': 'Funeral & Graves',
    'weather': 'Weather',
    'moon': 'Moon',
    'fasting': 'Fasting & Ramadan',
    'food': 'Food & Drink',
    'sneezing': 'Sneezing',
    'marriage': 'Marriage & Family',
    'anger': 'Anger',
    'gatherings': 'Gatherings',
    'social': 'Social Etiquette',
    'protection': 'Protection',
    'travel': 'Travel',
    'market': 'Market',
    'animals': 'Animals',
    'hajj': 'Hajj & Umrah',
    'praise': 'Praise & Joy',
    'etiquette': 'Etiquette',
    'tasbih': 'Tasbih',
    'durood': 'Salawat',
    'ramadan': 'Ramadan',
    'eid': 'Eid',
    'friday': 'Friday',
    'general': 'General',
}

DISCLAIMER_FOOTER = (
    '\n---\n\n'
    '> **Notice**: All audio tracks are generated automatically using Python scripts (`edge-tts`), '
    'so errors, mispronunciations, or mis-audio can happen. Please verify carefully and '
    '**create a Pull Request** for any fixes.\n\n'
    '**License**: Public Domain ([CC0 1.0 Universal]({license_rel})) — 100% free for all uses and all users, no copyright.  \n'
    '*May Allah ﷻ accept this work on behalf of Yasin Ullah with \'afiyah. Ameen.*\n'
)


def esc(value) -> str:
    return (str(value or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('|', '\\|'))


def truncate(value: str, size: int = 58) -> str:
    value = re.sub(r'\s+', ' ', str(value or '')).strip()
    return value if len(value) <= size else value[:size].rstrip() + '…'


def fmt_size(total_bytes: int) -> str:
    if total_bytes >= 1024 * 1024:
        return f'{total_bytes / (1024 * 1024):.2f} MB'
    return f'{total_bytes / 1024:.1f} KB'


def fmt_duration(seconds: float) -> str:
    if seconds >= 60:
        mins = int(seconds // 60)
        secs = int(round(seconds % 60))
        return f'{mins}m {secs:02d}s'
    return f'{seconds:.1f}s'


def rel_prefix(folder_rel: str) -> str:
    depth = len([p for p in folder_rel.split('/') if p])
    return '../' * depth


def breadcrumb(folder_rel: str) -> str:
    parts = [p for p in folder_rel.split('/') if p]
    depth = len(parts)
    links = [f'[Home]({"../" * depth}README.md)']
    for i, part in enumerate(parts):
        up = depth - 1 - i
        if up == 0:
            links.append(f'`{part}/`')
        else:
            links.append(f'[`{part}/`]({"../" * up}README.md)')
    return ' / '.join(links)


def group_by_category_and_dir(tracks: list[dict]) -> dict[str, dict[str, list[dict]]]:
    out: dict[str, dict[str, list[dict]]] = {}
    for track in tracks:
        folder = os.path.dirname(track['file']).replace('\\', '/')
        out.setdefault(track['category'], {}).setdefault(folder, []).append(track)
    return out


def folder_label(category: str, folder: str) -> str:
    cat_root = f'audio/{category}'
    if folder == cat_root:
        return CATEGORY_LABELS.get(category, (category, ''))[0]
    sub = folder[len(cat_root) + 1:]
    return SUB_LABELS.get(sub, sub.replace('-', ' ').title())


def overview_table(catalog: dict) -> str:
    counts = catalog['stats']['categories']
    grouped = group_by_category_and_dir(catalog['tracks'])
    rows = [
        '| Folder | Category | Tracks | Highlights |',
        '|---|---|---:|---|',
    ]
    for category in CATEGORY_ORDER:
        if category not in counts:
            continue
        label, highlight = CATEGORY_LABELS.get(category, (category, ''))
        cat_path = f'audio/{category}/'
        rows.append(f'| [`{cat_path}`]({cat_path}) | [{label}]({cat_path}) | {counts[category]} | {highlight} |')
    rows.append(
        f"| **[`audio/`](audio/)** | **All Categories** | **{catalog['stats']['totalTracks']}** | "
        f"**{catalog['stats']['totalSizeMB']} MB · ~{catalog['stats']['totalDurationMinutes']} min** |"
    )

    dir_lines = [
        '\n### Direct Folder & Subcategory Links\n',
        '- **Repository Folders**: [`audio/`](audio/) · [`data/`](data/) ([`data/expansion/`](data/expansion/), [`data/cache/`](data/cache/)) · [`docs/`](docs/) ([`EXPANSION.md`](docs/EXPANSION.md), [`VERIFICATION.md`](docs/VERIFICATION.md)) · [`scripts/`](scripts/)',
    ]
    for category in CATEGORY_ORDER:
        if category not in grouped:
            continue
        label, _ = CATEGORY_LABELS.get(category, (category, ''))
        cat_root = f'audio/{category}'
        subfolders = sorted(f for f in grouped[category] if f != cat_root)
        if subfolders:
            sub_links = ' · '.join(
                f'[{esc(folder_label(category, sf))}]({sf}/) ({len(grouped[category][sf])})'
                for sf in subfolders
            )
            dir_lines.append(f'- **[{label}]({cat_root}/)**: {sub_links}')
        else:
            total = len(grouped[category].get(cat_root, []))
            dir_lines.append(f'- **[{label}]({cat_root}/)** ({total} tracks)')

    return '\n'.join(rows) + '\n' + '\n'.join(dir_lines)


def index_section(catalog: dict) -> str:
    grouped = group_by_category_and_dir(catalog['tracks'])
    parts = []
    for category in CATEGORY_ORDER:
        if category not in grouped:
            continue
        label, _ = CATEGORY_LABELS.get(category, (category, ''))
        cat_root = f'audio/{category}'
        total = sum(len(v) for v in grouped[category].values())
        parts.append(f'### [{label}]({cat_root}/) ([`{cat_root}/`]({cat_root}/) — {total} Tracks)\n')
        for folder in sorted(grouped[category], key=lambda f: (f != cat_root, f)):
            items = grouped[category][folder]
            title = folder_label(category, folder)
            parts.append(f'<details>\n<summary>{esc(title)} — {len(items)} tracks</summary>\n')
            parts.append(f'Folder: [`{folder}/`]({folder}/)\n')
            parts.append('| # | File | Title (EN) | Arabic Preview | Source |')
            parts.append('|---:|---|---|---|---|')
            for number, track in enumerate(items, start=1):
                parts.append(
                    f"| {number} | [`{track['file']}`]({track['file']}) | {esc(truncate(track['title'].get('en', ''), 90))} "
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

    with open(README_PATH, 'w', encoding='utf-8', newline='\n') as fh:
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
    text = re.sub(
        r'Total Audio Tracks\*\*: \d+ unique MP3 files \([^)]*\)',
        f"Total Audio Tracks**: {stats['totalTracks']} unique MP3 files ({stats['totalSizeMB']} MB)",
        text)
    with open(LLMS_PATH, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)


def write_md(rel_path: str, content: str) -> None:
    full = os.path.join(ROOT_DIR, rel_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(content.rstrip() + '\n')


def track_table(items: list[dict]) -> str:
    rows = [
        '| # | File | Title (EN) | Arabic | Duration | Size | Source |',
        '|---:|---|---|---|---:|---:|---|',
    ]
    for idx, tr in enumerate(items, start=1):
        fname = os.path.basename(tr['file'])
        dur = fmt_duration(float(tr.get('durationSeconds') or 0))
        sz = fmt_size(int(tr.get('sizeBytes') or 0))
        rows.append(
            f"| {idx} | [`{fname}`]({fname}) | {esc(truncate(tr['title'].get('en', ''), 80))} "
            f"| {esc(truncate(tr.get('arabic', ''), 60))} | {dur} | {sz} | {esc(tr.get('source', ''))} |"
        )
    return '\n'.join(rows)


def generate_audio_readmes(catalog: dict) -> int:
    grouped = group_by_category_and_dir(catalog['tracks'])
    count = 0

    cat_rows = [
        '| Folder | Category | Tracks | Size | Duration | Highlights |',
        '|---|---|---:|---:|---:|---|',
    ]
    for category in CATEGORY_ORDER:
        if category not in grouped:
            continue
        all_tracks = [t for lst in grouped[category].values() for t in lst]
        t_bytes = sum(int(t.get('sizeBytes') or 0) for t in all_tracks)
        t_secs = sum(float(t.get('durationSeconds') or 0) for t in all_tracks)
        label, highlight = CATEGORY_LABELS.get(category, (category, ''))
        cat_rows.append(
            f'| [`{category}/`]({category}/) | [{label}]({category}/) | {len(all_tracks)} '
            f'| {fmt_size(t_bytes)} | {fmt_duration(t_secs)} | {highlight} |'
        )

    audio_md = (
        f'{breadcrumb("audio")}\n\n'
        f'# Audio Library (`audio/`)\n\n'
        f"Browse all **{catalog['stats']['totalTracks']}** offline male Arabic MP3 recitations "
        f"(`{catalog['stats']['totalSizeMB']} MB`, `~{catalog['stats']['totalDurationMinutes']} min`) "
        f'organized into **14** categories.\n\n'
        + '\n'.join(cat_rows)
        + DISCLAIMER_FOOTER.format(license_rel='../LICENSE')
    )
    write_md('audio/README.md', audio_md)
    count += 1

    for category in CATEGORY_ORDER:
        if category not in grouped:
            continue
        label, highlight = CATEGORY_LABELS.get(category, (category, ''))
        cat_rel = f'audio/{category}'
        all_tracks = [t for lst in grouped[category].values() for t in lst]
        t_bytes = sum(int(t.get('sizeBytes') or 0) for t in all_tracks)
        t_secs = sum(float(t.get('durationSeconds') or 0) for t in all_tracks)
        direct_tracks = grouped[category].get(cat_rel, [])
        subfolders = sorted(f for f in grouped[category] if f != cat_rel)

        sections = [
            f'{breadcrumb(cat_rel)}\n',
            f'# {label} (`{cat_rel}/`)\n',
            f'{highlight}\n',
            f'- **Total Tracks**: {len(all_tracks)}',
            f'- **Total Size**: {fmt_size(t_bytes)}',
            f'- **Total Duration**: {fmt_duration(t_secs)}\n',
        ]

        if subfolders:
            sections.append('## Subfolders\n')
            sections.append('| Subfolder | Collection | Tracks | Size | Duration |')
            sections.append('|---|---|---:|---:|---:|')
            for sf in subfolders:
                sf_tracks = grouped[category][sf]
                sf_name = sf[len(cat_rel) + 1:]
                sf_label = folder_label(category, sf)
                sf_bytes = sum(int(t.get('sizeBytes') or 0) for t in sf_tracks)
                sf_secs = sum(float(t.get('durationSeconds') or 0) for t in sf_tracks)
                sections.append(
                    f'| [`{sf_name}/`]({sf_name}/) | [{esc(sf_label)}]({sf_name}/) | {len(sf_tracks)} '
                    f'| {fmt_size(sf_bytes)} | {fmt_duration(sf_secs)} |'
                )
            sections.append('')

        if direct_tracks:
            sections.append('## Tracks\n')
            sections.append(track_table(direct_tracks))

        sections.append(DISCLAIMER_FOOTER.format(license_rel=rel_prefix(cat_rel) + 'LICENSE'))
        write_md(f'{cat_rel}/README.md', '\n'.join(sections))
        count += 1

        for sf in subfolders:
            sf_tracks = grouped[category][sf]
            sf_label = folder_label(category, sf)
            sf_bytes = sum(int(t.get('sizeBytes') or 0) for t in sf_tracks)
            sf_secs = sum(float(t.get('durationSeconds') or 0) for t in sf_tracks)
            sf_md = (
                f'{breadcrumb(sf)}\n\n'
                f'# {label} — {sf_label} (`{sf}/`)\n\n'
                f'- **Tracks**: {len(sf_tracks)}\n'
                f'- **Total Size**: {fmt_size(sf_bytes)}\n'
                f'- **Total Duration**: {fmt_duration(sf_secs)}\n\n'
                f'## Tracks\n\n'
                + track_table(sf_tracks)
                + DISCLAIMER_FOOTER.format(license_rel=rel_prefix(sf) + 'LICENSE')
            )
            write_md(f'{sf}/README.md', sf_md)
            count += 1

    return count


def generate_support_readmes() -> int:
    count = 0

    docs_md = (
        f'{breadcrumb("docs")}\n\n'
        '# Documentation (`docs/`)\n\n'
        '| Document | Description |\n'
        '|---|---|\n'
        '| [`EXPANSION.md`](EXPANSION.md) | Overview of the v2.0 expansion packs, canonical text sources, and build pipeline |\n'
        '| [`VERIFICATION.md`](VERIFICATION.md) | Scholarly & audio verification checklist, automated TTS notice, and public domain note |\n'
        + DISCLAIMER_FOOTER.format(license_rel='../LICENSE')
    )
    write_md('docs/README.md', docs_md)
    count += 1

    scripts_md = (
        f'{breadcrumb("scripts")}\n\n'
        '# Generation & Maintenance Scripts (`scripts/`)\n\n'
        'Full reproducible Python & Node.js pipeline used to build, generate, audit, and document the library.\n\n'
        '| Script | Purpose |\n'
        '|---|---|\n'
        '| [`requirements.txt`](requirements.txt) | Python dependency (`edge-tts`) |\n'
        '| [`import_sources.py`](import_sources.py) | Downloads & caches canonical Quran (Uthmani), Nawawi/Qudsi Hadith, and Hisn al-Muslim texts in `data/cache/` |\n'
        '| [`build_expansion.py`](build_expansion.py) | Idempotently builds all v2.0 expansion pack entries into `catalog.json` |\n'
        '| [`generate_audio.py`](generate_audio.py) | Async studio male Arabic MP3 generator (`ar-SA-HamedNeural`) |\n'
        '| [`rebuild_catalog.mjs`](rebuild_catalog.mjs) | Validates MP3s on disk, adds `sha256` & `ffprobe` metadata, rebuilds `catalog.json` and `catalog.min.json` |\n'
        '| [`audit_audio.py`](audit_audio.py) | Audits every track for missing, unreadable, too-small, or suspiciously fast/truncated audio |\n'
        '| [`build_readme.py`](build_readme.py) | Regenerates the root `README.md`, `llms.txt`, and all folder `README.md` indexes |\n'
        + DISCLAIMER_FOOTER.format(license_rel='../LICENSE')
    )
    write_md('scripts/README.md', scripts_md)
    count += 1

    data_md = (
        f'{breadcrumb("data")}\n\n'
        '# Data & Source Texts (`data/`)\n\n'
        '| Folder | Description |\n'
        '|---|---|\n'
        '| [`cache/`](cache/) | Cached canonical Arabic & multilingual JSON datasets (Quran, Hadith, Hisn al-Muslim) fetched by `scripts/import_sources.py` |\n'
        '| [`expansion/`](expansion/) | Curated JSON pack definitions used by `scripts/build_expansion.py` |\n'
        + DISCLAIMER_FOOTER.format(license_rel='../LICENSE')
    )
    write_md('data/README.md', data_md)
    count += 1

    exp_dir = os.path.join(ROOT_DIR, 'data', 'expansion')
    exp_files = sorted(f for f in os.listdir(exp_dir) if f.endswith('.json'))
    exp_rows = ['| File | Size |', '|---|---:|']
    for f in exp_files:
        sz = fmt_size(os.path.getsize(os.path.join(exp_dir, f)))
        exp_rows.append(f'| [`{f}`]({f}) | {sz} |')
    exp_md = (
        f'{breadcrumb("data/expansion")}\n\n'
        '# Curated Expansion Packs (`data/expansion/`)\n\n'
        'Curated JSON pack sources read by [`scripts/build_expansion.py`](../../scripts/build_expansion.py).\n\n'
        + '\n'.join(exp_rows)
        + DISCLAIMER_FOOTER.format(license_rel='../../LICENSE')
    )
    write_md('data/expansion/README.md', exp_md)
    count += 1

    cache_md = (
        f'{breadcrumb("data/cache")}\n\n'
        '# Cached Canonical Source Texts (`data/cache/`)\n\n'
        'Downloaded and cached by [`scripts/import_sources.py`](../../scripts/import_sources.py) for offline reproducibility.\n\n'
        '| Entry | Description |\n'
        '|---|---|\n'
        '| [`adhkar.json`](adhkar.json) | Complete Hisn al-Muslim corpus (`rn0x/Adhkar-json`) |\n'
        '| [`hadith/`](hadith/) | Arabic & English Nawawi 40 and Qudsi 40 editions (`fawazahmed0/hadith-api`) |\n'
        '| [`quran/`](quran/) | All 114 Uthmani Quran surahs plus multilingual editions (`api.alquran.cloud`) |\n'
        + DISCLAIMER_FOOTER.format(license_rel='../../LICENSE')
    )
    write_md('data/cache/README.md', cache_md)
    count += 1

    hadith_dir = os.path.join(ROOT_DIR, 'data', 'cache', 'hadith')
    hadith_files = sorted(f for f in os.listdir(hadith_dir) if f.endswith('.json'))
    hadith_rows = ['| File | Size |', '|---|---:|']
    for f in hadith_files:
        sz = fmt_size(os.path.getsize(os.path.join(hadith_dir, f)))
        hadith_rows.append(f'| [`{f}`]({f}) | {sz} |')
    hadith_md = (
        f'{breadcrumb("data/cache/hadith")}\n\n'
        '# Cached Hadith Editions (`data/cache/hadith/`)\n\n'
        'Arabic and English Hadith datasets cached from `fawazahmed0/hadith-api`.\n\n'
        + '\n'.join(hadith_rows)
        + DISCLAIMER_FOOTER.format(license_rel='../../../LICENSE')
    )
    write_md('data/cache/hadith/README.md', hadith_md)
    count += 1

    quran_dir = os.path.join(ROOT_DIR, 'data', 'cache', 'quran')
    quran_files = sorted(f for f in os.listdir(quran_dir) if f.endswith('.json'))
    surah_count = sum(1 for f in quran_files if re.match(r'^\d{3}\.json$', f))
    surah_ed_count = sum(1 for f in quran_files if f.startswith('surah-'))
    ayah_ed_count = sum(1 for f in quran_files if f.startswith('ayah-'))
    quran_total_bytes = sum(os.path.getsize(os.path.join(quran_dir, f)) for f in quran_files)
    quran_md = (
        f'{breadcrumb("data/cache/quran")}\n\n'
        '# Cached Quran Texts & Editions (`data/cache/quran/`)\n\n'
        'Canonical Uthmani Arabic and multilingual (EN/UR/ID) Quran JSON files cached from `api.alquran.cloud`.\n\n'
        f'- **Total JSON files**: {len(quran_files)} ({fmt_size(quran_total_bytes)})\n'
        f'- **Uthmani Surahs (`001.json`–`114.json`)**: {surah_count}\n'
        f'- **Multilingual Surah Editions (`surah-*-editions.json`)**: {surah_ed_count}\n'
        f'- **Multilingual Ayah Editions (`ayah-*-editions.json`)**: {ayah_ed_count}\n'
        f'- **Metadata**: [`meta.json`](meta.json)\n'
        + DISCLAIMER_FOOTER.format(license_rel='../../../LICENSE')
    )
    write_md('data/cache/quran/README.md', quran_md)
    count += 1

    return count


def main() -> int:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    with open(CATALOG_PATH, 'r', encoding='utf-8') as fh:
        catalog = json.load(fh)
    update_readme(catalog)
    update_llms(catalog)
    audio_count = generate_audio_readmes(catalog)
    support_count = generate_support_readmes()
    print(f"README + llms.txt + {audio_count + support_count} folder READMEs regenerated for {catalog['stats']['totalTracks']} tracks.")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
