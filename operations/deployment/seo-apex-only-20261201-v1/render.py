"""Generate a QS-only proposal; never read or write installed configuration."""
from pathlib import Path
import argparse,difflib
HERE=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
before=(HERE/'baseline-QS.Caddyfile').read_text()
fragment=(HERE/'temporary-noindex.Caddyfile').read_text()
marker='    @home_alias path_regexp home_alias ^/home/?$\n'
assert before.count(marker)==1
after=before.replace(marker,''.join('    '+x+'\n' for x in fragment.splitlines())+marker,1)
error_marker='    handle_errors {\n'
assert after.count(error_marker)==1
error=(HERE/'temporary-error-noindex.Caddyfile').read_text()
after=after.replace(error_marker,error_marker+''.join('        '+x+'\n' for x in error.splitlines()),1)
diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='baseline-QS.Caddyfile',tofile='candidate-QS.Caddyfile'))
for name,text in [('candidate-QS.Caddyfile',after),('production.diff',diff)]:
    if args.check:assert (HERE/name).read_text()==text,name
    else:(HERE/name).write_text(text)
