# Serving CSP — operator proposal only, not applied

Fresh anonymous HEAD30Nov2026 on apex / and /privacy.html returned HTTPS200 with no Content-Security-Policy or Report-Only header. Python's local CA store failed issuer validation; normal system-trust curl succeeded, without TLS bypass. Evidence: external evidence/serving-headers.json. Reviewed Caddy QS-slice from the previous domain release also contains no CSP. This is not a live config audit or permission to change it.

Therefore no currently observed serving CSP blocks the direct GA4 tag. The strict self-only policy on localhost belongs to the mock preview and must NOT be copied to production as though it were the serving baseline. No server/header/route was changed by this task.

If the operator chooses to introduce/replace an enforcing CSP after exact owner approval, the following fragment is a scoped starting proposal INSIDE the existing qshair.com.ua site block. Reconcile current config and other policies first. This is not an executable installer and has not been parsed against the complete live config.

```caddyfile
@qs_candidate_pages {
    host qshair.com.ua
    path / /index.html /privacy.html
}
header @qs_candidate_pages Content-Security-Policy "default-src 'self'; script-src 'self' 'sha256-sVFdpOuf2bVzakqylLBeR12bFft2cZ4Ft7XoCOXZK6k=' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://www.googletagmanager.com https://*.google-analytics.com; connect-src 'self' https://www.googletagmanager.com https://*.google-analytics.com https://www.google.com; media-src 'self'; frame-src 'self' https://www.google.com; object-src 'none'; base-uri 'self'; form-action 'self'"
```

The inline hash binds the exact compact HairSalon JSON-LD in this candidate; regenerate it if metadata bytes change. All executable application JS is external/self. Existing dynamic inline styles need the current style allowance. Maps frame permission is for the separately consented existing embed, not automatic loading. The policy still permits the site's own forms/media. No unsafe-eval, wildcard network scheme, Ads/DoubleClick/Floodlight/TagAssistant/debug origin is added.

Google's GA4-without-Ads guidance lists googletagmanager scripts and Analytics/Google collection endpoints. This proposal intentionally narrows the Google wildcard to www.google.com; it may require further authorized endpoint observation for regional/feature behavior. It is NOT an Ads-capable policy, not proof that future Google library versions will use only these endpoints. Current implementation keeps ads_storage/ad_user_data/personalization denied and Google signals/personalization off. A future Ads-linked feature needs a separately reviewed policy/config/account decision, not a blanket domain expansion now.

Operator sequence after separate authority: read actual active config/headers; reconcile exact reviewed delta; locally parse/validate with installed Caddy/full config; retain rollback; apply only the QS matcher/policy via existing governed path; verify static pages, forms same-origin boundary, media, explicit Maps and consent before/after. A real Google request/receipt requires separate authorized activation scope. Do not restart shared services or replace unrelated route blocks from this fragment. No live action is authorized by this document.

[Official CSP endpoint guidance](https://developers.google.com/tag-platform/security/guides/csp), consulted30Nov2026. The endpoint section includes optional advertising features; they are not enabled here.
