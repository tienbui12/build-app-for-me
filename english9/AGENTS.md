# Project Instructions

These instructions apply to all work in this directory and its descendants.
Execute all tasks sequentially in the main thread. Do not use concurrent
subagents, `dispatching-parallel-agents`, or `subagent-driven-development`.

## 1. Motion, SVG, Fonts, and Segments

- Create smooth, professional animation with intentional easing, consistent
  timing, and coherent transitions. Review motion in playback, not only stills.
- Keep SVG graphics crisp at the final output resolution. Use appropriate
  `viewBox` values and scalable paths; avoid pixelation, clipping, and distorted
  strokes.
- Choose fonts that fully support Vietnamese and every other language used in
  the video. Verify diacritics, combining marks, punctuation, and font weights;
  prevent missing glyphs, broken accents, unexpected fallback, and text overflow.
- Wait for fonts and other assets to finish loading before capturing frames or
  rendering. Bundle the selected font files with the project or fetch them in
  CI so rendering does not depend on live font requests.
- Organize each video into clearly defined segments with a readable visual
  hierarchy, deliberate pacing, and clear transitions between sections.

## 2. Screenshot Review Before Rendering

- Before every full video render, automatically capture and inspect several
  representative preview screenshots. Include the opening, a middle section,
  the ending, and frames around important transitions or complex layouts.
- Include frames with Vietnamese or other multilingual text, detailed SVGs,
  captions, and any area changed since the previous review. Check readability,
  alignment, safe margins, cropping, overlap, glyphs, and visual consistency.
- Generate preview frames in GitHub Actions using a separate preview job or
  workflow. Download and inspect them before triggering the full render; do not
  proceed automatically just because preview generation succeeded. Fix issues
  and repeat the preview review until the frames are acceptable.

## 3. Render Only Through GitHub Actions

- Run all video rendering and preview-frame generation through GitHub Actions
  in the repository `tienbui12/build-app-for-me`.
- Configure the workflow under `.github/workflows/*.yml` with
  `runs-on: ubuntu-latest`, using a standard GitHub-hosted runner.
- Use the Browser plugin for workflow setup and to consult official
  installation documentation. Use the Browser plugin to find fonts on Google
  Fonts, confirm Vietnamese support, and check support for any additional
  languages used. Validate actual rendered text, including stacked Vietnamese
  diacritics, instead of relying only on a font's language listing.
- Define all installation and setup steps in the workflow YAML. Install the
  compatible Node.js version, locked project dependencies, rendering browser,
  required Linux libraries, media utilities, and selected font files on the
  runner. Include all font weights and styles used by the composition.
- **Never install rendering software or dependencies on this computer.** This
  includes Remotion packages, Chromium or other rendering browsers, FFmpeg,
  system rendering libraries, and fonts needed for rendering. Do not run local
  package installation, browser downloads, video renders, or still renders,
  including commands that implicitly download tools through `npx`.
- Local work may include source/YAML editing, downloads of generated outputs,
  and playback or screenshot inspection using tools already available. If a
  review requires additional software, perform that step in GitHub Actions.

## 4. Inspect, Fix, and Re-render

- After a GitHub render succeeds, download the resulting video and capture
  screenshots from the actual rendered video for review. Inspect representative
  frames, segment boundaries, and previously problematic sections; also watch
  playback to assess animation, pacing, and transitions.
- If defects appear, identify and describe them, fix their causes in the source
  or workflow, repeat the preview screenshot review, and re-render through
  GitHub Actions. Download and inspect the corrected video again.
- Repeat until the corrected output passes review. Only then delete the
  defective local videos, their obsolete screenshots, and their corresponding
  GitHub artifacts, keeping the verified final video locally. Do not present a
  defective or unreviewed render as the final deliverable.

## 5. Artifact Cleanup Within Seven Days

- **Delete unnecessary GitHub Actions artifacts no later than seven days after
  creation.** Set `retention-days: 7` or less on every artifact upload, including
  videos, previews, screenshots, diagnostic files, and failed-render outputs.
- Delete superseded, duplicate, and defective artifacts as soon as their
  replacement has been downloaded and verified; seven days is the maximum
  retention period.
- Configure and verify retention in the workflow YAML. For existing artifacts
  with longer retention, explicitly remove them within the seven-day limit;
  changing upload settings does not clean up earlier uploads.
- Download and verify the final video before its artifact expires. Keep any
  required durable copy outside temporary GitHub Actions artifact storage.
- Artifact retention and cleanup must be handled through GitHub settings,
  workflows, or GitHub's artifact controls, without installing local rendering
  tools or deleting source files.

## 6. Mandatory Double-check Before Full Rendering

- After all Remotion segments are complete and assembled, perform a separate
  double-check before every full render. Review content, calculations, spelling,
  fonts, layout, animations, transitions, timing, total duration, and audio
  settings against the user's latest instructions.
- Whenever a segment, formula, implementation detail, or visual result is
  uncertain, revisit it immediately. Recalculate, inspect the source, consult
  authoritative documentation when needed, and generate targeted CI previews
  until the uncertainty is resolved. Do not carry an unresolved guess into the
  final render.
- Review the actual preview images after generation. Passing typechecks or a
  successful workflow alone does not establish visual or mathematical quality.
- Render only the exact source revision, dependency lock, fonts, and assets
  whose previews were reviewed. Changes that affect the output require fresh
  previews and another review.

## 7. No TTS or Audio by Default

- Do not generate, install, or enable TTS unless the user explicitly requests
  narration. Do not add an automatic TTS fallback.
- Deliver completely silent videos by default. Keep audio components disabled
  and set the renderer to mute explicitly; do not rely on a player mute button.
- Verify that the default exported MP4 contains no audio stream. Add narration,
  music, or sound effects only when explicitly requested, then verify the
  requested audio behavior separately.

## 8. Careful Layout and Readability

- Plan safe margins, alignment, spacing, hierarchy, and room for the longest
  text or formula before animating. Check the composition at its final aspect
  ratio and resolution, including both the initial and fully revealed states.
- Keep every formula, accent, label, fraction numerator and denominator, root,
  exponent, border, and highlight inside its intended container. Allow extra
  room for glyph extents and movement during entrances and transitions.
- For complex fractions or tall expressions, place the highlight around an
  appropriately padded outer container. Do not assume an inline LaTeX highlight
  box encloses the full rendered height; inspect the actual result.
- Resolve crowding by adjusting containers, spacing, or splitting a calculation
  into readable steps before shrinking text. Preserve comfortable reading time.
- Maintain contrast over moving backgrounds. Add a quiet backing behind text
  when grid lines or other graphics interfere with headings or explanations.

## 9. Mathematics: LaTeX and TikZ

- Render mathematical notation from valid LaTeX using a proper renderer such as
  KaTeX or MathJax. Preserve mathematical typesetting during formula animations;
  do not approximate fractions, radicals, or structured expressions with plain
  text characters and manual spacing.
- Double-check each worked example and intermediate step, including domains,
  absolute values, inequality directions, discriminant conventions, and final
  answers. Keep deliberately incorrect examples visibly marked as incorrect.
- Use TikZ for geometric constructions and geometry animations. Define the
  geometry in TikZ, generate the required states or frames in GitHub Actions,
  and sequence or animate those assets in Remotion. Verify coordinates, labels,
  angle marks, proportions, and continuity between states.
- Install TeX/TikZ and any conversion utilities only in the workflow YAML on
  `ubuntu-latest`. Keep the TikZ source in the project, prefer crisp SVG assets
  where practical, and review generated geometry previews before full rendering.

## 10. Lessons to Preserve in Future Revisions

- When changing duration, update composition frame counts, segment boundaries,
  progress indicators, visible time labels, preview timestamps, output filenames,
  and metadata assertions together. Give added time to useful reading or motion.
- Drive animation deterministically from Remotion frames. Background motion
  should remain continuous across segment boundaries without jumps or seams.
- For SVG patterns, keep full stroke widths inside the pattern tile so clipping
  does not halve the requested thickness. Check the actual exported appearance.
- Recheck the exact timestamps the user identified, plus nearby animation
  states, in both pre-render previews and screenshots from the final MP4.
- Confirm the downloaded video's duration, resolution, frame rate, audio
  streams, decoding, and playback before delivery. Keep concise verification
  notes with the source revision and workflow run IDs for reproducibility.
- Treat a protected-branch rejection as a routing issue: use the authorized
  branch (currently `ags-builds`) and preserve unrelated repository content.
  Do not weaken branch protections to publish a render change.
