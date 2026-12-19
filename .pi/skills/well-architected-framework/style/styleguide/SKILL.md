---
name: styleguide
description: Validate documentation against the HashiCorp style guide (all 18 sections, 200+ rules) from templates/styleguide.md. Checks active voice, word choice, tense, punctuation, and formatting compliance. Use --quick for daily Top-12 checks. Use for any WAF, Terraform, or HashiCorp documentation review.
argument-hint: <file-paths> [--fix] [--quick]
---

# HashiCorp Style Guide Check

Validates `.md`/`.mdx` documents against the full HashiCorp style guide.

> **Repo paths:** Resolve repo-relative paths (e.g. `templates/styleguide.md`) against the
> WAF docs repo root `~/Git/meta-project/notes/well-architected-framework/content/well-architected-framework/docs`
> when not working inside the repo.

## Arguments

- **file-paths**: One or more `.md` or `.mdx` files (required)
- **--quick** / **-q**: Top-12 guidelines only (fast daily check)
- **--fix** / **-f**: Apply auto-fixable corrections
- **--report-only** / **-r**: Report without changes

## Step 1: Load the Rules

Read `templates/styleguide.md` (18 sections, 200+ rules) from the docs repo root.
For `--quick`, only the Top 12 guidelines below are needed.

## Top 12 Guidelines (--quick mode)

1. Active voice — subject performs action
2. Present tense — avoid "will" for immediate actions
3. No future promises — avoid "new"/"old"/"now"/"currently"
4. No abbreviations — TF, TFE, TFC, TFC4B, TFCB, HCP TF, VSO, COM
5. "We" for HashiCorp only, "you" for reader actions
6. Linear flow — no "above"/"below", use "following"
7. No unnecessary words — "in order to" → "to", "simply" → remove
8. Simplest words — "lets" not "enables/allows", "use" not "utilize"
9. No foreign/jargon — avoid "via", "etc.", "e.g.", "i.e."
10. No adjacent elements without prose separation
11. Serial (Oxford) commas in 3+ item lists
12. Inclusive language — allowlist/denylist, primary/secondary

## Full Checklist (18 sections)

**Writing style:** active voice; present tense; no future promises; no abbreviations;
"we" HashiCorp-only / "you" reader; linear flow; no unnecessary words; simplest words;
no foreign/jargon; no adjacent elements; mix prose and lists.

**Punctuation:** serial commas; em dashes → commas/periods; quotation marks → bold for
UI elements, remove from product names.

**Formatting:** headings sentence case, hash-style, no trailing punctuation; `**bold**`
not `__bold__`; hyphens for unordered lists; port numbers/IPs in inline code; UI elements
bold with correct verbs (click/press/select).

**Content structure:** links descriptive with action verbs outside brackets; code blocks
with language identifier + 1-2 sentence summary after; alerts correct type (Note/Warning/Tip)
placed after context; tables with header rows, sentence case; spell out one through nine in
prose; numbers/units formatted per rules.

## Step 2: Check the Document

Read target file(s) in full. Validate against every applicable rule from Step 1.

## Step 3: Report

For each issue: line number, rule violated, current text (quoted), suggested fix,
tagged `[AUTO-FIX]` or `[MANUAL]`. End with a summary table per section (PASS/FAIL + counts).

## Step 4: Apply Fixes (if --fix)

**Auto-fixable:**
- "will show" → "shows"; "enables/allows" → "lets"; "via" → "using/through"
- "in order to" → "to"; "etc." → remove
- "TF" → "Terraform"; "TFC" → "HCP Terraform"
- "port 3000" → "port \`3000\`"; "127.0.0.1" → "\`127.0.0.1\`"
- Remove quotes from UI/product names; clear-case em dashes → commas
- "below" → "following"; `__text__` → `**text**`; `*` list markers → `-`

**Manual:** active-voice rewrites, "we"/"you" corrections, content restructuring,
inclusive-language replacements (context-dependent), code block summaries, alert type changes.
