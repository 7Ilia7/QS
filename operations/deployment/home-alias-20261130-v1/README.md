# QS: exact /home alias, local candidate only

Owner assignment: `qs-home-alias-diagnosis-local-redirect-20261130-v1`,
`evt-owner-dbd5f6eb5aa13a700f17fdd1`. Base published main:
`36ea7002c25f63b9f41ce173d794f53c97a1419e` (fresh remote ref matched).

## Observations and diagnosis

Fresh normal-TLS system curl: apex `/` and `/privacy.html` return 200 with
published bytes; `/home`, `/home/`, and `/home?…` return 502, JSON
`proxy_unavailable`, `Cache-Control: no-store`. Temporary host `/home` also
returns 502. `www/home?…` returns the existing 308 to apex with its path/query.
All sampled TLS verifications succeeded. This is an HTTP route error, with
no evidence of a certificate failure in these samples.

The published source has no `site/home` page. The retained audited QS Caddy
slice falls through to `file_server`, then maps errors to a generic 502.
Native Caddy 2.6.2 with that same static/error behavior reproduces the public
error; the added alias resolves it locally. This supports missing static
route + error masking as the diagnosis. The complete live Caddyfile was NOT
freshly read in this task; activating later requires an exact drift check.
The generic error policy is preserved, not broadly repaired here.

## Candidate and verification

`home-alias.Caddyfile` is the single shared redirect fragment. `render.py`
inserts it into a NEW copy of the retained QS slice. `production.diff` is
the full proposed change: one exact, case-sensitive path regexp and a 308
relative redirect after a path-only rewrite. `/home` and `/home/` preserve
query order, duplicates and encoding. No alias for `/homepage`, `/home/child`,
`/HOME` or arbitrary missing routes. Normal Caddy URL decoding still applies.
Both existing QS serving hosts inherit the rule; `www` keeps its existing
redirect, so `/home` there takes two hops. No wildcard fallback or client JS.

The nested `route` preserves rewrite-before-redirect order. Path-only rewrite
preserves the query. References: [Caddy rewrite](https://caddyserver.com/docs/caddyfile/directives/rewrite),
[Caddy route](https://caddyserver.com/docs/caddyfile/directives/route).
The wildcard in `rewrite * /` supports the production Caddy 2.6.2 parser.
`no-store` on the alias response limits persistent browser/proxy redirect
caching during rollout/rollback. Existing client caches are not inspected.

Executed: 41 actual local native-Caddy GET/HEAD assertions, including baseline
502 reproduction, aliases/query/HEAD, negative boundaries, root/privacy/assets,
and preview isolation. Actual owned Chrome renders the site at desktop 1440
and mobile 390, follows `/home/` to `/` with query, and opens `/` directly and
privacy separately. Screenshots were visually inspected. No real POST, form
action, Google/Telegram request or external forwarding. These are implementer
checks; canonical independent QA and owner review remain pending.

All 46 public + 11 private CODE files match the previous release manifest
byte-for-byte (payload `0d6930a606c088d67c955b78aaf11a0fcb1b1b1305d7e0a37559d11a416289c4`).
No private runtime state was read. Production candidate adapts with native
2.6.2. Removing just the added handler makes its adapted config equal to the
baseline, normalizing only generated group IDs and local config hide paths.
This is NOT a live config validation or live activation receipt.

## Preview and reproduction

Kept running: <http://127.0.0.1:8071/home?x=1&x=2&a=%2F>;
<http://127.0.0.1:8071/> opens the actual landing, not an owner wrapper.

External evidence/tool/runtime directory:
`/Users/a1/.codex/visualizations/2026/10/22/01a164af-6631-7ff3-b597-293dcee70c89/qs-home-alias-20261130-v1`.
Its `freeze.json` / `READY_FOR_QA.md` bind exact candidate commit, configuration
and screenshots. Source files and prior signed release artifacts are retained.

Official `caddy_2.6.2_mac_arm64.tar.gz` is retained under `tools/`, verified
against the release's SHA512 checksum file before binary execution. This is
an isolated local tool, not a global installation. Initial preview startup
failed because 2.6.2 rejects `persist_config`; the unsupported LOCAL option
was removed, with failure logs retained. Autosave and data are confined to
the new per-preview XDG directories. No server or other preview was changed.

Run from this directory with the retained verified tool (choose a free port):

```sh
python3 render.py --check
python3 preview.py --caddy /absolute/path/to/tools/caddy --runtime /absolute/path/outside-source/runtime --port 8071
```

For a baseline on a different free port, add `--baseline`. With both running:

```sh
python3 check.py --candidate-port 8071 --baseline-port 8072 --output /absolute/path/local-http.json
node browser.mjs /absolute/path/existing-evidence-directory
```

Preview is bound only to loopback HTTP with admin and automatic HTTPS off.
Its generated overlay disables GA4; CSP blocks connections/frames/form actions;
API routes and all non-GET/HEAD requests are locally denied. Browser checks
add a pre-network loopback GET/HEAD-only intercept. The overlay, CSP and denials
are preview safeguards, NOT proposed production configuration or shipped bytes.
Maps/provider behavior and working submissions are deliberately unavailable.

## Proposed activation and rollback — NOT EXECUTED

This task authorizes only local preparation, and no push/merge/deploy or remote
write occurred. Owner must review this exact candidate and authorize production
config activation; coordinator then routes independent QA and the guarded
specialist execution. No site redeploy is required for this rule.

1. Under that future exact authority, check current complete config/release and
   selected QS block against the retained baseline. Stop on conflicting drift.
2. Make a protected exact backup of the actual complete config. Insert ONLY
   `production.diff`'s eight lines in the QS block; preserve every other site,
   existing TLS/ACME setup, `www`, API handlers, and deployment symlink.
   `candidate-QS.Caddyfile` is a QS SLICE, never a replacement for the complete
   shared-server Caddyfile.
3. Validate the complete staged config with installed production Caddy. If
   valid, apply through the existing reviewed graceful reload procedure once,
   without service restart, site release, DNS, grants or secret changes.
4. Reconcile reload readback; check normal-TLS GET/HEAD for both aliases/query,
   `/`, `/privacy.html`, temporary host and existing `www` behavior. Readonly
   health/status as authorized; zero real submissions/analytics events.
5. On regression, restore the exact protected prior config only if it is still
   the applicable pre-change version; otherwise remove only this handler from
   the newly reconciled current config. Validate, graceful reload, and read back.
   Never overwrite concurrent unrelated edits. Site version/state stay intact.

Residual: public `/home` is still 502 because nothing has been activated.
Independent QA acceptance, owner approval of this candidate, fresh live config
drift check, authorized reload and its readback are not yet performed.
