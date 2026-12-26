---
name: type-motion
description: This skill should be used when text, a wordmark or a hero has to move, or when a project needs one set of motion values. Covers kinetic type, headline reveals, wordmark loaders, easing and stagger tokens. Triggers include "animate the headline", "kinetic typography", "text reveal", "motion tokens", "animation system", "анимируй заголовок", "кинетическая типографика", "система анимации", "анимация логотипа".
---

# Set type in motion

Answer in the user's language. For a general audit of interface animation, use the project's own motion rules or audit skill if one exists; this skill makes type move and fixes the values.

## 1. Decide if it should move

State the job: order of reading, link between two states, feedback, or brand voice. No job, no motion. Check the project's rules first; some ban reveals on scroll, and then the answer is a static headline.

Two modes, chosen per screen:

- **Product.** The user came for a task. Motion appears where they act. Key content is visible at once.
- **Experience.** The user came to be told something. A long opening is allowed once, can be skipped, and never holds back the price, date or button.

## 2. Choose the face and the motion together

A blocky, low-contrast, wide or variable face survives stretching, cropping and speed. A thin high-contrast face does not: move it as a whole, slowly, or fade it. If the motion idea needs a different face, say so before animating.

## 3. Pick one device

| Device | What happens | Fits |
|---|---|---|
| Mask rise | Lines come up from behind their baseline | Calm editorial headline |
| Stagger | One motion repeated with a small delay per line or word | Lists, names, dates |
| Smear | A dot or letter stretches along its path, then settles | Short wordmarks |
| Swap at speed | The shape changes in one frame at peak velocity | Numerals, icons, loaders |
| Anticipation | A small opposite move before the main one | One rare, important action |
| Aftermath | The motion ends, details keep settling | Loaders and endings |
| Link | A second element follows the first with a slight lag | Title with its image |
| Axis | Weight or width changes in a variable font | Hover and scroll on large type |

Use one device per screen and vary it by content, not by decoration.

## 4. One system of values

Treat motion like type: few values, named, reused. Every value in code comes from this list or from the project's tokens.

| Token | Value | Use |
|---|---|---|
| `duration-fast` | 120 ms | Hover, press |
| `duration-base` | 200 ms | Menus, tooltips, small state changes |
| `duration-slow` | 400 ms | Panels, cards |
| `duration-stage` | 700 ms | Headline or full-screen, experience mode |
| `ease-enter` | `cubic-bezier(0.16, 1, 0.3, 1)` | Arriving |
| `ease-exit` | `cubic-bezier(0.7, 0, 0.84, 0)` | Leaving, at about 70% of the enter time |
| `ease-move` | `cubic-bezier(0.65, 0, 0.35, 1)` | Moving while staying on screen |
| `shift-text` | 0.5em, at most 24 px | Paragraphs and labels |
| `shift-title` | 100% of the line, inside a mask | Headlines |
| `stagger` | 40 to 80 ms, whole group within 400 ms | Lines and items |

Linear is for endless rotation and for progress tied to scroll. Larger areas take longer; test the chosen duration 15% faster and slower and keep the best.

## 5. Text stays text

- Keep the sentence whole for screen readers when splitting it: the parent carries the text, the pieces are hidden from assistive technology.
- Split by line or word. Split by letter only for a few words, never for joined scripts, and keep kerning and й ё ç intact.
- Animate `transform`, `opacity` and `clip-path`. Do not animate font size.
- The text is present and readable without the script. Never make the largest text wait for an animation to appear.
- With `prefers-reduced-motion: reduce`, show the final state or a short fade. Anything that loops for more than 5 seconds can be paused.
- No flashing over three times a second.

## 6. Hand over

Deliver working code or a frame-accurate spec: trigger, order, token names, reduced-motion state, phone state. For Figma, use its own motion timeline. Check it in a recording at normal speed, then frame by frame at the start, the peak and the end.
