# READY_FOR_QA — LOCAL CI metadata fixture correction

Assignment qs-ci-metadata-fixtures-for-8b1afd60-20261130-v1; handoff evt-owner-a7f96f6a733917aea1dac4ed; executor qs-web-developer. Isolated branch codex/qs-ci-metadata-fixtures-20261130-v1 from approved8b1afd60eb6f2f439dccd7c89b81c148d4ab9c09. Source /Users/a1/.codex/visualizations/2026/10/05/01a10ca1-a557-7931-b5a2-2e6decdd2cb0/qs-ci-metadata-fixtures-20261130-v1/worktree. Exact final commit/tree/archive/manifest and repeatable full exact-HEAD command results in external freeze.json/READY_FOR_QA.md; tracked packet avoids self-reference.

## Reproduced cause and changes

Existing deployment specialist logs CI46462547727 and46462656066 each show79tests/39ERROR+1FAIL. Their exact local paths/hashes in external evidence/existing-ci-failures.json. No public/GitHub resource accessed here. Local baseline same79tests/39ERROR+1FAIL on Python3.12.5 reproduced before changes (evidence/baseline-tests.log).

Shared release fixture lacked release/site-settings.json and generated homepage/privacy/robots/sitemap/config. Temporary real-Git CLI fixture copied build.py/release_lib.py but not its new site_metadata.py dependency. Validation correctly rejected incomplete artificial repositories. Product/receiver validation is not bypassed.

Only tests/release_fixture.py, tests/test_release.py, tests/test_build_cli.py and tests/test_readback.py change executable source. New helper creates a real minimal HTML source, valid disabled draft settings and real generator outputs plus complete sorted public allowlist. Non-generated asset.txt allows separate source-symlink/credential/HEAD checks to reach intended guards after metadata validation. CLI copies actual site_metadata dependency into its owned temp repo, tracks config/outputs as normal source. Host bootstrap copies exact fixture public bytes. Readback mocks now serve exact per-path bodies/MIME for every member; successful DNS-retry test checks exact path sequence with one duplicate first request, preserving two status-only SSH calls and prior exhausted-retry count.

All79original test names retained and PASS; no skips/removals, weakened guards or mocked-out build logic. CLI failure assertions now require intended source_root_symlink/source_symlink/source_not_HEAD_allowlist/source_bytes_not_HEAD. Two new tests reject missing settings/metadata drift before artifact creation and hidden non-HEAD site-settings despite clean Git status. Existing source symlink/token/allowlist/tar tamper/private state/trust/ordering/unknown no-retry/rollback/HEAD protections remain exercised. Evidence/test-preservation.json binds names/counts.

## Repeatable local CI

Use Python3.12 as workflow config specifies; author host is macOS Python3.12.5, not an Ubuntu runner. No workflow change. From exact clean HEAD, commands in .github/workflows/ci.yml:

```sh
python automation/check_source.py
node --check site/script.js
node --check site/forms.js
python -B -m unittest discover -s tests -v
# working-directory app/backend
python -B -m unittest discover -s . -p 'test_*.py' -v
# back at repository root, SOURCE_SHA=$(git rev-parse HEAD)
python automation/build.py --source-sha "$SOURCE_SHA" --output out/artifact
```

Additional retained author suites (actual existing paths, no automation/tests folder):

```sh
python -B -m unittest discover -s automation -p 'test_*.py' -v
node automation/test_measurement.cjs
node automation/test_measurement_browser.cjs
```

External run-ci.py runs each command with recorded argv/cwd/exit/output hash/Python/node/git identity/source SHA; no package install, remote checkout/action upload, SSH or provider call. Exact counts/results in ci-results.json/logs. Remote Actions rerun is the deployment specialist's later scope; local PASS does not claim remote CI success. Source clean before/after; full artifact build in configured out/artifact, external immutable copy after verification.

## Approved payload identity and scope

Approved8069 source8b1afd60, payload77b8964aa958cc38018e5f7b89fa760b6128e58d1efd06d2d57fcaecc8e50fd6. Owner approval file /Users/a1/Desktop/JobBrain/QS Project/QS/operations/deployment/releases/approved-consent-8069-20261130-v1/owner-preview.json. All57public/private payloads/46public/11backend-private, generated HTML/CSS/JS/SEO/config/media, release settings/allowlist and runtime automation/workflows remain exact. Freeze checks each member/path/size/hash against approved manifest, Git blobs and approval public rows; owner preview has its already documented config-only loopback derivative, not a new production config. The exact same website config remains distributed in production payload. New manifest source_sha changes archive/manifest digest; payload list/digest is unchanged. No redesign/new tracking/product fix/CI policy or receiver semantic change.

Existing8069/PID72052,8068 and older previews/archives/tabs retained. No new server needed. Local read-only HTTP comparison of approved preview /release/* allowed; no forms/Google/public website. Source writer stops after full exact freeze. Independent canonical qs-quality-reviewer (thread01a10ca1-abff-74b1-9c13-15bc6634663f) receives this exact local build via coordinator; fixture/source/payload regression review pending. Prior owner approval applies to unchanged shipped bytes, no new visual approval inferred for altered product because none altered. Deployment specialist owns PR13 updates/CI/release; this writer performs none.

No push/PR/merge/deploy, public website/GitHub/Google/Telegram/account/billing/settings/SSH/real forms or external messages. Local mocks/temp fixtures only; local CRM required, service notifications disabled.
