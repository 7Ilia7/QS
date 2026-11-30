# Permanent-domain GA4 candidate — LOCAL v2, 30 November 2026

Request qs-permanent-domain-seo-ga4-owner-preview-20261130-v2; handoff evt-owner-d592b7a5dc014a469a6baaa6. New branch codex/qs-permanent-domain-ga4-preview-20261130-v2 starts at published main59dad0497d4a0add6e5880ed48654e6cb6bbbaed, including dd0afe7573c6ace1a7ea2cdcfb4753a38c729a6c. Read-only isolated GitHub clone was necessary because earlier local repositories lacked that commit. Canonical dirty checkout and previous archives/previews/tabs preserved. No remote write occurred.

Reused scoped-QA-passed1a2e7564abc5e06effde860d645942064e5b0bfa foundation, then generated new permanent-domain bytes. Old QA does not accept this new candidate. All11private payload members remain exact main59 bytes, including both-origin backend. All33media, styles.css, content-data.js and forms.css remain exact. Four approved team/four original02–05cases, equal media frames and compact spacing retained. No new content or backend behavior.

## Configuration decisions

release/site-settings.json schema2 independently records domain, indexing and measurement. Real https://qshair.com.ua canonical/OG/HairSalon URLs and G-5CKN1NH49Q are supplied by coordinator; Search Console verified and Enhanced Measurement off are supplied facts, not account actions performed here. Production target configured, NOT published/activated. Indexing_enabled stays false: both pages noindex/nofollow/noarchive, robots Disallow, empty sitemap. A Search Console verification or measurement ID does not authorize indexing. Tests cover independently enabling indexing and disabling measurement in disposable fixtures only.

One direct gtag path, no GTM or direct AW tag. Config/origin/Enhanced-off/consent gates remain fail-closed. No Google script before analytics consent. Separate ad consent is disabled until actual Ads import approval; ads_storage/ad_user_data/personalization denied. Existing fixed anonymous engagement events remain separate from generate_lead. Only matching acknowledged delivered callback branch with receipt is eligible; tab-session fingerprint dedup suppresses repeat/status/reload counts. No cross-device/global exactly-once claim. No names, phones, free text, request UUIDs, receipts or estimated revenue in event parameters.

Read ATTRIBUTION.md before Ads decisions: sanitation of page_location/referrer is retained, but the real Google library was not run and may inspect the native URL independently. Ads linkage/import/key event/counting and reliable click attribution remain unverified. No enhanced conversions, campaign activation or workaround tag was added.

## Owner preview and exact release bytes

- Safe review: http://127.0.0.1:8068/__owner. Header always marks LOCAL MOCK and requires synthetic inputs. The iframe runs same candidate HTML/CSS/JS; only /owner/site-config.js is a generated loopback local_preview derivative. Exact origin+mode+preview flag required. Adapter records inert local events and returns before creating a Google script. The map stays blocked in this mode.
- Exact files: http://127.0.0.1:8068/release/index.html and /release/<public path>. Every public response is byte-verified against the frozen production archive. Exact production config is inactive on localhost due to origin mismatch. Do not confuse runtime preview derivative with production payload identity.
- Latest unchanged backend runs in fresh TemporaryDirectory with mock sender, no production credentials. Socket outbound denied; strict self-only browser CSP. No external form/provider effect. User can exercise form with invented data and inspect anonymous trace in wrapper. This is not studio delivery proof.
- Owned retained PID69677, port8068. Only previous owned PID69098 was stopped to refresh wrapper layout and reset disposable mock state after checks. Earlier previews untouched. Current retained state is fresh; old synthetic browser form tab closed and new owned tab retained.
- Start from this worktree: python3 -B operations/implementation/domain-ga4-preview-20261130-v2/preview.py --port8068. Stop only the recorded owned PID after verifying its identity. No shared-service operation.

Author browser checks used outer390x844 /1440x1000; actual iframe390x679 /1440x897 because warning header remains visible. One mock callback acknowledgment produced one anonymous lead; full reload produced no new lead; revoke/refuse reload left empty trace. Sanitized network capture contains only local8068 HTTP, exactly one local POST, zero Google/provider requests. New retained mock server was reset afterward. Evidence records historical mock trace without contact values or UUIDs. No screenshot or log contains real customer input.

## Checks and serving policy

Author checks: metadata3tests with subcases; core/forms10scenario groups; actual adapter7groups; existing latest-backend two-origin9tests. All mocked/local. Actual forms.js status integration, unknown/mismatch/no-receipt/no-consent/repeats/storage failure/revoke and explicit loopback boundary are covered. Browser consent UI at390/1440, all equal case/video geometry, portrait clipping and no page overflow checked. Tests and screenshots are in external evidence/; no broad historical QA replay or production measurement test.

Two fresh normal-trust anonymous HEADs of apex and privacy returned200 without CSP/Report-Only. No currently observed serving policy change is necessary solely for this tag. CSP-PROPOSAL.md is a conditional QS-only operator starting proposal, never applied or parsed against complete live config. Its JSON-LD hash binds this source. Local strict mock CSP is not a production recommendation. Actual operator reconciliation/validation/authority and authorized Google endpoint testing remain separate.

Full build uses explicit allowlist and generated settings drift/provenance checks. External freeze.json binds final source/tree/archive/settings/allowlist/payload and all57members:46public/11private; tar58regular entries including release.json. External READY holds non-self-referential final identities. Source writer stops after freeze.

Independent QA and exact owner review are PENDING. Root routes canonical qs-quality-reviewer; this writer does not self-accept independent QA. No push/PR/merge/deploy/DNS/account/SSH/secret/provider/Google activation. Supported lifecycle/local CRM, external notifications disabled.

References: [Consent mode](https://developers.google.com/tag-platform/security/guides/consent), [GA4 configuration](https://developers.google.com/analytics/devguides/collection/ga4/reference/config), [Events](https://developers.google.com/analytics/devguides/collection/ga4/reference/events), [CSP](https://developers.google.com/tag-platform/security/guides/csp). Consulted30November2026; related Ads limits in ATTRIBUTION.md.
