#!/usr/bin/env python3
"""Render only the new QS slice; never reads/writes the live Caddyfile."""
from pathlib import Path
import argparse
import difflib

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    before = (HERE / 'baseline-QS.Caddyfile').read_text()
    fragment = (HERE / 'home-alias.Caddyfile').read_text()
    marker = '    @forms path /api/forms /api/forms/status /api/forms/capabilities\n'
    assert before.count(marker) == 1
    assert before.startswith('qshair.com.ua, quality-service-hair.165-245-223-138.sslip.io {\n')
    after = before.replace(marker, ''.join('    ' + x + '\n' for x in fragment.splitlines()) + marker, 1)
    patch = ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                       fromfile='baseline-QS.Caddyfile', tofile='candidate-QS.Caddyfile'))
    for name, text in [('candidate-QS.Caddyfile', after), ('production.diff', patch)]:
        path = HERE / name
        if args.check:
            assert path.read_text() == text, f'Generated file drift: {name}'
        else:
            path.write_text(text)


if __name__ == '__main__':
    main()
