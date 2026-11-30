#!/usr/bin/env python3
"""Loopback-only native Caddy preview. Never starts production proxy or TLS."""
import argparse
import json
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--caddy', required=True, type=Path)
    ap.add_argument('--runtime', required=True, type=Path)
    ap.add_argument('--port', type=int, default=8071)
    ap.add_argument('--baseline', action='store_true')
    ap.add_argument('--prepare-only', action='store_true')
    args = ap.parse_args()
    if not 1024 <= args.port <= 65535:
        ap.error('Unprivileged port required')
    runtime = args.runtime.resolve()
    if runtime == ROOT or ROOT in runtime.parents:
        ap.error('Runtime must be outside the source tree')
    runtime.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    for name, child in [('XDG_CONFIG_HOME', 'config'), ('XDG_DATA_HOME', 'data'), ('TMPDIR', 'tmp')]:
        (runtime / child).mkdir(exist_ok=True)
        env[name] = str(runtime / child)
    overlay = runtime / 'overlay'
    overlay.mkdir(exist_ok=True)
    config = {'schema': 2, 'mode': 'local_preview', 'origin': f'http://127.0.0.1:{args.port}',
              'preview': True, 'measurement': {'enabled': False, 'ga4_id': None,
              'enhanced_measurement_disabled': True, 'ads_import_approved': False}}
    (overlay / 'site-config.js').write_text('window.QS_SITE_CONFIG = ' + json.dumps(config) + ';\n')
    fragment = '' if args.baseline else f'    import "{HERE / "home-alias.Caddyfile"}"\n'
    text = '''{
    admin off
    auto_https off
}
http://127.0.0.1:PORT {
    bind 127.0.0.1
    header {
        X-QS-Preview "local-only-no-analytics-no-forms"
        Cache-Control "no-store"
        Content-Security-Policy "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'none'; frame-src 'none'; form-action 'none'; base-uri 'self'; object-src 'none'"
    }
    @unsafe not method GET HEAD
    handle @unsafe {
        respond "Local preview: writes disabled" 403
    }
FRAGMENT    @preview_config path /site-config.js
    handle @preview_config {
        root * "OVERLAY"
        file_server
    }
    handle /api/* {
        respond "Local preview: API disabled" 403
    }
    handle {
        root * "SITE"
        file_server
    }
    log {
        output discard
    }
    handle_errors {
        header Content-Type application/json
        header Cache-Control no-store
        respond "{\\"error\\":\\"proxy_unavailable\\",\\"retry_safe\\":false}" 502
    }
}
'''.replace('PORT', str(args.port)).replace('FRAGMENT', fragment).replace('OVERLAY', str(overlay)).replace('SITE', str(ROOT / 'site'))
    conf = runtime / 'Caddyfile'
    conf.write_text(text)
    caddy = str(args.caddy.resolve())
    adapted = subprocess.run([caddy, 'adapt', '--config', str(conf), '--adapter', 'caddyfile'],
                             env=env, capture_output=True, text=True)
    (runtime / 'adapted.json').write_text(adapted.stdout)
    (runtime / 'adapt.stderr').write_text(adapted.stderr)
    adapted.check_returncode()
    validated = subprocess.run([caddy, 'validate', '--config', str(conf), '--adapter', 'caddyfile'],
                              env=env, capture_output=True, text=True)
    (runtime / 'validate.stdout').write_text(validated.stdout)
    (runtime / 'validate.stderr').write_text(validated.stderr)
    validated.check_returncode()
    if not args.prepare_only:
        os.execve(caddy, [caddy, 'run', '--config', str(conf), '--adapter', 'caddyfile'], env)


if __name__ == '__main__':
    main()
