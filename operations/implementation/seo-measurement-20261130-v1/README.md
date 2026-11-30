# Local SEO and measurement foundation

Owner request qs-seo-measurement-foundation-local-20261130-v1, handoff evt-owner-ada833d52d03c6a231c9c435. Local code foundation only; no domain, Google account, Ads conversion or SEO launch activated.

## Static metadata and configuration

`release/site-settings.json` is the single reviewed source. `python3 -B automation/site_metadata.py` generates both HTML metadata blocks, robots, sitemap and public site-config.js; `--check` detects drift. The existing full build checks drift and binds settings bytes to the source commit. Public allowlist adds consent.css, measurement-core.js, measurement.js, site-config.js only. Backend/private files unchanged.

Current draft retains temporary canonical/OG origin, both pages noindex/nofollow/noarchive, robots Disallow and empty sitemap. qshair.com.ua is only an unverified candidate in source settings, never a claimed canonical. Future launch requires an actual HTTPS origin, verified ownership and exact launch approval. Generator then consistently switches canonical/OG/JSON-LD/robots/sitemap. No invented lastmod, rating/reviews, address or qualifications.

UA title/description accurately describe extensions in Kyiv; one H1 and business copy retained. HairSalon uses actual phone, Kyiv/UA, existing Instagram, daily10:00–20:00 and genuine existing image. Street/postcode unknown; no rich-result qualification claimed. Existing favicon is a real256x256squareWebP logo. No new media.

## One measurement path

Direct Google tag/gtag.js -> GA4 only. Do not add GTM, an AW conversion tag or a second GA4 loader. Future Ads setup imports the one confirmed generate_lead GA4 key event, with separate account/conversion/counting approval. Engagement clicks are not primary conversions. No Ads IDs, campaign or spend.

Loader requires enabled launch config, exact current HTTPS origin, real format-valid GA4 ID, confirmed disabled stream Enhanced Measurement, and explicit analytics consent. Settings defaults: enabled=false, ID=null, enhanced_measurement_disabled=false, ads_import_approved=false. No consentless/cookieless pings intentionally emitted. Format validation is not proof of an actual account; coordinator verifies account/stream before activation.

UA modal on both footers: unconfigured services visibly off/grant disabled; necessary-only and close available. Configured service requires choice; analytics and ads consent separate; personalization/signals off. Consent localStorage expires after180days; corrupt/expired/unwritable storage fails closed. Revocation disables the tag, clears accessible matching Google measurement cookies and reloads after saving refusal. In-flight/already-sent data cannot be recalled. Storage failure immediately stops this page and reports unsaved choice.

Only fixed payloads: sanitized origin+allowed pathname without query/hash; empty referrer; booking_channel/placement enums; lead_source=callback. No name, phone, free text, UUID/receipt, estimator value/currency or customer data. GA4 stream Enhanced Measurement must be disabled to prevent auto outbound-link/form events bypassing this vocabulary. No enhanced conversions/user-data upload or personalized ads.

booking_click and calculator_use are engagement. generate_lead originates only from forms.js correlated HTTP200 + delivered + nonempty receipt + matching request/type callback. Pending/accepted/unknown/failed or HTTP200 alone do not count. Core rechecks and records SHA256 request fingerprint before emit; concurrent/repeated status/reload in the same tab session deduplicated. Storage failure/corruption/full256ledger suppresses event. No retrospective queue after later consent.

Dedup scope is tab/session, not global exactly-once across devices or cleared storage. Authoritative server-wide counting would need separately scoped backend/measurement work. Current server receipt supports this bounded browser signal; backend unchanged. Real provider/GA4/Ads receipts NOT tested.

Maps has separate per-page external-content permission: original embed URL/point kept inert in data-src, no automatic request. Explicit UA allow warns of Google contact; disable removes iframe src. Analytics permission and Maps permission independent. Local task never clicks map-load; strict CSP/outbound denial retained.

## Performance and checks

Mobile baseline observed six MP4 responses/prepared videos on first screen. Six files total33.6MB, largest11.1MB. Preserve all media bytes; preloadnone +600px IntersectionObserver margin defers offscreen metadata, native controls/manualPlay retained; fallback uses metadata if observer unsupported. Initial final capture has0MP4 responses/ready0; near-block metadata and native Play/pause work. Local unthrottled/cache-sensitive resource evidence only, no Lighthouse/CWV/production speed claim.

Commands: `python3 -B automation/site_metadata.py --check`, `python3 -B automation/test_site_metadata.py`, `node automation/test_measurement.cjs`, `node automation/test_measurement_browser.cjs`.

Tests execute actual core, real forms.js mocked status path and actual measurement.js with an inert tag/command sink. No network/form submits. Real local Chromium IAB390/1440 checks cover metadata, consent refusal/Escape/focus, privacy readability, equal media/portrait clipping, no auto Google/map load, media deferral and native Play/pause. Author evidence is not independent acceptance.

## Remaining activation work

Coordinator-owned domain purchase/ownership/DNS/TLS/redirects/serving policy, exact owner review/canonical QA/CI/release; Google account/GA4 stream ID with Enhanced Measurement off and retention/privacy review; Ads account link and one conversion import/counting approval; Search Console ownership/sitemap submission and exact launch permission. Current draft guards remain until approved. Verify actual serving CSP and separately approve narrowly required Google origins; this task weakens no CSP/server policy. Real Google consent/cookie/network/GA4/Ads receipts need separately authorized activation. No legal compliance guarantee.

## Official primary references, consulted30Nov2026

- [Basic consent](https://developers.google.com/tag-platform/security/guides/consent?consentmode=basic): block tag until consent, default then update categories.
- [GA4 generate_lead](https://developers.google.com/analytics/devguides/collection/ga4/reference/events#generate_lead): lead acquisition; project uses confirmed server delivery, no unverified monetary value.
- [Robots limitations](https://developers.google.com/search/docs/crawling-indexing/robots/intro): crawling restriction is not an absolute deindexing guarantee. Owner-required draft guards retained.
- [LocalBusiness](https://developers.google.com/search/docs/appearance/structured-data/local-business): actual supported facts only; precise address missing, not invented.
- [Favicon](https://developers.google.com/search/docs/appearance/favicon-in-search): real square icon, no guarantee of Search appearance.
- [Privacy controls](https://developers.google.com/tag-platform/security/concepts/privacy): consent and disabling privacy features are separate controls.
