#!/usr/bin/env node
// Generates one MongoDB Extended JSON v2 document per line for mongoimport.
// All records refer to the same product/shop; MongoDB assigns a separate _id.

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const defaults = {
  count: 1000,
  output: path.join(__dirname, "..", "..", "TestData", "tiki_price_records_2.jsonl"),
  start: null,
  intervalMinutes: 1,
  days: 30,
  minPrice: 100000,
  maxPrice: 150000,
  priceStep: 1000,
  seed: 270508460,
};

const flags = {
  "--count": "count",
  "--output": "output",
  "--days": "days",
  "--start": "start",
  "--interval-minutes": "intervalMinutes",
  "--interval-hours": "intervalHours",
  "--min-price": "minPrice",
  "--max-price": "maxPrice",
  "--price-step": "priceStep",
  "--seed": "seed",
};

function usage() {
  console.log(`Usage: node generate_tiki_price_records.js [options]

  --count N             Number of records (default: ${defaults.count})
  --output FILE         Output .jsonl path (default: TestData/tiki_price_records_1.jsonl)
  --days N              Spread randomly over the last N UTC calendar days (default: ${defaults.days})
  --min-price N         Lowest price in VND (default: ${defaults.minPrice})
  --max-price N         Highest price in VND (default: ${defaults.maxPrice})
  --price-step N        Price increment in VND (default: ${defaults.priceStep})
  --seed N              Random seed for prices and day placement
  --start ISO_DATE      Use the old evenly spaced schedule from this time
  --interval-minutes N  Use an evenly spaced schedule, N minutes apart
  --interval-hours N    Use an evenly spaced schedule, N hours apart
  --help                Show this help

By default records cover multiple days, including multiple crawls on some days.
Every crawl timestamp is unique and records are sorted by crawl time.
Use --start or --interval-minutes/--interval-hours for the old schedule.

Example:
  node generate_tiki_price_records.js --count 1000 --days 30 --output TestData/tiki_price_records_1.jsonl`);
}

function parseArgs(argv) {
  const options = { ...defaults };
  for (let i = 0; i < argv.length; i += 2) {
    const flag = argv[i];
    if (flag === "--help") {
      usage();
      process.exit(0);
    }
    if (!Object.hasOwn(flags, flag) || argv[i + 1] === undefined) {
      throw new Error(`Invalid or incomplete option: ${flag}`);
    }
    options[flags[flag]] = argv[i + 1];
  }

  for (const key of [
    "count",
    "days",
    "intervalMinutes",
    "minPrice",
    "maxPrice",
    "priceStep",
    "seed",
  ]) {
    const value = Number(options[key]);
    if (!Number.isSafeInteger(value))
      throw new Error(`${key} must be an integer`);
    options[key] = value;
  }
  if (options.count < 1 || options.count > 1000000)
    throw new Error("count must be 1–1,000,000");
  if (options.days < 1 || options.days > 3650)
    throw new Error("days must be 1–3,650");
  if (options.intervalMinutes < 1)
    throw new Error("interval-minutes must be positive");
  if (options.intervalHours !== undefined) {
    if (argv.includes("--interval-minutes"))
      throw new Error("Use either --interval-hours or --interval-minutes");
    const hours = Number(options.intervalHours);
    if (!Number.isSafeInteger(hours) || hours < 1)
      throw new Error("interval-hours must be a positive integer");
    options.intervalMinutes = hours * 60;
  }
  if (
    options.minPrice < 0 ||
    options.maxPrice > 2147483647 ||
    options.minPrice > options.maxPrice
  ) {
    throw new Error("Prices must be ordered, nonnegative BSON int32 values");
  }
  if (options.priceStep < 1) throw new Error("price-step must be positive");
  if (options.seed < 0 || options.seed > 4294967295)
    throw new Error("seed must be a uint32");
  options.sequential = ["--start", "--interval-minutes", "--interval-hours"].some(
    (flag) => argv.includes(flag),
  );
  if (options.sequential && argv.includes("--days"))
    throw new Error("--days cannot be combined with --start or interval options");
  if (options.sequential) {
    const intervalMs = options.intervalMinutes * 60000;
    if (!Number.isSafeInteger(intervalMs)) throw new Error("Interval is too large");
    if (options.start === null) {
      options.startMs = Date.now() - (options.count - 1) * intervalMs;
    } else {
      if (
        typeof options.start !== "string" ||
        !/^\d{4}-\d{2}-\d{2}T.*(?:Z|[+-]\d{2}:\d{2})$/.test(options.start)
      ) {
        throw new Error(
          "start must be ISO 8601 with a timezone, e.g. 2026-10-19T17:00:00Z",
        );
      }
      options.startMs = Date.parse(options.start);
    }
    if (
      !Number.isFinite(options.startMs) ||
      Math.abs(options.startMs) > 8640000000000000 ||
      options.startMs + (options.count - 1) * intervalMs > 8640000000000000
    ) {
      throw new Error("Crawl time is outside the supported date range");
    }
    options.intervalMs = intervalMs;
  }
  return options;
}

function randomGenerator(seed) {
  let state = seed >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let x = state;
    x = Math.imul(x ^ (x >>> 15), x | 1);
    x ^= x + Math.imul(x ^ (x >>> 7), x | 61);
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
  };
}

const int32 = (value) => ({ $numberInt: String(value) });
const bsonDate = (value) => ({ $date: value });

function makeRecord(crawledAt, price) {
  return {
    id: "tiki_270508460_34429",
    title:
      "Combo Bài Tập Chọn Lọc Toán 4 (Hai Buổi Trong Ngày) - Tập 1 + 2 (Dùng Chung Cho Các Bộ SGK Hiện Hành) (Bộ 2 Cuốn) _HA",
    link: "https://tiki.vn/combo-bai-tap-chon-loc-toan-4-hai-buoi-trong-ngay-tap-1-2-dung-chung-cho-cac-bo-sgk-hien-hanh-bo-2-cuon-_ha-p270508460.html?spid=270508461",
    source_id: "tiki.vn",
    created_date: bsonDate("2026-09-13T23:20:51.595Z"),
    shop_id: "tiki!34429",
    shop_name: "NewShop Official",
    shop_link: "https://tiki.vn/cua-hang/newshopvn",
    social_id: "270508460_34429",
    official: true,
    is_flash_sale: false,
    product_status: true,
    detail_crawled_date: bsonDate(crawledAt),
    latest_sell_price: int32(price),
    latest_sold: int32(1),
    latest_price: int32(price),
    price: int32(price),
  };
}

function randomCrawlTimes(options) {
  const dayMs = 86400000;
  const now = Date.now();
  const todayStart = Math.floor(now / dayMs) * dayMs;
  const windowSize = (options.days - 1) * dayMs + (now - todayStart) + 1;
  if (options.count > windowSize)
    throw new Error("Not enough unique milliseconds in the requested day range");

  const random = randomGenerator(options.seed ^ 0x9e3779b9);
  const dayChoices = [];
  if (options.days > 1 && options.count >= options.days + 1) {
    // Cover every day, and guarantee that at least one day has two records.
    for (let day = 0; day < options.days; day++) dayChoices.push(day);
    dayChoices.push(Math.floor(random() * options.days));
  } else if (options.days > 1 && options.count >= 3) {
    // With fewer records than days, still include two days and one same-day pair.
    dayChoices.push(0, 0, options.days - 1);
  } else if (options.days > 1 && options.count === 2) {
    dayChoices.push(0, options.days - 1);
  }
  while (dayChoices.length < options.count)
    dayChoices.push(Math.floor(random() * options.days));

  const used = new Set();
  const times = [];
  for (const day of dayChoices) {
    const start = todayStart - (options.days - 1 - day) * dayMs;
    const end = day === options.days - 1 ? now : start + dayMs - 1;
    let time;
    do {
      time = start + Math.floor(random() * (end - start + 1));
    } while (used.has(time));
    used.add(time);
    times.push(time);
  }
  return times.sort((a, b) => a - b);
}

function main() {
  const options = parseArgs(process.argv.slice(2));
  const slots =
    Math.floor((options.maxPrice - options.minPrice) / options.priceStep) + 1;
  const random = randomGenerator(options.seed);
  const crawlTimes = options.sequential
    ? Array.from(
        { length: options.count },
        (_, i) => options.startMs + i * options.intervalMs,
      )
    : randomCrawlTimes(options);
  const output = path.resolve(options.output);
  let previousPrice = null;
  let fd;
  try {
    fd = fs.openSync(output, "w");
    for (const crawlTime of crawlTimes) {
      let slot = Math.floor(random() * slots);
      let price = options.minPrice + slot * options.priceStep;
      if (slots > 1 && price === previousPrice) {
        slot = (slot + 1) % slots;
        price = options.minPrice + slot * options.priceStep;
      }
      fs.writeSync(
        fd,
        JSON.stringify(makeRecord(new Date(crawlTime).toISOString(), price)) + "\n",
      );
      previousPrice = price;
    }
  } finally {
    if (fd !== undefined) fs.closeSync(fd);
  }
  console.log(`Generated ${options.count} records: ${output}`);
}

try {
  main();
} catch (error) {
  console.error(`Error: ${error.message}`);
  process.exitCode = 1;
}
