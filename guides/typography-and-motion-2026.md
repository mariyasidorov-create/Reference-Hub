# Typography and motion: what still holds in 2026

Five courses from Awwwards Academy and one free essay by Obys, watched again in December 2026 and judged for today. Most were recorded around 2021. Everything here is in my own words; watch the originals for the examples.

Compiled by [Masha Sidorova](https://qua-design.com), December 2026. Part of the [Reference Hub](../README.md).

Coverage: the two typography courses in full. The motion courses: all the theory, and only part of the After Effects and Principle practice.

## 1. The courses

### [Flawless Typography](https://www.awwwards.com/academy/course/flawless-typography-understanding-and-breaking-the-rules)
Mario Šestak, Bornfight. The one that has aged best.
1. Classify a typeface by its form (dynamic, transitional, static, geometric), not by century. Form predicts which faces will work together.
2. Four ways to pair: same family or designer, same proportions, same voice, same construction in a different category.
3. Start with one family and add a second only when the project needs it.
4. Details decide: real dashes, hanging quotes, the right figures, a multiplication sign instead of the letter x.

Changed since: his caution about pairing two sans faces is too strict when their roles are clearly different.

### [Creative Practices: From Idea to Final Layout](https://www.awwwards.com/academy/course/creative-practices-from-idea-to-final-layout-using-figma)
Viacheslav Olianishyn, Obys. The best method of the five.
1. Real content first, then one idea, then the grid.
2. No websites in the mood board. Posters, books, photography and architecture instead.
3. Few sizes with big steps between them.
4. Rhymes: a shape or a line that returns in the buttons, arrows and small labels.
5. Power lines: edges that several elements share.

Changed since: 14 px text with tight lines, a fixed 1920 px frame, a hidden menu on desktop and a custom cursor presented as easier to use.

### [Design Meaningful Experiences Through an Animation System](https://www.awwwards.com/academy/course/design-meaningful-experiences-through-an-animation-system)
Louis Ansa. The idea was ahead of its time.
1. Motion deserves the same system as type and spacing: a few easings, distances and durations, reused.
2. Two modes. In a product, key content is there at once and motion answers the person. In a story, motion may take its time.
3. Design and motion shape each other. A blocky typeface survives stretching, a delicate one does not.
4. Devices borrowed from animation: anticipation, smear, aftermath, a shape swapped at top speed.

Changed since: one or two seconds for text now feels slow, and moving layers into After Effects is no longer the main route.

### [Using Motion Design to Animate with Purpose](https://www.awwwards.com/academy/course/using-motion-design-to-animate-with-purpose-and-create-delightful-experiences-online-course)
Louis Paquet. Sound basics.
1. An element present on two screens travels between them instead of vanishing.
2. Larger areas need more time.
3. A 15% change in speed is visible, so try faster and slower before settling.

### [UI Design: Animated Is Better](https://www.awwwards.com/academy/course/ui-design-animated-is-better)
Daniele Buffa. For beginners. Timing, easing and offset only work together.

### [Typography Principles](https://typographyprinciples.obys.agency/)
Obys, free. Font pairs, alignment and contrast in one scroll. Obys has since made longer paid seasons, [DES](https://des.obys.agency/), including one on motion from 2026.

## 2. Keep, adapt, drop

| Advice then | Verdict | Now |
|---|---|---|
| Classify type by form, not by century | Keep | Still the fastest way to predict a pair |
| One family is enough for most projects | Keep | Variable fonts make it easier: one file, many widths and weights |
| Work with real content, never placeholder text | Keep | Also applies to invented generated copy |
| Mood board without other websites | Keep | More valuable now that generated pages resemble each other |
| Idea first, grid second | Keep for expressive screens | Products and design systems start from the grid |
| Strong size contrast, few sizes | Adapt | Count per screen. Use fluid sizes, not fixed ones from a 1920 px frame |
| Rhymes and power lines | Keep | Check that they survive at 390 px |
| Text at 14 px with 120 to 130% line height | Drop for reading | 16 px and up, 1.45 to 1.65 |
| Navigation and main text from 14 to 18 px | Adapt | 14 px for navigation, 16 px and up for text |
| Large headings near 100% line height, tracking to −6% | Adapt | Fine, but capitals with accents and й ё collide below 1.0; past −5% letters merge |
| Never pair two sans faces | Adapt | Works when roles differ plainly; fails when they nearly match |
| Serif headline with sans text | Adapt | Sound craft, but now a default look. Needs a brand reason |
| Serif or sans makes no difference to reading speed | Adapt | True on average; size, spacing and the reader matter more |
| One font licence for all clients | Drop | Terms differ by foundry. Check who holds it, and for which media |
| Avoid free fonts, some are poor | Adapt | Several open families are excellent. Test glyphs, kerning, languages |
| Custom cursor as a usability gain | Drop | Useless on touch, slows pointing. Keep the system cursor for links and fields |
| Horizontal scroll for stories | Adapt | Needs visible controls, keyboard access and a vertical version on phones |
| Hide secondary pages in a menu icon on desktop | Drop | Show the main links; people miss hidden ones |
| Loader to make waiting pleasant | Adapt | First remove the wait. Skeletons for data, a brand opening once |
| Half a second for a button, a second or two for text | Drop | 120 to 200 ms for controls, under 700 ms for a headline |
| Distances of 100 px for titles, 50 px for text | Adapt | Keep the idea of fixed values, make them relative and smaller |
| Motion system beside the design system | Keep | Now natural: tokens in the design file and in code |
| Prototype in Principle, hand over by video | Drop | Prototype in the design tool or directly in code |
| Move layers from Figma to After Effects | Adapt | Only for film-like pieces. Interface motion is made in Figma or code |
| 3D is becoming necessary for designers | Adapt | Useful for a few projects; weight and battery decide |

## 3. Starting values for motion

These numbers are mine, not from the courses. Test them on your own screens.

| Use | Duration | Easing |
|---|---|---|
| Hover, press | 120 ms | `cubic-bezier(0.16, 1, 0.3, 1)` |
| Menu, tooltip | 200 ms | same |
| Panel, card | 400 ms | same; `cubic-bezier(0.65, 0, 0.35, 1)` when it stays on screen |
| Headline or full screen, in a story | 700 ms | same |
| Leaving | about 70% of the entrance | `cubic-bezier(0.7, 0, 0.84, 0)` |

The parts I watched do not cover reduced motion or a pause for looping animation. Add both.

## 4. Use it with Claude

The [poster-type](../plugin/poster-type) plugin turns this guide into four skills: choose and pair typefaces, compose a screen like a poster, measure the type on a live page, and set type in motion.

## 5. Read next

- [Practical Typography](https://practicaltypography.com/), Matthew Butterick
- [Better Web Type](https://betterwebtype.com/), Matej Latin
- [Grid Systems in Graphic Design](https://openlibrary.org/works/OL3106695W), Josef Müller-Brockmann
- [The Geometry of Type](https://openlibrary.org/works/OL27794884W), Stephen Coles

More in [Typography](../topics/typography.md), [Motion](../topics/motion.md) and [Online Learning](../topics/online-learning.md).
