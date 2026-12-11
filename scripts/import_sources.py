"""Download and cache canonical Arabic source texts used by the expansion packs.

Sources
-------
- Quran (Uthmani): https://api.alquran.cloud  (AlQuran Cloud, open API)
- Hadith (Arabic + English): https://github.com/fawazahmed0/hadith-api
- Hisn al-Muslim adhkar: https://github.com/rn0x/Adhkar-json

The cache lives in data/cache/ and is safe to commit. Re-running the script
only downloads files that are missing unless --force is passed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_DIR = os.path.join(ROOT_DIR, 'data', 'cache')
QURAN_DIR = os.path.join(CACHE_DIR, 'quran')
HADITH_DIR = os.path.join(CACHE_DIR, 'hadith')

QURAN_API = 'https://api.alquran.cloud/v1'
HADITH_API = 'https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions'
ADHKAR_URL = 'https://raw.githubusercontent.com/rn0x/Adhkar-json/main/adhkar.json'

HADITH_EDITIONS = [
    'ara-nawawi', 'eng-nawawi',
    'ara-qudsi', 'eng-qudsi',
    'ara-riyadussalihin', 'eng-riyadussalihin',
]


def fetch(url: str, timeout: int = 40) -> bytes:
    req = urllib.request.Request(url, headers={'User-Agent': 'islamic-audio-library/2.0'})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def write_if_needed(path: str, payload: bytes, force: bool) -> str:
    if os.path.exists(path) and not force and os.path.getsize(path) > 0:
        return 'cached'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as fh:
        fh.write(payload)
    return 'downloaded'


def import_quran(force: bool) -> None:
    print('Importing Quran (Uthmani) 1-114 ...')
    for number in range(1, 115):
        path = os.path.join(QURAN_DIR, f'{number:03d}.json')
        if os.path.exists(path) and not force:
            continue
        url = f'{QURAN_API}/surah/{number}/quran-uthmani'
        try:
            payload = fetch(url)
        except Exception as exc:  # noqa: BLE001
            print(f'  surah {number}: FAILED {exc}', file=sys.stderr)
            continue
        write_if_needed(path, payload, force=True)
        if number % 20 == 0:
            print(f'  ... {number}/114')
    print('  Quran cache ready.')


def import_hadith(force: bool) -> None:
    print('Importing hadith editions ...')
    for edition in HADITH_EDITIONS:
        path = os.path.join(HADITH_DIR, f'{edition}.json')
        if os.path.exists(path) and not force:
            print(f'  {edition}: cached')
            continue
        try:
            payload = fetch(f'{HADITH_API}/{edition}.json', timeout=90)
        except Exception as exc:  # noqa: BLE001
            print(f'  {edition}: FAILED {exc}', file=sys.stderr)
            continue
        write_if_needed(path, payload, force=True)
        size = os.path.getsize(path) // 1024
        print(f'  {edition}: {size} KB')


def import_adhkar(force: bool) -> None:
    path = os.path.join(CACHE_DIR, 'adhkar.json')
    print('Importing Hisn al-Muslim adhkar ...')
    payload = fetch(ADHKAR_URL, timeout=90)
    action = write_if_needed(path, payload, force)
    data = json.loads(payload.decode('utf-8'))
    items = sum(len(c.get('array', [])) for c in data)
    print(f'  {action}: {len(data)} chapters / {items} supplications')


def main() -> int:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--force', action='store_true', help='Re-download existing files')
    parser.add_argument('--only', choices=['quran', 'hadith', 'adhkar'], default=None)
    args = parser.parse_args()

    os.makedirs(CACHE_DIR, exist_ok=True)
    if args.only in (None, 'quran'):
        import_quran(args.force)
    if args.only in (None, 'hadith'):
        import_hadith(args.force)
    if args.only in (None, 'adhkar'):
        import_adhkar(args.force)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
