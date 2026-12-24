# Ayman Render

Public render lane for the আয়মান ডকুমেন্টারি Bangla documentary project.
Code-rendered vertical videos (1080×1920@30) are built here in parallel
chunks with GitHub Actions: video-only chunk renders, concat-copy assembly,
single master-audio mux, frame-index verification.

Only render code and licence-safe assets live in this repository.
No credentials, no premium fonts, no unpublished narration.

## Cleanup policy
Each video project lives on its own short-lived branch. After the final
master is downloaded and verified, the project branch and its artifacts
are deleted. Only the render engine (workflow + generic comp code) stays.
