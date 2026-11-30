# Two-origin form configuration — FUTURE operator procedure, not executed

Source owner handoff evt-owner-f4b4063997a0ef2bad276b7d; local-only child of
evt-owner-6146fa1c46a5e106163b18c7. This document grants no server/SSH/secret,
restart/release/DNS authority. Owner must first view and approve this exact local
candidate; independent QA, relevant CI and existing protected merge/AUTO follow
the repository workflow under separately assigned release scope.

## Exact configuration

Single-origin default is unchanged: required QS_ORIGIN, absent
QS_ADDITIONAL_ORIGIN. Existing call sites/HTTP local test mode remain compatible.
No frontend change or cross-origin fetch is required: each page uses its own
same-origin /api/forms paths. Adding a server origin does NOT enable CORS.

Transition values, once approved and installed with this code:

```text
QS_ORIGIN=https://quality-service-hair.165-245-223-138.sslip.io
QS_ADDITIONAL_ORIGIN=https://qshair.com.ua
```

Only these two distinct exact HTTPS strings may form the configured pair.
No comma list, JSON array, wildcard, suffix match, case folding, trailing slash,
path/query, explicit:443, HTTP, subdomain or www alias. Empty extra value is an
error; UNSET the variable for single-origin mode. Bad transition config fails
startup before credential access or ledger opening; never silently ignored.
QS_ORIGIN remains the primary value exposed as App.origin to existing callers.
The optional keyword additional_origin is appended to App's signature, preserving
all existing positional arguments.

GET capabilities/status with absent Origin still works for same-origin browser
GETs and existing server probes. Present Origin must exactly match one configured
member. POST must carry matching Origin; missing/empty/null/untrusted stays403.
OPTIONS/preflight/CORS have not been added. API no-store,privacy,body/size/rate/
deadline/retry/ledger/idempotency contracts unchanged. One shared ledger and limits
serve both hosts; same UUID/body on the other host replays the same result, while
changed estimate/payload conflicts. Origin is not part of the payload fingerprint.
No resetting state,copying credentials,reading old UUIDs or duplicate sends.

## Conditions before future activation

1. Bind exact approved commit/archive/payload from freeze.json and independent
   combined QA; deploy reviewed code using existing release mechanism. Old code
   ignores unknown env names, so setting the extra variable before code installation
   is NOT proof of compatibility. No deployment action has occurred here.
2. Separately authorized operator verifies actual unit/entrypoint/current code,
   environment source ORDER and absence of conflicting public origin settings
   using safe metadata; do not print/read/copy protected token/env contents. No
   assumption that a local code build changed currently running service.
3. Both HTTPS hosts must route the same reviewed public source and the SAME
   isolated loopback handler and technical ledger. Preserve the existing trusted
   client-IP overwrite,CSP,body cap/timeouts/no-cache/log privacy and private-path
   isolation. Expose exact GET /api/forms/capabilities,status and POST /api/forms.
   www.qshair.com.ua is an HTTPS redirect to apex, NEVER an API third origin.
   A page left at www due to misrouting is expected to fail, not be whitelisted.
4. Verify both DNS/TLS/route host identities under the separate authorized HTTPS
   work; this child did not access either live website. This code supplies no TLS,
   certificate,domain,redirect,public pre-Host deadline or shared Caddy modification.
5. Proposed nonsecret override can be a dedicated root-owned0600 file
   /etc/qs-forms/origins-transition.env containing ONLY the two lines above, loaded
   LAST after the existing protected EnvironmentFile by a scoped qs-forms.service
   drop-in. This file/drop-in does not exist by action of this child. Exact current
   unit name/loading mechanism and precedence must be verified by operator; never
   overwrite or dump the existing telegram.env. If the installed supervisor differs,
   record the exact equivalent before effects, no silent installation/permissions.
6. Review restart/rollback plan and admission pause. Apply approved origin-only
   override,validate effective public configuration without secrets,then restart
   ONLY the forms service if required. Pending in-flight outcomes remain unknown
   across stop/restart; preserve latest ledger/HMAC/receipt and do not auto-retry.
   No new users/ports/units/global policies/unrelated service restarts.
7. Read back active code and GET behavior on both hosts plus negative Origin,
   capabilities/private-path/privacy checks under authorized QA. Local mocks do
   not prove real Telegram delivery. Any real submissions require a separate exact
   quota/new synthetic identities; this child consumes ZERO live quota.

## Config-only retirement and rollback

- To retire old Origin acceptance AFTER owner-confirmed new-host launch:
  keep same reviewed code, set QS_ORIGIN=https://qshair.com.ua in the final
  origin-only config and UNSET QS_ADDITIONAL_ORIGIN. A reviewed retirement drop-in
  may use systemd UnsetEnvironment=QS_ADDITIONAL_ORIGIN to guarantee removal from
  earlier env sources. Do not use empty value. Restart only the form handler via
  approved procedure. New Origin accepts,old Origin403; GET without Origin remains
  valid. Removal/redirect of the old public host/DNS is a separate owner decision,
  not an automatic consequence of this config change.
- To roll back retirement: restore the exact two lines above and remove ONLY
  the retirement UnsetEnvironment override that would suppress the extra key;
  reload approved supervisor metadata/restart forms only, preserve shared state.
- To roll back initial transition to old-only: remove ONLY the introduced
  origin-only override/drop-in (or explicitly QS_ORIGIN=old and unset extra),
  verify effective original origin-only configuration and restart forms safely.
  New-host submissions then intentionally fail403; coordinate public new-host
  availability so users never receive a false success. No secret-file rollback.
- If rolling CODE back to102e466e, return to old-only configuration FIRST or as
  an approved coordinated transaction: old code accepts only QS_ORIGIN and cannot
  provide simultaneous two-host acceptance. Keep all newest technical state,
  never restore an older ledger/credential backup. Rollback routes,source and
  origin override consistently under separate release authority.

No command in this document has been run on a server. No secret values are needed
for reviewing the config contract. Production activation remains PENDING.
