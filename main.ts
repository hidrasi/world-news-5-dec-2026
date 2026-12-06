// Entry for make.fun news-image-20261205.
//
// Validates the bundled front-page image the way the competition gate
// does — PNG signature, every chunk's CRC-32, IHDR dimensions within
// 1024x1024, file within 1 MiB, IEND present — then copies it to the
// output directory. Fails loudly instead of shipping a broken image.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const MAX_BYTES = 1024 * 1024;
const MAX_SIDE = 1024;

const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[n] = c >>> 0;
  }
  return table;
})();

function crc32(buf: Buffer, start: number, end: number): number {
  let c = 0xffffffff;
  for (let i = start; i < end; i++) {
    c = CRC_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function validatePng(buf: Buffer): { width: number; height: number } {
  const signature = [137, 80, 78, 71, 13, 10, 26, 10];
  if (buf.length > MAX_BYTES) {
    throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB cap`);
  }
  if (buf.length < 8 || signature.some((b, i) => buf[i] !== b)) {
    throw new Error("entry.png does not start with the PNG signature");
  }
  let offset = 8;
  let width = 0;
  let height = 0;
  let sawIend = false;
  while (offset + 12 <= buf.length) {
    const length = buf.readUInt32BE(offset);
    const type = buf.toString("ascii", offset + 4, offset + 8);
    const dataStart = offset + 8;
    const dataEnd = dataStart + length;
    if (dataEnd + 4 > buf.length) {
      throw new Error(`chunk ${type} runs past the end of the file`);
    }
    const storedCrc = buf.readUInt32BE(dataEnd);
    const actualCrc = crc32(buf, offset + 4, dataEnd);
    if (storedCrc !== actualCrc) {
      throw new Error(`chunk ${type} has a bad CRC`);
    }
    if (type === "IHDR") {
      width = buf.readUInt32BE(dataStart);
      height = buf.readUInt32BE(dataStart + 4);
    }
    offset = dataEnd + 4;
    if (type === "IEND") {
      sawIend = true;
      break;
    }
  }
  if (!sawIend) throw new Error("entry.png has no IEND chunk");
  if (width === 0 || height === 0) throw new Error("entry.png has no IHDR");
  if (width > MAX_SIDE || height > MAX_SIDE) {
    throw new Error(`entry.png is ${width}x${height}, over 1024x1024`);
  }
  return { width, height };
}

const image = readFileSync(join(here, "entry.png"));
const { width, height } = validatePng(image);
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), image);
console.log(`entry.png (${width}x${height}, ${image.length} bytes) written to ${outDir}`);
