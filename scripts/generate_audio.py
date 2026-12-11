import argparse
import asyncio
import json
import os
import random
import re
import sys
import edge_tts

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_PATH = os.path.join(ROOT_DIR, 'catalog.json')
DEFAULT_VOICE = 'ar-SA-HamedNeural'
DEFAULT_RATE = '-8%'


def clean_arabic_for_tts(text: str) -> str:
    text = re.sub(r'[\u06D6-\u06ED\u06DD]', ' ', str(text or ''))
    text = re.sub(r'[۝۞]', '، ', text)
    text = text.replace('ﷺ', 'صلى الله عليه وسلم')
    return re.sub(r'\s+', ' ', text).strip()


async def list_arabic_voices():
    voices = await edge_tts.list_voices()
    ar_voices = [v for v in voices if str(v.get('Locale', '')).lower().startswith('ar-')]
    for v in sorted(ar_voices, key=lambda x: (x.get('Gender', ''), x.get('ShortName', ''))):
        print(f"{v['ShortName']:30s} | {v['Gender']:6s} | {v['Locale']}")


async def generate_one(sem, text: str, out_path: str, voice: str, rate: str, label: str, retries: int = 3) -> bool:
    async with sem:
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        cleaned = clean_arabic_for_tts(text)
        for attempt in range(retries):
            try:
                comm = edge_tts.Communicate(cleaned, voice, rate=rate)
                await comm.save(out_path)
                if os.path.exists(out_path) and os.path.getsize(out_path) > 300:
                    return True
            except Exception as exc:
                if attempt == retries - 1:
                    print(f"FAILED [{label}]: {exc}", flush=True)
                    return False
                await asyncio.sleep(1.0 * (attempt + 1) + random.random())
        return False


async def run_catalog(args):
    with open(args.catalog, 'r', encoding='utf-8') as f:
        catalog = json.load(f)

    tracks = catalog.get('tracks', [])
    if args.category:
        tracks = [t for t in tracks if t.get('category') == args.category]
    if args.id:
        tracks = [t for t in tracks if t.get('id') == args.id or args.id in (t.get('legacyIds') or [])]

    jobs = []
    for tr in tracks:
        out_path = os.path.join(ROOT_DIR, tr['file'])
        if not args.force and os.path.exists(out_path) and os.path.getsize(out_path) > 300:
            continue
        text = tr.get('tts') or tr.get('arabic') or ''
        if not str(text).strip():
            continue
        jobs.append((tr['id'], text, out_path, tr.get('rate') or args.rate))

    if not jobs:
        print('All matching audio files already exist. Use --force to regenerate.')
        return 0

    print(f'Generating {len(jobs)} tracks with voice={args.voice} rate={args.rate}...')
    sem = asyncio.Semaphore(max(1, args.concurrency))
    ok = 0
    batch_size = max(1, args.batch_size)
    for i in range(0, len(jobs), batch_size):
        batch = jobs[i:i + batch_size]
        results = await asyncio.gather(*(generate_one(sem, txt, out, args.voice, rate, tid) for tid, txt, out, rate in batch))
        ok += sum(1 for r in results if r)
        print(f'Progress: {min(i + batch_size, len(jobs))}/{len(jobs)} (ok={ok})', flush=True)

    print(f'Finished: {ok}/{len(jobs)} generated successfully.')
    return 0 if ok == len(jobs) else 1


def parse_args():
    p = argparse.ArgumentParser(description='Generate studio male Arabic MP3 recitations from catalog.json or custom Arabic text.')
    p.add_argument('--catalog', default=CATALOG_PATH, help='Path to catalog.json')
    p.add_argument('--voice', default=DEFAULT_VOICE, help='Edge neural voice (default: ar-SA-HamedNeural)')
    p.add_argument('--rate', default=DEFAULT_RATE, help='Speaking rate adjustment (default: -8%%)')
    p.add_argument('--concurrency', type=int, default=32, help='Max concurrent requests (default: 32)')
    p.add_argument('--batch-size', type=int, default=96, help='Progress batch size (default: 96)')
    p.add_argument('--category', default=None, help='Generate only a specific category (e.g. hadith, adhkar, duas)')
    p.add_argument('--id', default=None, help='Generate only a specific track id or legacyId')
    p.add_argument('--force', action='store_true', help='Overwrite existing MP3 files')
    p.add_argument('--text', default=None, help='Generate a single custom Arabic text clip')
    p.add_argument('--out', default=None, help='Output MP3 path when using --text')
    p.add_argument('--list-voices', action='store_true', help='List all available Arabic Edge neural voices')
    return p.parse_args()


async def main_async():
    args = parse_args()
    if args.list_voices:
        await list_arabic_voices()
        return 0
    if args.text:
        if not args.out:
            print('Error: --out is required when using --text', file=sys.stderr)
            return 2
        sem = asyncio.Semaphore(1)
        ok = await generate_one(sem, args.text, args.out, args.voice, args.rate, os.path.basename(args.out))
        if ok:
            print(f'Saved: {args.out} ({os.path.getsize(args.out)} bytes)')
            return 0
        return 1
    return await run_catalog(args)


if __name__ == '__main__':
    sys.exit(asyncio.run(main_async()))
