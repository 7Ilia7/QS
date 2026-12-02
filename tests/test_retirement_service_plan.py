from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'operations/deployment/temporary-retirement-20261202-v1'))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app/backend'))
from service_plan import effective_environment,APEX,OLD
from server import configured_origins,App

class RetirementServicePlan(unittest.TestCase):
    def test_override_preserves_unrelated_and_removes_transition_key(self):
        after=effective_environment({'QS_ORIGIN':OLD,'QS_ADDITIONAL_ORIGIN':APEX,'PUBLIC_SENTINEL':'keep'})
        self.assertEqual(after,{'QS_ORIGIN':APEX,'PUBLIC_SENTINEL':'keep'})
        self.assertEqual(configured_origins(after['QS_ORIGIN'],after.get('QS_ADDITIONAL_ORIGIN')),frozenset({APEX}))
        with self.assertRaises(ValueError):configured_origins(APEX,'')

    def test_existing_backend_readonly_origin_gate_without_state_or_provider(self):
        class NoStore:
            def __getattr__(self,key):raise AssertionError('No state access permitted')
        def no_send(_):raise AssertionError('No provider permitted')
        env=effective_environment({'QS_ORIGIN':OLD,'QS_ADDITIONAL_ORIGIN':APEX})
        app=App(NoStore(),no_send,env['QS_ORIGIN'],additional_origin=env.get('QS_ADDITIONAL_ORIGIN'))
        for origin,expected in [(None,200),(APEX,200),(OLD,403),('https://www.qshair.com.ua',403),(APEX+'.evil.invalid',403)]:
            with self.subTest(origin=origin):
                code,result=app.request('GET','/api/forms/capabilities',{} if origin is None else {'Origin':origin})
                self.assertEqual(code,expected)
                self.assertEqual(result,{'estimate':{'version':1}} if expected==200 else {'error':'origin','retry_safe':True})
