# READY_FOR_QA — portrait canvas clipping fix

- Request qs-team-padding-overflow-fix-local-20261130-v1; handoff evt-owner-f2ec8d1850e06e994adfe19f; parent evt-owner-6146fa1c46a5e106163b18c7; executor qs-web-developer.
- Fix independently confirmed P2 QS-QA-20261130-TEAM-MATTE-OVERFLOW from canonical QA evt-owner-508960f29191513d1339e88b. Original exact d3a67e4 combined QA is HOLD and remains unchanged; author checks do not relabel it.
- Finding / prior independent evidence: /Users/a1/Desktop/JobBrain/QS Project/QS/operations/qa/combined-media-spacing-local-20261130-v1/finding.md and Readmde.md. Prior actual overflow visible painted canvas7.375px per side1440 /7.8125px390. Geometry alone did not prove clipping.
- Accepted minimal fix: establish clipping only on already calculated .team-portrait wrapper; full real portrait/ratio/media bytes/text/layout and portfolio/video stay unchanged.
- Source /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/worktree; isolated branch codex/qs-team-portrait-overflow-fix-20261130; exact parentd3a67e473eea2c9cc43da74fa272706b5bba0213. Same pending combined feature, no second PR.
- Product delta exactly one CSS declaration: overflow:hidden added to final .team-profiles .team-portrait rule. Other52product files, all33media, private11, allowlist and all other CSS/HTML/JS/content data exact parent. No image reconstruction/editing/retouch/AI, no geometry/layout/copy changes.
- Exact final clean commit/tree/archive/payload/allowlist identities after commit/build: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/freeze.json and /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/READY_FOR_QA.md. Tracked packet avoids self-reference.
- LOCAL mock http://127.0.0.1:8064/__local_demo; direct http://127.0.0.1:8064/index.html#team; PID5483, stop kill5483. Start python3 -B operations/implementation/screenshot-fixes-20261105-v1/preview.py --port8064 from source.
- Existing mock sender/outbound connection denial/self-only CSP/public allowlist retained; no credentials. Live deployment of this fix NOT RUN / UNKNOWN.
- Preserve d3a source/archive/freeze/HOLD evidence and all ten old previews/tabs. Old8063styles still equal exact parent. Disposable one-photo404 preview8065 PID5841 stopped after author check; no permanent fixture/data mutation.
- Author actual1440x1000: all four wrappers compute overflowX/Y hidden; midpoints on-screen. Hit-tests2px outside both edges return no portrait img;1px inside both edges return the correct portrait. All4natural640x800 load. Real nonblank screenshot /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/evidence/team-1440.jpg.
- Author actual390x844: all four portraits individually brought into view; same outside/inside hit-test checks pass. Оля image box still has original x28.1875,width333.6328 with wrapper x36,width318, but padded canvas no longer paints/hits outside. Real nonblank mobile screenshot /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/evidence/team-390.jpg preserves whole Оля frame/face/hair and names/copy.
- Author focused900x1000 and320x844 checks on Оля also pass hidden overflow, outside absent/inside present, full geometry and no horizontal overflow. No complete historical matrix repeated.
- Across10checked portrait/viewport pairs, genuine content projected edges match wrapper within0.1CSSpx; image640/800 ratio and full height remain intact. Clipping removes only known normalization bands. All prior framing offsets/sizes unchanged.
- Actual one-portrait404 on disposable local fixture: Руслана fallback text fully inside clipped wrapper (35px side/bottom clearance), name/services/bio readable; other3genuine photos load. Existing unavailable renderer not changed.
- Affected viewer smoke320: work1 uses original02 before/after/counter1of4, range50→51; Escape closes/restores case-card-1 focus and clears scroll lock. Portfolio/video CSS/media and other passed QA groups preserved exactly; no broad backend/manualPlay/full historical replay.
- Author evidence /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/evidence: desktop-1440.json, mobile-390.json, olya-900-320.json, team-1440.jpg, team-390.jpg, portrait404.json, affected-viewer-smoke.json. Source/HTTP invariants /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-team-overflow-fix-20261130-v1/author-source-checks.json.
- Allowed retest: read-only LOCAL browser/HTTP, exact clipping/hit-test and real painting1440/900/390/320, full4portraits/name/copy/media, affected fallback/viewer. Write quota0. No forms/API POST/provider/social/map calls/push/PR/merge/deploy/SSH/secrets/paidAPI/settings/shared-service changes.0submissions.
- Canonical independent target qs-quality-reviewer / qs-quality-review, thread01a10ca1-abff-74b1-9c13-15bc6634663f. Root routes exact new build for focused retest plus affected regression. Actual independent fix delivery/acceptance NOT RUN at author freeze; prior QA HOLD stays open pending canonical retest.
- No known new defect observed in author scope. Device/Safari/exhaustive matrix NOT RUN. Temporary viewport override reset; local screenshots/interaction only; user settings/old tabs untouched.
- Source writer stops after freeze; local CRM required/external notifications disabled. Exact owner local visual review still required before publication.

## Scenario evidence
| ID / tier | Expected | Author actual | Result |
|---|---|---|---|
| O1 / real local hit-test + screenshot | Actual image clipped beyond wrapper | all4at1440/390; Оля900/320; outside2px absent/inside1px correct | PASS |
| O2 / source + geometry | Full authentic photo/ratio unchanged | full content edges<0.1px; all33media exact | PASS |
| O3 / controlled local failure | Caption/text remains readable with clipping | one404Руслана/other3load; caption inside | PASS |
| O4 / local affected UI | Viewer/range/close/focus intact |320work1/range51/Escape/opener/unlock | PASS |
| O5 / independent exact-build retest | Canonical reviewer resolves finding | root routing pending; oldd3a remains HOLD | NOT RUN |

## Independent disposition
PENDING canonical focused retest of this exact fix. No author independent acceptance; old QS-QA-20261130-TEAM-MATTE-OVERFLOW HOLD evidence remains immutable. Then exact owner visual review, with no publication implied.
