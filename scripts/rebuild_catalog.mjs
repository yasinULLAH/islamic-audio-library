import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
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

function sha256(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}

function probeAudio(file) {
  try {
    const raw = execFileSync(
      'ffprobe',
      ['-v', 'error', '-show_entries',
        'format=duration,bit_rate:stream=codec_name,sample_rate,channels',
        '-of', 'json', file],
      { encoding: 'utf8', maxBuffer: 1024 * 1024 }
    );
    const json = JSON.parse(raw);
    const stream = (json.streams || [])[0] || {};
    const format = json.format || {};
    return {
      durationSeconds: format.duration ? Number(Number(format.duration).toFixed(2)) : null,
      bitrateKbps: format.bit_rate ? Math.round(Number(format.bit_rate) / 1000) : null,
      sampleRateHz: stream.sample_rate ? Number(stream.sample_rate) : null,
      channels: stream.channels ?? null,
      codec: stream.codec_name || 'mp3',
      probed: true,
    };
  } catch {
    return null;
  }
}

const catalog = JSON.parse(fs.readFileSync(CATALOG_PATH, 'utf8'));
const rawBase = catalog.rawBaseUrl || 'https://raw.githubusercontent.com/yasinULLAH/islamic-audio-library/main/';
const catCounts = {};
const subCounts = {};
const seenFiles = new Set();
const seenIds = new Set();
const duplicateIds = [];
const missing = [];
let totalBytes = 0;
let totalSeconds = 0;
let probedCount = 0;

for (const track of catalog.tracks) {
  const rel = String(track.file || '').replace(/\\/g, '/');
  const full = path.join(ROOT_DIR, rel);
  if (seenFiles.has(rel)) console.error('Duplicate file entry:', rel);
  if (seenIds.has(track.id)) duplicateIds.push(track.id);
  seenFiles.add(rel);
  seenIds.add(track.id);

  if (!fs.existsSync(full)) {
    missing.push(rel);
    continue;
  }
  const size = fs.statSync(full).size;
  track.file = rel;
  track.rawUrl = rawBase + rel;
  track.sizeBytes = size;
  track.sha256 = sha256(full);
  totalBytes += size;

  const probed = probeAudio(full);
  if (probed) {
    probedCount += 1;
    track.durationSeconds = probed.durationSeconds;
    track.bitrateKbps = probed.bitrateKbps;
    track.sampleRateHz = probed.sampleRateHz;
    track.channels = probed.channels;
    track.codec = probed.codec;
    if (probed.durationSeconds) totalSeconds += probed.durationSeconds;
  } else {
    // Fallback estimate for the documented 24 kHz / 48 kbps mono profile.
    track.durationSeconds = Number((size / 6000).toFixed(2));
    totalSeconds += track.durationSeconds;
  }

  catCounts[track.category] = (catCounts[track.category] || 0) + 1;
  const subKey = track.subcategory ? `${track.category}/${track.subcategory}` : track.category;
  subCounts[subKey] = (subCounts[subKey] || 0) + 1;
}

const diskFiles = walkMp3(AUDIO_ROOT);
const orphans = diskFiles.filter(f => !seenFiles.has(f));

catalog.schemaVersion = '2.0';
catalog.stats = {
  totalTracks: catalog.tracks.length,
  totalSizeBytes: totalBytes,
  totalSizeMB: Number((totalBytes / (1024 * 1024)).toFixed(2)),
  totalDurationSeconds: Math.round(totalSeconds),
  totalDurationMinutes: Math.round(totalSeconds / 60),
  categories: catCounts,
  subcategories: subCounts,
};

fs.writeFileSync(CATALOG_PATH, JSON.stringify(catalog, null, 2) + '\n', 'utf8');
fs.writeFileSync(CATALOG_MIN_PATH, JSON.stringify(catalog), 'utf8');

console.log(`Catalog validated: ${catalog.stats.totalTracks} tracks, ${catalog.stats.totalSizeMB} MB, ~${catalog.stats.totalDurationMinutes} min`);
console.log('Probed with ffprobe:', probedCount);
console.log('Categories:', catCounts);
if (duplicateIds.length) console.error('Duplicate track ids:', duplicateIds);
if (missing.length) console.error('Missing MP3 files:', missing);
if (orphans.length) console.warn('Unindexed MP3 files on disk:', orphans);
if (missing.length || duplicateIds.length) process.exit(1);
