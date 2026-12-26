---
name: type-audit
description: This skill should be used when the user wants the typography of a live page, prototype or Figma frame checked, or asks why the text looks off. Measures sizes, line height, tracking, line length, contrast of scale, edges and micro-typography, then judges composition. Triggers include "audit the typography", "check my type", "why does the text look wrong", "проверь типографику", "аудит шрифтов", "почему текст выглядит плохо".
---

# Audit typography

Answer in the user's language. Report only what was measured or seen. Change nothing unless asked.

## 1. Context

Read the project's type rules if there are any. They outrank this skill; report where the page departs from its own rules first. Decide the page type: reading (case, article), interface, or expressive (promo, hero). The limits differ.

## 2. Measure

For a live page, run `${CLAUDE_PLUGIN_ROOT}/scripts/type-probe.js` in the page, at 1440 px and at 390 px, after scrolling to the end once so late content is present. Read the file and pass its contents to the browser's script tool, or use a headless browser. It only reads the page.

For Figma, read text styles and node properties and fill in the same fields. For a flat image, judge by eye and say that nothing was measured.

What the probe returns: families, weights, all sizes with character counts, `readingSizes`, `sizeContrast` (largest to most used), full style combinations, shared left edges, radii and strokes, loaded font files, and flags.

## 3. Judge the flags

A flag is a candidate, not a verdict. Look at each in a screenshot before reporting it.

| Flag | Meaning | Usually |
|---|---|---|
| T-SIZE-MIN | Below 12 px | Violation when it carries information |
| T-LEAD-TEXT | Paragraph line height under 1.4 | Risk |
| T-LEAD-HEAD | Heading line height too loose | Improvement |
| T-TRACK-HEAD | 64 px and up without negative tracking | Improvement; ignore for faces drawn tight |
| T-TRACK-CAPS | Small capitals without added tracking | Improvement |
| T-MEASURE-LONG, T-MEASURE-SHORT | Over 80 or under 32 characters a line | Risk; short is normal in cards |
| T-HANG | A short word left at a line end | Improvement; violation if the project forbids it |
| T-WIDOW | One short word on the last line | Improvement |
| T-QUOTES, T-APOS, T-DASH, T-TIMES, T-ELLIPSIS | Typewriter characters | Improvement; the first thing a designer's eye catches in a portfolio |
| T-NUM | Numbers in a table without tabular figures | Risk |

The probe cannot see: text inside images and video, canvas text, a font that loaded but lacks a glyph, and meaning. Quoted code and product names may keep straight characters.

## 4. Judge the composition

- Scale: is one element clearly dominant? On an expressive page a `sizeContrast` under 4:1 usually looks timid. On a reading page 2:1 to 3.5:1 is healthy.
- Sizes: many sizes within 2 px of each other are drift. Name which to merge.
- Edges: do elements share two to four lines, or does each have its own?
- Rhymes: how many different radii and strokes, and do they follow a rule?
- Grouping: is the space above a heading larger than the space below?
- Voice: does the typeface say what the brand says, or could the page belong to anyone?

## 5. Report

One line: page, type, widths measured. Then a table sorted by severity: level (Violation, Risk, Improvement), rule, where, now, fix with the exact value. At most ten rows; group repeats and give the count.

Then two or three things worth keeping, the single change with the largest effect, and what could not be checked.

For ready CSS see `${CLAUDE_PLUGIN_ROOT}/references/css-2026.md`.
