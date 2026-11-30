# READY_FOR_QA — portfolio media spacing

- Request qs-portfolio-media-spacing-local-20261130-v1; handoff evt-owner-cdfddbfe1d3caa5242e0e4f5; parent evt-owner-6146fa1c46a5e106163b18c7; executor qs-web-developer.
- Owner screenshot asks to reduce dark internal/side fields in four case thumbnails, tall caption bars and side framing around videos. Scope here is portfolio/video only. Team portrait-padding follow-up is a separate next assignment; root will combine it before independent QA rather than repeat unchanged QA.
- Canonical target qs-quality-reviewer / qs-quality-review, thread01a10ca1-abff-74b1-9c13-15bc6634663f. No independent QA delivery/acceptance yet.
- Source /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/worktree; isolated branch codex/qs-portfolio-media-spacing-20261130; exact parent095b9dc56a827b8adc3a7ec8a9503cd90e34f052. Same pending team feature/eventual MR. Prior sources/freezes/previews/tabs preserved.
- Exact final clean commit/tree/full archive/payload identity after commit/build: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/freeze.json and /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/READY_FOR_QA.md. Tracked packet avoids self-reference.
- Only product file changed: site/styles.css, appended scoped thumbnail/caption/video rules. Other52product files, private11, all33media, content data, HTML/JS and allowlist exact parent. No encoding, AI editing, media byte changes or added libraries.
- Real source inspection: all eight active WebPs960x1200 include previously added solid padding. Frozen asset manifest records true content widths920/915,686/908,909/923,699/692; every content height1200, yoffset0. Matching hashes verified. Presentation clips only these known padding bounds; no supplied photo content cropped. CSS grid halves use corresponding content ratios and a2px seam; actual underlying image display ratio remains960/1200. Fullscreen comparison remains unchanged, including original padded canvases/error guards.
- Case thumbnail heights now follow each actual pair rather than a common distorted/cropped frame; two desktop columns/four cases unchanged, cards align at row starts. This intentionally yields different card heights where source proportions differ. Caption padding17→10px desktop /15→9px mobile; title21px desktop/20px mobile.
- Six MP4 tkhd display dimensions and browser metadata inspected: five720x1280, one700x1280. Videos use intrinsic ratio, centered3/2/1columns up to320px each; no forced4/5box or side matte. Native controls, preload metadata, paused initial state/no autoplay and manual Play unchanged.
- Media geometry/provenance /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/media-framing-manifest.json; source/HTTP invariants /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/author-source-checks.json.
- LOCAL mock http://127.0.0.1:8062/__local_demo; direct http://127.0.0.1:8062/index.html#portfolio. PID98359, stop kill98359. Run python3 -B operations/implementation/screenshot-fixes-20261105-v1/preview.py --port8062 from source.
- Existing mock sender, outbound socket denial, self-only CSP/public allowlist retained. No credentials needed; no live deployment of this change / NOT RUN.
- Allowed author/QA actions: read-only LOCAL browser/HTTP; inspect all thumbnails/full photo bounds, captions, responsive3/2/1videos/no side fields, controls, manual local Play/pause, selected-work range/close/focus. Write quota0; no contact data/real form/API POST/provider/social/map sends/push/PR/merge/deploy/SSH/secrets/paidAPI/settings.
- Actual desktop3456x1924: four628px cards; photo heights408/470/409/538px; caption44px vs prior about60px. Every original frame retained, padded side/central strips absent except intentional2px seam. Saved valid desktop screenshot /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/evidence/portfolio-desktop.jpg.
- Browser video boxes320x568.875 for720x1280 and320x585.14 for700x1280; ratios match native within rounding; controls true, all initially paused/autoplay false. Manual keyboard Space starts first local video, time advances to15.08s, second Space pauses at15.10s.
- Actual mobile400x844: one360px case column, caption41px, photo heights233/268/233/307px; videos one320px column; no overflow, four team profiles present, removed trust/oldgallery nodes0.
- Actual tablet900x1000: two406px case columns/two320px video columns/no overflow. Narrow320x568: one288px case/video width, native-ratio video heights512/526.6px and controls present; no overflow.
- Mobile work4 still opens original05before/after/counter4of4, range50→51; Escape closes, restores case-card-4 focus and clears scroll lock. Native controls and own local playback only; video paused before reload. Temporary viewport reset and no zoom/settings change.
- Evidence /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-portfolio-spacing-20261130-v1/evidence: desktop.json, mobile.json, tablet.json, narrow.json, manual-video.json, mobile-modal.json, console-errors.json. Responsive computed geometry and real interaction checked; dedicated mobile screenshot/native device/Safari NOT RUN. No whole historical matrix or repeated404 fixture.
- Fourteam/portrait padding unchanged here; prices/calculator/forms/backend/hours/noindex/FAQ/map and removed trust/oldgallery stay unchanged. No independent or owner approval copied from prior builds.
- Source writer stops after full freeze. Next: root assigns separate team portrait-padding task on descendant, then routes final combined exact build to canonical QA and owner visual review. Local CRM required, external notifications disabled;0 submissions; no publication.

## Scenario evidence
| ID / tier | Expected | Actual | Author result |
|---|---|---|---|
| M1 / real desktop + provenance | Remove only solid normalization fields, retain full photos |8hash-matched bounds; original content fully visible;2px seam | PASS |
| M2 / real browser geometry | Compact captions and intrinsic video frames |44px desktop/41mobile; native video ratios | PASS |
| M3 / real local playback | Native manual controls, no autoplay | paused initial/Space plays/time advances/Space pauses | PASS |
| M4 / responsive DOM + interaction | Desktop/tablet/mobile no overflow; viewer preserved |3456/900/400/320CSS, work4/range51/close/focus | PASS |
| M5 / source + HTTP | Team/all media/unrelated product unchanged |52otherfiles/33media/private11/allowlist exact | PASS |
| M6 / independent QA + owner review | Final combined next version assessed | pending separate team-padding task/root routing | NOT RUN |

## Independent disposition
PENDING final combined build after separate team-padding assignment, canonical focused QA, then fresh exact owner visual review. This packet records portfolio-only author evidence; no release acceptance.
