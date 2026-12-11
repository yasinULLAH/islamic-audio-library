import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.dirname(__dirname);
const CATALOG_PATH = path.join(ROOT_DIR, 'catalog.json');
const CATALOG_MIN_PATH = path.join(ROOT_DIR, 'catalog.min.json');
const AUDIO_ROOT = path.join(ROOT_DIR, 'audio');

function walkMp3(dir, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walkMp3(full, out);
    else if (entry.isFile() && entry.name.toLowerCase().endsWith('.mp3')) {
      out.push(path.relative(ROOT_DIR, full).replace(/\\/g, '/'));
    }
  }
  return out;
}

const catalog = JSON.parse(fs.readFileSync(CATALOG_PATH, 'utf8'));
const rawBase = catalog.rawBaseUrl || 'https://raw.githubusercontent.com/yasinULLAH/islamic-audio-library/main/';
const catCounts = {};
const seenFiles = new Set();
const missing = [];
let totalBytes = 0;

for (const track of catalog.tracks) {
  const rel = String(track.file || '').replace(/\\/g, '/');
  const full = path.join(ROOT_DIR, rel);
  seenFiles.add(rel);
  if (!fs.existsSync(full)) {
    missing.push(rel);
    continue;
  }
  const size = fs.statSync(full).size;
  track.file = rel;
  track.rawUrl = rawBase + rel;
  track.sizeBytes = size;
  totalBytes += size;
  catCounts[track.category] = (catCounts[track.category] || 0) + 1;
}

const diskFiles = walkMp3(AUDIO_ROOT);
const orphans = diskFiles.filter(f => !seenFiles.has(f));

catalog.stats = {
  totalTracks: catalog.tracks.length,
  totalSizeBytes: totalBytes,
  totalSizeMB: Number((totalBytes / (1024 * 1024)).toFixed(2)),
  categories: catCounts
};

fs.writeFileSync(CATALOG_PATH, JSON.stringify(catalog, null, 2) + '\n', 'utf8');
fs.writeFileSync(CATALOG_MIN_PATH, JSON.stringify(catalog), 'utf8');

console.log(`Catalog validated: ${catalog.stats.totalTracks} tracks, ${catalog.stats.totalSizeMB} MB`);
console.log('Categories:', catCounts);
if (missing.length) {
  console.error('Missing MP3 files:', missing);
  process.exit(1);
}
if (orphans.length) {
  console.warn('Unindexed MP3 files on disk:', orphans);
}
