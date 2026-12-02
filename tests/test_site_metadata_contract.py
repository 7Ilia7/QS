"""Run metadata policy regressions in the existing required CI test discovery."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'automation'))
from test_site_metadata import MetadataTests
