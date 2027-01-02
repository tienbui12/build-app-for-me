# Three common Grade 9 math mistakes

Version 2: 80 seconds, Vietnamese, 1920 x 1080, 30 fps, H.264, completely silent, TTS disabled, no audio stream.

- 00:00-00:06: opening.
- 00:06-00:25: absolute values in square roots of squared expressions.
- 00:25-00:47: preserving and reversing inequality signs.
- 00:47-01:14: discriminant versus reduced discriminant.
- 01:14-01:20: three takeaways.

White at 90% opacity over terracotta, with a terracotta 120px square grid and 5px strokes moving continuously 6px/s diagonally up-left. Dark text maintains contrast. The Delta-prime worked example has five extra seconds and an external highlight box around its simplified fraction. Alfa Slab One for display numerals, Momo Trust Display for headings, Prompt for Vietnamese explanations. Full fonts come from Google Fonts with cmap verification on the runner. Math uses KaTeX and frame-driven per-term animation with red and yellow highlight boxes.

Install and render only in tienbui12/build-app-for-me via .github/workflows/math9-video.yml on ubuntu-latest. The renderer rejects execution outside GitHub Actions.

1. Push changes to ags-builds to run preview; download and inspect the screenshots.
2. Fix defects and repeat preview.
3. Push a tag named math9-render-PREVIEW_RUN_ID pointing at the exact reviewed commit (or dispatch render with that run ID when available). The workflow enforces the same source SHA and reuses the exact font files and package lock.
4. Download and inspect actual video frames and playback.
5. Keep the verified final MP4 locally. All artifacts expire within seven days. Delete superseded artifacts once the replacement passes review.

Font sources: Google Fonts / SIL Open Font License. TTS generation and all audio components are removed. The renderer sets muted: true and CI verification requires no audio stream.
