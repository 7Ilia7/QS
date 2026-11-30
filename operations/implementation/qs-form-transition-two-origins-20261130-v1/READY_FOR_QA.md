# READY_FOR_QA — two official origins, LOCAL only

- Assignment qs-form-transition-two-origins-local-20261130-v1; handoff
  evt-owner-f4b4063997a0ef2bad276b7d,parent evt-owner-6146fa1c46a5e106163b18c7;
  executor qs-backend-developer /01a10ca1-b2f0-7501-88ce-d633f3774485.
- Exact commit/source/archive/payload,evidence hashes and owned preview identities:
  /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-b2f0-7501-88ce-d633f3774485/qs-form-transition-two-origins-local-20261130-v1/freeze.json
  generated AFTER localcommit and fullallowlist build. Adjacent build-combined/
  contains release.json,SHA256SUMS,website.tar. No invented SHA in advance.
- Branch codex/qs-form-two-origins-20261130; owned siblingworktree, exact base
 102e466e2113ff3a60f75ddd9f50c6f997dc1a4d (published741tree), not unrelated SEO/Ads
  branch. Canonicaldirty and all other previews preserved. Expected53product files
 42public/11private; public/assets/site/CI/automation/allowlist unchanged.
- Accepted behavior: mandatorylegacy QS_ORIGIN, optional QS_ADDITIONAL_ORIGIN.
  Only exact oldhttps://quality-service-hair.165-245-223-138.sslip.io +new
  https://qshair.com.ua when explicitly configured;www onlyredirect,never allowed.
  No normalization,wildcards,subdomains,HTTP,explicit443,trailing slash. Missing
  POST Origin/untrustedOrigin403. GET capabilities/status with absentOrigin stays
  compatible; presentOrigin strict. No new CORS/OPTIONS,header or CSP changes.
- Unchanged form payload/estimate/prices/idempotency/privacy/receipt/TTL/deadline/
  rate/crash/failure semantics. Same UUID across hosts replays one shared state;
  changedcontext409. Unknown remains locked and does not resend on another host.
- Changes: app/backend/server.py +appREADME/Readmde,tests/test_two_origins.py,
  localpreview/browsercheck and this operationalhandoff. All public bytes must
  match exact102Gitblobs; freeze includes53file build and baseline comparison.
- Owned review URLs,one PID54710:
  http://127.0.0.1:55041/__local_demo (simulated oldorigin),
  http://127.0.0.1:55042/__local_demo (simulated neworigin).
  Start from worktree: python3 -B operations/implementation/qs-form-transition-two-origins-20261130-v1/preview.py --old-port 55041 --new-port 55042
  Stop ONLY ownedpreview: kill54710. Leave running forowner; no userbrowser/tab changes.
- Runtime uses actual modified strict App/sharedtemporary ledger/mock sender.
  Preview-only adapter translates ONLY its ownlocalhost Origin into the labelled
  officialOrigin; these are not actual HTTPS/DNS/TLS tests and localhost is NOT
  added to productionallowlist. Two ports sharestate/rate limits. Explicitbanner
  states no actual delivery,success is onlylocalmock. No credentials read or
  production transport instantiated; outgoing socket connections blocked. No
  external forward,directoryindex/privatebackend/ledger/APIadmin route or PIIlogs.
  CSP blocks browser externalresources (Google map intentionally unavailable).
- Author validation:79repository/source/release unit tests,including9neworigin
  groups,0failed/skipped;32existingbackend tests,0failed/skipped. ExistingCI source
  audit42assets,script/formsJSsyntax,gitdiff checksPASS. Raw source-tests.txt,
  backend-tests.txt,two-origin-tests.txt are adjacent external evidence,not old
  app/test-results.txt. Fullbuild is required aftercommit,see freeze result.
- REALLOCALHTTP in9newgroups:bothofficialheaders GETcapabilities/POST/status,
  negative/missingOrigin403,no-CORS/no-store;bothmessage types,legacysingle mode,
  configretirement/rollback,invalidstartup beforesecrets/state,sharedfingerprint,
  cross-hostunknown no resend. Injected sender only,never actual BotAPI.
- REALLOCALBROWSER/MOCKNOTIFICATION:1440x1000 oldsimulation +390x844newsimulation,
  actual calculator-to-callback,capabilities,consent,estimatepayload,matchedopaque
  result andUIstatus; screenshots viewed byauthor. BothPASS,0externalforward,
 0real submissions. Repeated once for screenshot framing;4mockcallback requests
  total,all newowned UUIDs. This is not destination delivery/independent acceptance.
- Reproduce source checks:python3 -B -m unittest discover -s tests -v;
  backendexpectedcwd app/backend:python3 -B -m unittest discover -s . -p 'test_*.py' -v.
  Browsercheck.mjs uses explicit installedPlaywright/Chrome paths,owned headless
  contexts and localports only; no browserinstall or userprofile access.
- Suggested independentQA:verify exactfreeze/newclone/build identities and public
  equality; strictpositive/negative HTTPmatrix,legacyconfig,retirement/revert,
  missingOrigin denial,sharedUUID acrossorigins (NEWmockIDs only),estimateconflict,
  unknown/restart,UIcallbackdesktop/mobile using clearlylabelled mockpreview.
  Owner can enter onlysyntheticfixture+380000000001/LOCAL MOCK ONLY and clicksubmit
  inLOCALDEMO; do not call real phone or launch externalmessaging/maps.
- Future activation/rollback exactconditions:activation-and-rollback.md. Requires
  approvednewcode,validHTTPS/routing forbothhosts,existingunit/envsourceorder,
  dedicatedorigin-only override loadedlast,forms-only restart preservingstate;
  oldOrigin retired by QS_ORIGIN=new +UNSETextra,with explicitrollback. Noneexecuted.
- Allowed now:localmock previews and newsynthetic teststate,read-onlysource/hash,
  independentlocalUI/HTTP once separately handedoff. No real submissions or
  externalservice messages (quota0/0),no oldspentUUIDs,SSH/production/secrets,
  push/PR/merge/AUTOdispatch/server/DNS/Google/account/workflow/policy edits.
- Service-notification report_policy for this handoff verified mode=disabled,
  reason Local CRM only,policyDigest8dd7e358a6fae4324042b971b0c80bc575d3c58725424d470d98a9bca933d507.
  Terminal/CRM are separate from customerdelivery; no Telegramreport required.
- Canonical independentQA qs-quality-reviewer /qs-quality-review/
 01a10ca1-abff-74b1-9c13-15bc6634663f: actualnewhandoff/delivery/acceptancePENDING
  coordinator. Owner visualapproval of these bytes PENDING; prior741approval
  approves baseline only. Localpasses are not productionreadiness or permission.
- Writer freezes beforeterminal/release; runtimepreview retained but servedsource
  cannotchange duringreview. Anyfix needs newcommit/build/freeze +affectedretest.

| Scenario / evidence tier | Expected / actual | Status / limitation |
|---|---|---|
| Legacyconfig,UNIT+LOCALHTTPmock |Old only allowed,extra absent;localhost tests preserved |PASS |
| Exactpair,LOCALHTTPmock |BothGET/POST/status accept,opaque/no-store/no-CORS |PASS;not liveTLS |
| Untrusted/www/missingOrigin |403 before sender/state reservation |PASS |
| Cross-hostUUID/estimate/unknown |One result,changedcontext409,no blindretry |PASS;ownedtempstate |
| Startup invalidextra/initutility |Invalidconfig beforestate/secrets;no-origin init stillworks |PASS |
| Existing32backend +source79 |Same form/release contracts |PASS;finite mocks |
| Two browser scenarios |ActualUI/handler through labelledlocaladapter |PASS;no actualdelivery |
| IndependentQA /ownerreview /serveractivation |Separateexactscope |PENDING /NOTRUN |
