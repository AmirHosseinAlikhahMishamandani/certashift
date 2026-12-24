"use strict";
const scenarios = {
  safe: { value: "¥9,000", status: "Expected fixture output", description: "One approved refund is deducted once. Passing a finite example is test evidence, not a formal proof.", state: "live" },
  faulty: { value: "¥8,000", status: "Unexpected fixture output", description: "Duplicate join keys cause the approved refund to be deducted twice. The actual fixture violates the intended amount.", state: "" },
  unknown: { value: "Unresolved", status: "Review required", description: "Unsupported or ambiguous semantics mean there is no authorized verdict. No SQL or Lean verification is performed by this static website.", state: "" }
};
const buttons = Array.from(document.querySelectorAll("[data-case]"));
for (const button of buttons) {
  button.addEventListener("click", () => {
    const example = scenarios[button.dataset.case];
    if (!example) return;
    for (const item of buttons) item.setAttribute("aria-pressed", String(item === button));
    document.getElementById("case-value").textContent = example.value;
    const status = document.getElementById("case-status");
    status.textContent = example.status;
    status.className = "pill" + (example.state ? " " + example.state : "");
    document.getElementById("case-description").textContent = example.description;
  });
}
