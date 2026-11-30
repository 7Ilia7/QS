#!/usr/bin/env python3
"""Read-only HTTP checks of two already-running loopback Caddy instances."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', required=True, type=Path)
    ap.add_argument('--candidate-port', type=int, default=8071)
    ap.add_argument('--baseline-port', type=int, default=8072)
    args = ap.parse_args()
    rows = []

    def request(port, path, expected, location=None, head=False):
        with tempfile.TemporaryDirectory() as tmp:
            body, headers = Path(tmp) / 'body', Path(tmp) / 'headers'
            cmd = ['/usr/bin/curl', '--noproxy', '*', '--path-as-is', '-sS', '--max-time', '8',
                   '-D', str(headers), '-o', str(body), '-w', '%{http_code}',
                   *(['--head'] if head else []), f'http://127.0.0.1:{port}{path}']
            r = subprocess.run(cmd, capture_output=True, text=True, check=True)
            h = dict(x.split(': ', 1) for x in headers.read_text().splitlines() if ': ' in x)
            data = body.read_bytes()
            row = {'port': port, 'path': path, 'method': 'HEAD' if head else 'GET',
                   'HTTP': int(r.stdout), 'location': h.get('Location'),
                   'cache_control': h.get('Cache-Control'), 'bytes': len(data),
                   'sha256': hashlib.sha256(data).hexdigest(), 'followed': False,
                   'PASS': int(r.stdout) == expected and h.get('Location') == location}
            if expected == 308:
                row['PASS'] &= h.get('Cache-Control') == 'no-store'
            rows.append(row)
            args.output.write_text(json.dumps({'checks': rows}, indent=2) + '\n')
            assert row['PASS'], row
            return data

    cp, bp = args.candidate_port, args.baseline_port
    for path in ['/home', '/home/', '/home?a=%2F&x=1&x=2']:
        request(bp, path, 502)
    for path in ['/home', '/home/']:
        for query in ['', '?x=1&x=2&a=%2F', '?empty=&flag&plus=a+b&encoded=%26%3D', '?q=%D0%9A%D0%B8%D1%97%D0%B2']:
            for head in [False, True]:
                request(cp, path + query, 308, '/' + query, head)
    for path in ['/homepage', '/home/child', '/HOME', '/Home/', '/not-a-route']:
        request(bp, path, 502)
        request(cp, path, 502)
    for path in ['/', '/index.html', '/privacy.html', '/measurement.js', '/styles.css']:
        assert request(cp, path, 200) == request(bp, path, 200), path
    request(cp, '/api/forms/capabilities', 403)
    cfg = request(cp, '/site-config.js', 200).decode()
    assert '"enabled": false' in cfg and '"ga4_id": null' in cfg
    result = {'result': 'PASS', 'scope': 'Local native Caddy HTTP only, GET/HEAD, no production writes',
              'checks': rows, 'passed': len(rows), 'real_submissions': 0, 'Google_requests': 0}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'result': 'PASS', 'passed': len(rows)}))


if __name__ == '__main__':
    main()
