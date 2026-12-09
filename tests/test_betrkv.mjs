import test from "node:test";
import assert from "node:assert/strict";
import { ALLOCABLE_CATEGORIES, classifyCostItem, nonAllocableSum } from "../betrkv.mjs";

test("catalog contains all 17 § 2 BetrKV categories", () => {
  assert.equal(ALLOCABLE_CATEGORIES.length, 17);
});

test("detects non-allocable and review items", () => {
  assert.equal(classifyCostItem("Instandhaltungsrücklage").status, "non_allocable");
  assert.equal(classifyCostItem("Malerarbeiten Flur").status, "review");
  assert.equal(classifyCostItem("Gartenpflege").status, "allocable_candidate");
});

test("calculates non-allocable sum", () => {
  const total = nonAllocableSum([
    { name: "Wasserversorgung", amount: 900 },
    { name: "Reparatur Dach", amount: 1250.25 },
    { name: "Kontoführungsgebühren", amount: 84.0 },
  ]);
  assert.equal(total, 1334.25);
});
