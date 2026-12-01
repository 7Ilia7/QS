# QS apex-only indexing — LOCAL configuration candidate

Assignment `qs-seo-apex-only-local-20261201-v1`, handoff
`evt-owner-ddddee970367a4f7340d4a8c`. Isolated branch
`codex/qs-seo-apex-only-local-20261201-v1` from verified remote main
`85083d1ec9dd1a12466a558cd942c3e80ecbdbcc`. No push, PR, merge, deployment,
SSH, Search Console submission or Ads action is authorized/executed here.

## Candidate

Only `indexing_enabled` changes to true in `release/site-settings.json`.
The existing unchanged generator produces `index, follow` metadata in index
and privacy HTML, a crawl-allowing robots.txt and sitemap containing ONLY
`https://qshair.com.ua/`. Privacy remains outside the sitemap under the existing
selection design; its policy/body is not edited. Canonical/OG/business content,
forms, consent/measurement/Ads config, assets and all11private files are unchanged.
Four public payload members change: index/privacy metadata, robots and sitemap;
the other53 product members are byte-identical to published8508.

The proposed Caddy addition targets ONLY
`quality-service-hair.165-245-223-138.sslip.io`, setting `X-Robots-Tag: noindex`
on HTML and non-HTML responses, including ranges/304 and existing redirects.
A matching error-route header covers the separate generic502 handler too.
No host redirect/catch-all or user-agent-dependent content is introduced.
Temporary root/privacy/assets stay operational; shared robots allows crawlers
to read the noindex header. All canonical and sitemap URLs remain apex URLs.

Google requires crawling access to observe noindex; blocking robots.txt would
hide that instruction. Headers also apply to non-HTML resources. See
[Google's noindex documentation](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
and [Caddy header semantics](https://caddyserver.com/docs/caddyfile/directives/header).
This is a technical directive proposal, not proof of Google crawling, removal
from existing results, indexing completion or ranking. No indexing request sent.

## Caddy provenance and exact boundary

`baseline-QS.Caddyfile` is the retained activated /home QS slice, SHA256
`0bae352c9b291d03ebc1f84294a6bde7b8e88a6d948b5ece3232e895eae01e53`.
Chain: approved-home8071 config activation → approved-prelaunch8072 before/after
host receipts → final production QA. Last attested full server config SHA256
`9f47e0504c5544d2be0775cc2ab95db6167a41a19c96766180755c52af4cef48`, active QS
route56d437… and home handler705a3e… . No fresh host/config read was performed
because SSH is prohibited in this LOCAL task; later activation needs fresh drift
checks. This local file is a QS SLICE, never a complete shared-server replacement.

`render.py` adds the two exact-host header fragments; `production.diff` shows
all proposed changes. Removing those fragments restores the baseline text
byte-for-byte, including forms/proxy limits/timeouts, API404, www308, home308,
static handler and error policy. Both full QS slices adapt on native Caddy2.6.2.

## Owner previews and reproduction

- Apex representation: <http://127.0.0.1:8073/> (indexable metadata, no noindex header).
- Temporary representation: <http://127.0.0.1:8074/> (same site, noindex HTTP header).
- Captured actual local headers: <http://127.0.0.1:8073/__headers>.

The two loopback fronts send fixed represented Host values to loopback Caddy8075.
The internal server uses the exact production header fragments and /home rules;
this is actual native host matching, not simulated Python/JavaScript headers.
All listeners bind127.0.0.1, admin and automatic HTTPS disabled, XDG data/autosave
confined outside source. Existing verified native Caddy2.6.2 is reused without
download/global install. Tool/runtime/evidence path:
`/Users/a1/.codex/visualizations/2026/10/22/01a164af-6631-7ff3-b597-293dcee70c89/qs-seo-apex-only-local-20261201-v1`.

Preview-only differences: disabled per-port runtime config overlay, CSP blocking
connections/frames/form actions, denied APIs and non-GET/HEAD requests at the
front, inert forms upstream internally. No production backend/provider can be
contacted, including direct8075 forms requests. These safety stubs, diagnostic
page and proxy-front headers are NOT production changes or artifact members.
Original site/production measurement code and consent behavior remain unchanged.

From this directory, with retained verified Caddy and a runtime outside source:

```sh
python3 render.py --check
python3 preview.py --caddy /absolute/path/caddy --runtime /absolute/path/runtime
python3 check.py --runtime /absolute/path/runtime --output /absolute/path/http.json
node browser.mjs /absolute/path/evidence-directory
```

Actual checks:85 existing release/metadata/source tests (including four metadata
policy cases newly reached by existing required CI discovery),32 backend tests,
generator drift/assets/JS syntax;136 native loopback HTTP assertions covering
all46public files on both fronts with isolated config overlays, GET/HEAD,
robots/Googlebot crawl access, exact single sitemap URL, ranges/304, errors,
home query, preserved www and precise host boundary. Real owned Chrome rendered
apex1440/temporary390 and actual headers page; screenshots inspected.0 real
POSTs/external forwarding; contexts closed, previews retained.

Initial native probe found deferred normal header absent after the independent
error pipeline; a scoped same-host error header fixes it. Initial config/headers
and observation retained; final136 checks include correct502 header behavior.
No production defect/status changed during this local preparation.

## Future release ordering — requires exact owner approval and independent QA

1. Reconfirm approved source/payload and independent QA. Before ANY main merge
   can expose indexable bytes, read actual installed complete config/QS slice,
   validate drift against this chain, make a protected exact backup, and stage
   only these header additions. Validate the complete config and use existing
   compare-before-atomic-apply/graceful-reload procedure, preserving all other
   sites/services/config/state. This LOCAL task does not perform that operation.
2. Verify normal-TLS temporary HTML AND non-HTML200/HEAD/range/304/redirect/error
   noindex headers first. Current draft robots may still disallow crawling until
   the content switch; header presence must already be proven by direct GET.
   If installation/readback is uncertain or fails, reconcile/stop; do not merge
   indexable source or blindly repeat the effect.
3. Only after the temporary guard is proven active: normal exact branch/PR CI,
   ordinary main merge, trusted full main build and existing AUTO once. Do not
   change readiness/workflows, DNS, account settings, consent/analytics or Ads.
   Updated shared robots allows Google to see the temporary host's header.
4. Read actual installed release receipt and normal-TLS apex metadata/canonical,
   robots/sitemap, absent apex noindex header; temporary same content+noindex on
   all relevant types, no extra root redirect, existing home/www/API behavior.
   Route independent LIVE QA with zero submissions/provider events. No Search
   Console submission or Ads launch follows implicitly from deployment approval.

Rollback order is mandatory: restore previous non-indexable content/version8508
through the protected release path FIRST, verify actual old metadata/robots/
sitemap with the temporary header still installed, THEN consider removal of the
temporary guard only with reconciled config/authority. Leaving the guard is safe.
Never remove it while indexable shared bytes may still be served or an uncertain
AUTO may switch pointers. Preserve current application data; no state restoration.

Current production indexing remains unchanged. Local source/build readiness,
independent QA, owner approval, config activation, source release and actual
Google crawl/index state are separate facts. Freeze/READY outside the worktree
bind exact local commit/build and retained preview process for the coordinator.
