"""Minimal real source tree for release/CLI tests, with validated SEO outputs."""
import html
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'automation'))
from site_metadata import outputs


def fixture(root, text='baseline', backend='pass\n'):
    for folder in ['site', 'app/backend', 'release']:
        (root / folder).mkdir(parents=True, exist_ok=True)
    settings = {'schema': 2, 'mode': 'draft', 'canonical_origin': 'https://fixture.invalid',
                'domain_ownership_verified': False, 'indexing_enabled': False,
                'measurement': {'enabled': False, 'ga4_id': None,
                                'enhanced_measurement_disabled': False, 'ads_import_approved': False}}
    (root / 'release/site-settings.json').write_text(json.dumps(settings))
    for name, body in [('index.html', text), ('privacy.html', 'Owned fixture privacy')]:
        (root / 'site' / name).write_text('<!doctype html><html lang="uk"><head></head><body>' + html.escape(body) + '</body></html>\n')
    for name, content in outputs(root).items():
        (root / name).write_text(content)
    # Non-generated member lets security tests reach source/credential/provenance
    # guards independently of the preceding metadata-drift validation.
    (root / 'site/asset.txt').write_text('owned fixture static asset\n')
    (root / 'app/backend/server.py').write_text(backend)
    public = sorted(p.relative_to(root / 'site').as_posix() for p in (root / 'site').rglob('*') if p.is_file())
    (root / 'release/allowlist.json').write_text(json.dumps({'schema': 'website.source-allowlist.v1', 'public': public, 'private': ['backend/server.py']}))
