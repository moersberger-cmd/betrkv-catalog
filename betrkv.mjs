/**
 * Zero-dependency § 2 BetrKV catalog & non-allocable cost checker (ESM).
 * Web apps: https://vermieterheld.moersbergerit.de/ & https://verwalterheld.moersbergerit.de/
 */
import { readFileSync } from "node:fs";

const DATA = JSON.parse(readFileSync(new URL("./betrkv.json", import.meta.url), "utf8"));

export const ALLOCABLE_CATEGORIES = DATA.allocable_categories;
export const NON_ALLOCABLE_KEYWORDS = DATA.non_allocable_keywords;
export const REVIEW_KEYWORDS = DATA.review_keywords;

export function classifyCostItem(name) {
  const low = String(name || "").toLowerCase();
  for (const entry of NON_ALLOCABLE_KEYWORDS) {
    if (low.includes(entry.keyword)) {
      return { status: "non_allocable", reason: entry.reason };
    }
  }
  for (const entry of REVIEW_KEYWORDS) {
    if (low.includes(entry.keyword)) {
      return { status: "review", reason: entry.reason };
    }
  }
  return { status: "allocable_candidate", reason: null };
}

export function nonAllocableSum(items, { includeReview = true } = {}) {
  let sum = 0;
  for (const item of items || []) {
    const { status } = classifyCostItem(item?.name);
    if (status === "non_allocable" || (includeReview && status === "review")) {
      sum += Number(item?.amount || 0);
    }
  }
  return Math.round(sum * 100) / 100;
}
