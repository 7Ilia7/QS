"""Same safe owner preview transport, using THIS checkout, separate owned port."""
import importlib.util,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('qs_consent_preview',ROOT/'operations/implementation/domain-ga4-preview-20261130-v2/preview.py')
preview=importlib.util.module_from_spec(spec);spec.loader.exec_module(preview)
if __name__=='__main__':
    if '--port' not in sys.argv:sys.argv.extend(['--port','8069'])
    preview.main()
