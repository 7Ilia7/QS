# READY_FOR_QA — hours / public review research

- Request: qs-hours-and-instagram-content-candidates-20261127-v1.
- Implementation handoff: evt-owner-32db085726671dde0e76b733; parent evt-owner-6146fa1c46a5e106163b18c7.
- Owner: qs-web-developer. Canonical QA: qs-quality-reviewer, thread 01a10ca1-abff-74b1-9c13-15bc6634663f.
- Accepted outcome: visible Ukrainian Щодня 10:00–20:00, matching HairSalon schema all seven days; no flexibility promise. Public review candidates only, owner selection pending.
- Source: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/worktree, branch codex/qs-hours-instagram-20261127, based on freshly fetched origin/main 4fa0013854c312a39530607b5513c73574ec624b.
- Immutable exact SHA/build/digests: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/freeze.json and /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/READY_FOR_QA.md, written after local commit/build. These identify this packet's source, no moving branch sign-off.
- Product diff: site/index.html only, three changes: hours paragraph, JSON-LD hours, remove hours-awaiting phrase while retaining address clarification.
- Address discrepancy: fresh main has city-only Kyiv and no street/postcode. Preserve exact source wording and map; do not treat brief's existing-address reference as a request to add unrelated address content.
- Preserved: phone +380985601157, prices, map src/fallback URL, CSS/layout, scripts, backend11, content slots, hidden review, noindex guard.
- Environment: LOCAL MOCK ONLY. Preview http://127.0.0.1:8050/__local_demo; direct contact http://127.0.0.1:8050/index.html#contact. Public bytes verified equal source. Live deployment UNKNOWN / not inspected.
- Startup: python3 -B operations/implementation/screenshot-fixes-20261105-v1/preview.py --port 8050. Owned PID/stop in /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/preview-process.json. Unchanged preview server constructs mock sender; outbound socket disabled; CSP blocks external map.
- Allowed QA: read-only local UI/HTTP, contact navigation, inspect hours/schema, desktop/mobile layout and affected phone/map link attributes. No external contact links or forms submit. Write quota0; no test data/cleanup required.
- Evidence: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/author-http-check.json; /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/author-checks.md; /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/evidence/hours-desktop.jpg (1728x906), hours-mobile.jpg (390x844).
- Review candidates: /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-hours-instagram-20261127-v1/instagram-review-candidates.md; public highlight source and three screenshots. No product insertion; public author identity/reuse permission not independently established.
- Risks/limits: mapping not accepted in mock preview due intentional CSP. Native phone/device/Safari, actual opening-hours operations, external delivery, server/live, Google activation NOT RUN. No unchanged historical calculator/API matrix replay.
- Handoff delivery/acceptance: READY artifact only. Coordinator must route exact frozen build using supported lifecycle; independent QA NOT RUN at author freeze.
- Parent: remains partial; team/cases, FAQ content, selected reviews and launch inputs pending owner decisions.

## Scenario evidence

| ID | Scope / expected | Author actual | Tier |
|---|---|---|---|
| H1 | One contact paragraph, exact confirmed hours | Visible desktop/mobile, no horizontal overflow observed | REAL LOCAL author observation |
| H2 | Seven weekdays, opens10:00 closes20:00; no other business JSON-LD change | Parsed schema and DOM match; seven unique days | LOCAL source/DOM |
| H3 | Remove resolved stale hours copy only | Address clarification retained; reconstruction equals main bytes after reversing three intended changes | LOCAL source |
| H4 | Preserve affected business/backend guard surfaces | Only public index changed;11private files unchanged; hidden review/indexing/phone/prices/map exact original bytes | LOCAL source |
| H5 | Preview serves exact modified index; no private/research files | HTTP200/indexSHA match; three private paths404; mock header/CSP present | REAL LOCAL HTTP |
| H6 | Review candidates genuine observed public source | Three reposts captured through normal public highlight UI, twelve quoted words total | PUBLIC browser research |

## Independent disposition
PENDING canonical QA. No author evidence is independent acceptance. Suggested focused
checks H1-H5 at exact frozen build; also assess font readability, mobile wrapping and
internal contact navigation. Hours-only change has no new negative form/API behavior;
those scenarios N/A. External map and delivery remain out of scope.

