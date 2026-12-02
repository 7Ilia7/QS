import copy,json,tempfile,unittest
from pathlib import Path
from site_metadata import validate,check,outputs,ROOT

class MetadataTests(unittest.TestCase):
    def setUp(self):self.c=json.loads((ROOT/'release/site-settings.json').read_text())
    def test_current_permanent_candidate(self):
        check();out=outputs()
        for name in ['site/index.html','site/privacy.html']:
            self.assertIn('content="index, follow"',out[name]);self.assertIn('https://qshair.com.ua/',out[name]);self.assertNotIn('.sslip.io',out[name])
        self.assertIn('Allow: /',out['site/robots.txt']);self.assertNotIn('Disallow:',out['site/robots.txt'])
        self.assertIn('Sitemap: https://qshair.com.ua/sitemap.xml',out['site/robots.txt'])
        import xml.etree.ElementTree as ET
        urls=ET.fromstring(out['site/sitemap.xml']).findall('{*}url/{*}loc')
        self.assertEqual([u.text for u in urls],['https://qshair.com.ua/'])
        self.assertTrue(self.c['measurement']['enabled']);self.assertEqual(self.c['measurement']['ga4_id'],'G-5CKN1NH49Q');self.assertTrue(self.c['indexing_enabled'])
    def test_closed_production_and_draft_still_reject_indexing(self):
        configs=[self.c|{'indexing_enabled':False}, self.c|{'mode':'draft','canonical_origin':'https://fixture.invalid','domain_ownership_verified':False,'indexing_enabled':False,'measurement':{'enabled':False,'ga4_id':None,'enhanced_measurement_disabled':False,'ads_import_approved':False}}]
        for c in configs:
            with self.subTest(mode=c['mode']),tempfile.TemporaryDirectory() as d:
                root=Path(d);(root/'release').mkdir();(root/'site').mkdir();(root/'release/site-settings.json').write_text(json.dumps(c))
                for name in ['index.html','privacy.html']:(root/'site'/name).write_text((ROOT/'site'/name).read_text())
                out=outputs(root)
                for name in ['site/index.html','site/privacy.html']:self.assertIn('noindex, nofollow, noarchive',out[name])
                self.assertIn('Disallow: /',out['site/robots.txt']);self.assertNotIn('<loc>',out['site/sitemap.xml'])
                if c['mode']=='draft':
                    with self.assertRaises(ValueError):validate(c|{'indexing_enabled':True})
    def test_independent_indexing_and_measurement(self):
        c=copy.deepcopy(self.c);c['indexing_enabled']=True;c['measurement']['enabled']=False
        self.assertEqual(validate(c),'https://qshair.com.ua')
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'release').mkdir();(root/'site').mkdir();(root/'release/site-settings.json').write_text(json.dumps(c))
            for name in ['index.html','privacy.html']:(root/'site'/name).write_text((ROOT/'site'/name).read_text())
            out=outputs(root);self.assertIn('Allow: /',out['site/robots.txt']);self.assertIn('<loc>https://qshair.com.ua/</loc>',out['site/sitemap.xml']);self.assertNotIn('noindex',out['site/index.html'])
            for name,content in out.items():(root/name).write_text(content)
            check(root);(root/'site/robots.txt').write_text('drift')
            with self.assertRaises(ValueError):check(root)
    def test_invalid_config(self):
        for changes in [{'canonical_origin':'http://qshair.com.ua'},{'canonical_origin':'https://qshair.com.ua/path'},{'canonical_origin':'https://u:p@qshair.com.ua'},{'domain_ownership_verified':False},{'indexing_enabled':'yes'},{'mode':'local_preview'}]:
            with self.subTest(changes=changes),self.assertRaises((ValueError,TypeError)):validate(self.c|changes)
        c=copy.deepcopy(self.c);c['measurement']['enhanced_measurement_disabled']=False
        with self.assertRaises(ValueError):validate(c)
        c=copy.deepcopy(self.c);c['measurement']['ga4_id']=None
        with self.assertRaises(ValueError):validate(c)
if __name__=='__main__':unittest.main()
