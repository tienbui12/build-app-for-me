# Three common Grade 9 math mistakes

75 seconds, Vietnamese, 1920 x 1080, 30 fps, H.264, spoken narration, no music.

- 00:00-00:06: opening.
- 00:06-00:25: absolute values in square roots of squared expressions.
- 00:25-00:47: preserving and reversing inequality signs.
- 00:47-01:09: discriminant versus reduced discriminant.
- 01:09-01:15: three takeaways.

Consistent terracotta background, 120px square grid, 5px strokes. Alfa Slab One for display numerals, Momo Trust Display for headings, Prompt for Vietnamese explanations. Full fonts come from Google Fonts with cmap verification on the runner. Math uses KaTeX and frame-driven per-term animation with red and yellow highlight boxes.

Install and render only in tienbui12/build-app-for-me via .github/workflows/math9-video.yml on ubuntu-latest. The renderer rejects execution outside GitHub Actions.

1. Push changes to ags-builds to run preview; download and inspect the screenshots.
2. Fix defects and repeat preview.
3. Push a tag named math9-render-PREVIEW_RUN_ID pointing at the exact reviewed commit (or dispatch render with that run ID when available). The workflow enforces the same source SHA and reuses the exact font files, speech assets and package lock.
4. Download and inspect actual video frames and playback.
5. Keep the verified final MP4 locally. All artifacts expire within seven days. Delete superseded artifacts once the replacement passes review.

Font sources: Google Fonts / SIL Open Font License. Narration: vi-VN-HoaiMyNeural with Vietnamese gTTS fallback recorded in public/audio/narration.json.
