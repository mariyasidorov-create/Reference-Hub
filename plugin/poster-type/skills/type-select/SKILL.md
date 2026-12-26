---
name: type-select
description: This skill should be used when the user needs to choose a typeface or a font pair for a site, brand, deck or case, or asks why a pair does not work. Triggers include "pick a font", "font pairing", "which typeface", "does this pair work", "подбери шрифт", "шрифтовая пара", "какой шрифт взять", "почему шрифты не сочетаются".
---

# Choose and pair typefaces

Answer in the user's language. Judge letterforms, not reputation or era names.

## 1. Fix the job before looking at fonts

Settle these from the brief, the project's own docs, or one question:

- Three to five adjectives for the voice, and one the brand must not sound like.
- What the type has to do: long reading, interface, a few huge words, numbers, or motion.
- Languages. For Portuguese test `ã õ ç á ê`. For Russian test the real Cyrillic, not a fallback: `д л я ж ф щ й ё №`. A display face without Cyrillic is out if Russian ships.
- Budget and licence: who holds it, the agency or the client.

If the project already has a type system, start from it. Propose a change only when the current face fails a named job.

## 2. Ask whether a second typeface is needed

Default to one family. Get contrast from size, weight, width and colour first. Add a second face only when it does a job the first cannot: a voice at large size, numbers, or code. A third needs a reason written in one sentence.

## 3. Read the form

Classify each candidate by construction. This decides pairing better than "serif or sans".

| Form | How to see it | Sounds | Watch out |
|---|---|---|---|
| Dynamic | Open apertures, tilted stress, varied widths, two-storey a and g | Human, calm, readable | Can look bookish when huge |
| Transitional | Near-vertical stress, moderate contrast, more even widths | Editorial, neutral with character | Closed apertures hurt small sizes |
| Static | Vertical stress, closed apertures, even widths. Serifs here have extreme contrast | Strict, poster-like, luxurious in serif | Thin strokes vanish below about 24 px |
| Geometric | Near-circular o, often one-storey a, low contrast | Clean, friendly, constructed | Tiring in long text; a and o get confused |

## 4. Pair with one of four strategies

1. **Family.** Sans and serif, or text and display cuts, from one superfamily, designer or foundry. Safest.
2. **Proportion.** Different category, matching x-height, cap height and letter widths. Set both at the same size and draw the lines.
3. **Voice.** Both say the same thing in different accents. Two loud faces fight; one leads.
4. **Form.** Same row of the table above, different category, such as dynamic serif with dynamic sans.

Reject a pair that is almost the same: two sans faces of different construction look like a mistake. Two sans faces work only when the roles are plainly different, such as a condensed display with a neutral text face, or a mono for data.

## 5. Look for the 2026 cliché

Stop and justify the choice if it is one of these: an Inter-like grotesque with one italic serif word in the headline; a high-contrast serif headline on cream with a terracotta accent; a mono eyebrow above every section. They are now what generated pages look like. Keep one only if the brand gives a reason, and say the reason.

## 6. Test before recommending

- Set the real headline, a real paragraph and real numbers. Never placeholder text.
- Show two or three candidates side by side at 390 px and 1440 px, same content.
- Check: `I l 1`, `O 0`, `rn m`, the languages above, tabular figures if there are tables, quotes and dashes.
- Load the actual font file. If it cannot be loaded, say the preview uses a stand-in.
- Check the current licence on the foundry's page. One licence rarely covers web, app, video and client transfer. Self-host open fonts.

## Output

The recommendation first, then a short table: role, typeface, weights, why, licence, languages covered. One rejected option with the reason. What could not be tested.
