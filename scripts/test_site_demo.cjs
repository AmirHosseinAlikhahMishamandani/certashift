"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const path = require("node:path");

test("scenario controls keep value, status and selection synchronized", () => {
  const buttons = ["safe", "faulty", "unknown"].map((key) => ({
    dataset: {case: key}, attrs: {}, listener: null,
    setAttribute(k, v) { this.attrs[k] = v; },
    addEventListener(event, listener) { assert.equal(event, "click"); this.listener = listener; }
  }));
  const elements = Object.fromEntries(["case-value", "case-status", "case-description"].map(id => [id, {textContent: "", className: ""}]));
  const document = {
    querySelectorAll(selector) { assert.equal(selector, "[data-case]"); return buttons; },
    getElementById(id) { return elements[id]; }
  };
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, "../website/assets/demo.js"), "utf8"), {document});
  const expected = [["¥8,000", "Unexpected fixture output"], ["Unresolved", "Review required"], ["¥9,000", "Expected fixture output"]];
  [1, 2, 0].forEach((index, i) => {
    buttons[index].listener();
    assert.equal(elements["case-value"].textContent, expected[i][0]);
    assert.equal(elements["case-status"].textContent, expected[i][1]);
    assert.ok(elements["case-description"].textContent.length > 20);
    assert.equal(buttons.filter(b => b.attrs["aria-pressed"] === "true").length, 1);
    assert.equal(buttons[index].attrs["aria-pressed"], "true");
  });
});
