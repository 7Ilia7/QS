"""Retiring the old host cannot reroute trusted production verification."""
from pathlib import Path
import sys,unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'automation'))
import deploy

class RetirementReadback(unittest.TestCase):
    def test_production_contract_is_fixed_apex(self):
        self.assertEqual(deploy.ORIGIN,'https://qshair.com.ua')
        workflow=(Path(__file__).resolve().parents[1]/'.github/workflows/production.yml').read_text()
        self.assertIn('url: https://qshair.com.ua/',workflow)
        self.assertNotIn('url: https://quality-service-hair.',workflow)

    def test_old_and_untrusted_origins_refuse_before_any_GET(self):
        for origin in ['https://quality-service-hair.165-245-223-138.sslip.io','http://qshair.com.ua','https://qshair.com.ua.evil.invalid']:
            with self.subTest(origin=origin),patch.object(deploy,'resource_process') as worker:
                with self.assertRaisesRegex(ValueError,'fixed_origin'):deploy.public_readback({'files':[]},origin=origin)
                worker.assert_not_called()
