# Measurement, indexing and Ads attribution are separate decisions

This exact local candidate targets https://qshair.com.ua and G-5CKN1NH49Q, with Enhanced Measurement off as supplied by the coordinator. Production measurement readiness is configured; visitor consent still blocks the tag until analytics permission. Indexing remains independently false: both pages noindex/nofollow/noarchive, robots Disallow and empty sitemap. Search Console verification does not itself enable indexing or imply approval to deploy this candidate. A later indexing change regenerates new bytes and requires the matching review/QA scope.

## What the candidate can demonstrate

One direct gtag.js loader, one GA4 config and one explicit page_view after consent. Fixed anonymous booking/calculator engagement is distinct from generate_lead. Only the existing correlated callback HTTP200/delivered/nonempty receipt/matching request branch is eligible. Same-tab/session repeated status and reload are deduplicated; no global exactly-once guarantee across devices or cleared storage. No form UUID/receipt/contact/amount is an analytics parameter.

The localhost owner mode runs the same product HTML/CSS/JS except one explicitly derived site-config.js. It never appends the Google script; events are shown in a local inert trace. The latest unchanged backend runs only disposable mock state and a mock sender. This proves local UI/command/acknowledgment behavior, not delivery to Google/Ads/Telegram.

## Specific attribution limitation

Existing privacy sanitation is retained: page_location contains only origin plus one allowed path; query and fragment are removed, page_referrer is empty, ignore_referrer=true and url_passthrough=false. No explicit gclid/gbraid/wbraid/UTM extraction, storage or campaign parameters are added. Native address-bar query is NOT removed, so Google's real library might independently inspect it; the inert local sink cannot establish that behavior. Do not equate sanitized command payloads with a proof about every request of the actual Google library.

Consequently aggregate consented GA4 page/lead counts are the intended first capability; reliable Google Ads click-to-conversion attribution is UNVERIFIED and not ready to claim. The currently denied ad_storage/ad_user_data and absent Ads import approval/account linkage are additional independent constraints. No advanced-consent cookieless collection, enhanced conversions, ad personalization or direct AW tag is introduced to compensate.

Google documents auto-tagging/click IDs and the need for gclid to survive redirects and be observable on the landing page; campaign metadata can be passed through explicit campaign configuration. This candidate does neither a new campaign allowlist nor an Ads account setup. Before relying on Ads bidding/conversions, obtain a separate decision about privacy-safe campaign/click-ID collection and consent, actual Ads–GA4 linkage/import/key-event/counting configuration, and authorized real-library attribution/receipt testing. Keep existing www/apex redirects query-preserving; do not modify them here. If all query stripping is retained without an approved attribution alternative, disclose the resulting reporting limitation and do not label a click as a confirmed lead.

No ad spend/campaign activation, direct Ads conversion tag, account setting or server/DNS change occurred in this task.

Primary references consulted30Nov2026:

- [Google Ads auto-tagging checks](https://support.google.com/analytics/answer/2938246?hl=en): gclid/landing-page and redirect requirements.
- [GA4 Ads final URLs](https://support.google.com/analytics/answer/10723132): current GA4 tagging guidance, not legacy UA.
- [GA4 configuration fields](https://developers.google.com/analytics/devguides/collection/ga4/reference/config): page/referrer overrides and explicit campaign fields.
- [Consent modes and categories](https://developers.google.com/tag-platform/security/concepts/consent-mode): analytics, advertising storage/data and personalization are distinct.
