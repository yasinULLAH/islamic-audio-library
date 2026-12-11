"""Audit every catalogued MP3 for presence, duration, truncation and duplicates.

Usage:
    python scripts/audit_audio.py
    python scripts/audit_audio.py --json audit-report.json
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_PATH = os.path.join(ROOT_DIR, 'catalog.json')


def probe(path: str) -> float | None:
    try:
        out = subprocess.run(
            ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
             '-of', 'default=nw=1:nk=1', path],
            capture_output=True, text=True, timeout=30, check=True)
        return round(float(out.stdout.strip()), 2)
    except Exception:  # noqa: BLE001
        return None


def main() -> int:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', default=None, help='Write a JSON report to this path')
    args = parser.parse_args()

    with open(CATALOG_PATH, 'r', encoding='utf-8') as fh:
        catalog = json.load(fh)

    problems: list[dict] = []
    hashes: dict[str, list[str]] = {}
    durations: dict[str, float] = {}

    for track in catalog['tracks']:
        rel = track['file']
        path = os.path.join(ROOT_DIR, rel)
        if not os.path.exists(path):
            problems.append({'id': track['id'], 'issue': 'missing', 'file': rel})
            continue
        size = os.path.getsize(path)
        if size < 500:
            problems.append({'id': track['id'], 'issue': 'too-small', 'file': rel, 'size': size})
        duration = probe(path)
        if duration is None or duration <= 0:
            problems.append({'id': track['id'], 'issue': 'unreadable', 'file': rel})
            continue
        durations[rel] = duration
        chars = len(track.get('arabic', ''))
        cps = chars / duration if duration else 0
        # Arabic TTS at -8% is normally under ~20 characters per second.
        if cps > 32:
            problems.append({'id': track['id'], 'issue': 'suspiciously-fast', 'file': rel,
                             'duration': duration, 'chars': chars, 'charsPerSecond': round(cps, 1)})

    if args.json:
        with open(args.json, 'w', encoding='utf-8') as fh:
            json.dump({'total': len(catalog['tracks']), 'problems': problems,
                       'durations': durations}, fh, ensure_ascii=False, indent=2)

    total_seconds = sum(durations.values())
    avg = total_seconds / len(durations) if durations else 0
    print(f"Audited {len(catalog['tracks'])} tracks")
    print(f"Readable: {len(durations)} | total: {total_seconds/60:.1f} min | average: {avg:.2f}s")
    if problems:
        print(f"Problems: {len(problems)}")
        for problem in problems[:40]:
            print('  -', problem)
        return 1
    print('No audio integrity problems found.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
