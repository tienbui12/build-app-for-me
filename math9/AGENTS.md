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
