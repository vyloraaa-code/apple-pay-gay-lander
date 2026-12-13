# Production HQ dashboard
Artifact: https://claude.ai/artifact/6VaVvtaBk4oCoPV1XXxvPh (private; republished in place by the Dashboard session).

- `state.json`: worker session statuses and Higgsfield job result URLs, fetched by the Dashboard session via MCP (list_sessions, jobs_wait timeout 0) and saved here. `stage_overrides` lets the Showrunner pin a stage's status/start/end; `final_qc_passed_at` stops the build timer.
- `build.py`: reads BIBLE caps, LEDGER.md (+ git blame for row times), ASSETS.md, scripts/ep01.md, qc/ep01-*.md and git log, then renders `index.html` from `template.html` with all data embedded. Image thumbnails are cached in `thumbs/` and inlined, because artifact pages block remote images.
- Run: `python3 production/dashboard/build.py`
