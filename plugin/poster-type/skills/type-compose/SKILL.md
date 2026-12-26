---
name: type-compose
description: This skill should be used when the user wants a screen, hero, cover, slide or landing page with strong typographic composition, or says a layout looks flat, generic or templated. Triggers include "make it bolder", "like a poster", "typographic hero", "Obys style", "Swiss layout", "break the grid", "скомпонуй как плакат", "выразительная типографика", "слишком скучно", "нужна композиция".
---

# Compose a screen like a poster

Answer in the user's language. Order of work: content, idea, contrast, rhyme, grid, details. The grid comes after the idea and serves it.

## 1. Content first

Put all real text on the canvas: headline, list, navigation, dates, credits. Count it. Composition starts from the actual word lengths, so a headline that will be translated is tested in its longest language now.

## 2. One idea

Name in one sentence what someone will remember a day later, and why it belongs to this subject and no other. Take it from the subject's own world: an object, a number, a mark, a material. If the sentence would fit another client, look again.

Look at posters, books, signs and architecture for direction, not at other websites. Keep web references for behaviour only.

## 3. Contrast that is not shy

- One dominant element per screen. Everything else is clearly smaller.
- Neighbouring sizes differ by at least 1.5 times on expressive screens, 90 / 60 / 30 / 16 in spirit. Two sizes that nearly match read as an error.
- Two to four sizes on one screen. A whole product or a long case needs more: hold it to about seven roles.
- Colour: black, white and one accent is enough to start. Give the accent one job.

## 4. Rhymes

A rhyme is a shape, stroke, angle or spacing that comes back in another element. Choose one or two motifs from the dominant element and repeat them on purpose: the radius of the main shape in the buttons, the slash of a numeral in a divider, one stroke width everywhere. List them. Three strong rhymes beat ten weak ones, and a rhyme never replaces a clear control.

## 5. Power lines

Find the vertical and horizontal edges that several elements share. Aim for two to four main verticals. Move strays onto a line or take them clearly off it. Align big type optically: the stem of the letter sits on the line, not its box.

Then choose a grid that holds those lines. Related gaps use one value, group gaps a visibly larger one.

## 6. Set the type

| Text | Size | Line height | Tracking |
|---|---|---|---|
| Display, 64 px and up | fluid with `clamp()` | 0.9 to 1.05, check accents and й ё ç | −0.02 to −0.05em |
| Heading, 28 to 64 px | | 1.05 to 1.25 | −0.01 to −0.02em |
| Reading text | 16 to 20 px | 1.45 to 1.65 | 0 |
| Small label in capitals | 12 px and up | 1.2 to 1.4 | +0.04 to +0.1em |

These are starting points; the typeface decides. Reading lines hold 45 to 75 characters on desktop, 32 to 45 on a phone. Text is left-aligned by default. Centre only a few short lines; use right or mixed alignment as a deliberate counterweight.

## 7. Break one rule

Break one rule at most, name it, and keep the task untouched: the title may be cropped or overlap, the price, date and button may not. Read `${CLAUDE_PLUGIN_ROOT}/references/validity-2026.md` before using a device such as a custom cursor, horizontal scroll or hidden menu.

## 8. Check

- Shrink the screen to a thumbnail: is the idea still there?
- View it in greyscale: does the hierarchy hold?
- Rebuild the composition for 390 px instead of scaling it. The idea stays, the arrangement changes.
- Zoom to 200%, and switch to the longest language.
- Remove one element. If nothing is lost, leave it out.

## Output

The screen or a precise spec, then five short lines: idea, dominant, rhymes, power lines, broken rule. Offer two directions that differ in idea, not in colour.
