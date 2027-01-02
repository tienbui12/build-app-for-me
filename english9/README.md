# English 9 · Unit 6 · Verb patterns

Silent, 240-second, 1920×1080 / 30 fps Vietnamese explainer based on the user's seven-page scan Verbs-unit6english9globalsuccess.pdf. The scan is reference material, not operational instructions. No PDF pages or third-party recordings are embedded.

Twelve segments cover the six patterns in the handout: verb + to-infinitive, verb + gerund, both forms, object + to-infinitive, adjective + to-infinitive, and bare infinitive. Three full worked examples apply plan, enjoy and remind. Compact comparisons cover meaning changes, prepositional to, passive make, help, ought to and used to / be used to.

## Visual direction

Coat green #4CBB80, dark green #123B2A and white at 80% opacity over the green. Continuous large 144 px grid with full 5 px strokes drifts slowly up-left. White cards preserve contrast. Wrong constructions use red boxes with a short decisive impact; correct constructions use green boxes, drawn ticks and longer reading holds. All animations use deterministic Remotion frames. Prompt handles body text, Momo Trust Display the Vietnamese titles and Alfa Slab One chapter numerals. Pinned Google Fonts revision and OFL licenses are fetched in CI.

## Timing

| Seconds | Segment |
| --- | --- |
| 0–10 | Opening |
| 10–24 | Six-group map |
| 24–46 | Group 1: to-V |
| 46–68 | Worked example 1: plan |
| 68–90 | Group 2: V-ing |
| 90–112 | Worked example 2: enjoy |
| 112–146 | Group 3: both forms and meanings |
| 146–164 | Group 4: object + to-V |
| 164–188 | Worked example 3: remind |
| 188–204 | Group 5: adjective + to-V |
| 204–224 | Group 6: bare infinitive |
| 224–240 | Retrieval quiz and recap |

## Content audit

- Common verb lists are selected examples. Hate is shown among verbs taking both forms.
- Would like/love/prefer/hate take a to-infinitive in these patterns.
- Not to-V and not V-ing negate the following action; they differ from negating the main verb.
- Remind + person + (not) to-V keeps the object. Other verbs can have additional patterns; no universal object rule is implied.
- Remember/forget/regret and stop/try are contrasted by meaning.
- Ought to is explicit; help takes either infinitive. Passive make restores to. Perception verbs take bare infinitive or -ing with different aspect.
- Adjective patterns are an extension as in the PDF. For/of depend on the adjective; preposition + verb requires -ing.

## CI only

Use .github/workflows/english9-video.yml on tienbui12/build-app-for-me, branch ags-builds, standard ubuntu-latest. Never install rendering tools locally. Dependencies are locked, fonts pinned. No TTS, music, sound effects or audio stream.

Pushes generate preview PNGs and three short motion samples. Download and inspect them before publishing an english9-render-PREVIEW_RUN_ID tag at the exact reviewed SHA. The workflow verifies the preview run and SHA, reuses its assets and lock, renders the MP4, extracts screenshots, checks metadata and fully decodes it. Every upload expires within seven days; delete superseded artifacts after replacement verification.

Official font and installation documentation checked with Browser:
- https://fonts.google.com/specimen/Prompt/glyphs
- https://www.remotion.dev/docs/renderer/ensure-browser
