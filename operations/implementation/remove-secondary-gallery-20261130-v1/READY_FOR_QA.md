# READY_FOR_QA — team candidate without obsolete secondary gallery

- Owner request: qs-team-remove-secondary-gallery-local-20261130-v1; handoff evt-owner-09382f51adf282d860d6b5c1; parent evt-owner-6146fa1c46a5e106163b18c7; implementation owner qs-web-developer.
- Canonical independent target: qs-quality-reviewer / qs-quality-review, thread 01a10ca1-abff-74b1-9c13-15bc6634663f. Coordinator routes this exact combined candidate; independent delivery/acceptance NOT RUN at author freeze.
- Accepted scope: remove screenshot-identified OLD three-photo carousel and adjacent “Мікрокапсули. У деталях.” row below the NEW four before/after cards. Delete obsolete HTML rather than comment it. Same pending team feature/eventual MR; no second PR created.
- Expected outcome: four new comparisons followed by existing videos, without old photo controls, capsule aside, orphaned links or reserved empty row. All four real team profiles remain exactly owner-liked d37 content.
- Isolated descendant from d37c5eb3644645827aa81209f4e436b3423e0f22; branch codex/qs-team-without-secondary-gallery-20261130; source /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-remove-secondary-gallery-20261130-v1/worktree. Previous frozen d37 archive/source/8058 retained. d37 owner “все гуд” and prior independent team QA do not approve the newly changed combined bytes.
- Exact final commit/tree/archive/payload identities after commit/build: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-remove-secondary-gallery-20261130-v1/freeze.json and /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-remove-secondary-gallery-20261130-v1/READY_FOR_QA.md. Tracked packet omits self-referential commit identity.
- Product changes only site/index.html, site/script.js, site/styles.css. Remove old secondary HTML wrapper/three slides/controls/capsule aside and its unused lightbox dialog. Remove dedicated gallery and lightbox handlers; galleryTrack had an unconditional null dereference that would otherwise stop later initialization. Remove exclusive lightbox booking condition and obsolete portfolio-secondary layout rules. Shared case viewer/renderTeam/calculation/content data remain exact.
- Other50 of53 existing product files and private11 unchanged. All33 media files remain exact bytes, including4portraits/10casephotos/6videos; allowlist unchanged. Portrait source/mapping remains privately archived in prior d37 artifacts; no re-encoding or source photo mutation.
- Four case IDs02–05/display1–4, desktop2x2/mobile1column, selected-work full-screen viewer, four team names/roles/services/bios, calculators/master prices/form payload/backend/hours/noindex/review comment/FAQ/map/videos/header all preserved.
- LOCAL mock preview http://127.0.0.1:8060/__local_demo; direct http://127.0.0.1:8060/index.html#portfolio. Owned PID85639, stop kill85639.
- Start from source: python3 -B operations/implementation/screenshot-fixes-20261105-v1/preview.py --port8060. Existing mock sender, outbound connection denial, self-only CSP and public allowlist retained. No credentials needed. Live deployment of this revision UNKNOWN / NOT RUN.
- Allowed read-only LOCAL UI/HTTP: inspect old row absence, card-to-video continuity, four comparisons/open/range/close/focus, team content/portraits, mobile menu/booking scheduling, console errors. Write quota0. No forms/POST/provider delivery/social/map sends/push/PR/merge/deploy/SSH/secrets/paidAPI/settings/workflow/grant changes.
- Evidence /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-remove-secondary-gallery-20261130-v1/author-source-checks.json and /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-remove-secondary-gallery-20261130-v1/evidence: desktop.json, portfolio-desktop.jpg, comparison-smoke.json, mobile-400.json, team-preserved.json, console-errors.json.
- Author real desktop UI actual2592x1443: obsolete DOM selectors0, four cases in2columns, four correct team names; no horizontal overflow or content-load error. Cases lead directly to retained videos with normal38px spacing; screenshot confirms no obsolete row/reserved blank area.
- Desktop selected-work smoke: original02 before/after, counter1/4, range50→51, Escape closes, case-card-1 focus restored, body scroll lock removed.
- Author real mobile DOM/interaction actual400x844: obsolete selectors0, four cases/one column, no overflow; retained-video gap38px. Work4 opens correct dialog/counter4/4 and disabled next, Escape restores case-card-4/no lock. No JS error logs captured.
- Four existing team portraits load normally and exact names/copy remain; no whole historical team/404/calculator/backend matrix repeated because those implementations/data are unchanged.
- Limitation: viewport override screenshot returned a blank compositor image, so mobile visual painting is NOT verified by an image. Desktop normal screenshot valid. Independent focused mobile visual check required; real device/Safari NOT RUN. Temporary viewport override reset, user zoom unchanged.
- Focused local syntax/diff/full-build checks are author evidence, not independent acceptance. No product defect observed in changed scope; limitation above remains explicit.
- No new synthetic contact data or database writes;0 submissions. New preview retained, all prior previews/archives preserved; no temporary fixture required. Local CRM required, service external notifications disabled.
- Source writer stops after exact freeze; coordinator routes canonical focused QA then refreshed local owner review of combined team+removal candidate. No publication authority.

## Scenario evidence
| ID / tier | Expected | Actual | Author result |
|---|---|---|---|
| R1 / source + real desktop UI | Old carousel/capsule removed, no orphan controls/gap |0obsolete nodes, direct case→video38px, screenshot | PASS |
| R2 / real desktop interaction | Four new cases still functional | work1/range51/close/opener focus | PASS |
| R3 / real mobile DOM/interaction | No obsolete row; one-column cases still open |400CSSpx/no overflow/work4/close/focus | PASS; mobile painting NOT RUN |
| R4 / source + real local UI | Four owner-liked portraits/copy unchanged | content-data exact,4normal loaded portraits | PASS |
| R5 / source + HTTP | Assets/private/backend preserved; script initialization succeeds |50other product files/33media exact; no JS errors | PASS |
| R6 / independent QA + owner review | Exact combined bytes reviewed | coordinator routing/review pending | NOT RUN / PENDING |

## Independent disposition
PENDING exact-build canonical focused QA and refreshed owner visual review. Prior d37 team acceptance is historical; no copied acceptance for this revision. Fixes need focused retest/new identity.
