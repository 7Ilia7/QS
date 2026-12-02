"""New apex-only readback on the exact trusted currently published manifest."""
from pathlib import Path
import datetime,hashlib,json,os,subprocess,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'automation'))
from select_ci import select_metadata,unpack
from deploy import public_readback,ORIGIN
assert ORIGIN=='https://qshair.com.ua'
ap=__import__('argparse').ArgumentParser();ap.add_argument('--evidence',type=Path,required=True);a=ap.parse_args();E=a.evidence;E.mkdir(parents=True,exist_ok=True)
out=E/'phase1-public-readback.json';assert not out.exists(),'Read retained result before repeating HTTP'
sha='fe71af43e7e410bb2ff12e5c0e9d515d9877e142'
def api(path):return json.loads(subprocess.check_output(['gh','api','repos/7Ilia7/QS/'+path],text=True,timeout=30))
main=api('git/ref/heads/main');assert main['object']['sha']==sha
run=api('actions/runs/46841078095');artifacts=api('actions/runs/46841078095/artifacts')
chosen=select_metadata(run,artifacts['artifacts'],'7Ilia7/QS',sha)
assert chosen['id']==15584571640 and chosen['digest']=='sha256:f75a47dbdd9dbae15fa812bfa56af222e2c68602a6ab66a8b0ae778d7130ce6a'
archive=Path('/Users/a1/Desktop/JobBrain/QS Project/QS/operations/deployment/releases/approved-seo-apex-only-20261202-v1/main-CI-artifact.zip')
assert 'sha256:'+hashlib.sha256(archive.read_bytes()).hexdigest()==chosen['digest']
m=unpack(archive,E/'trusted-current',chosen,sha)
assert m['payload_digest']=='51e15d50f17b358845dbb0cb4bae29b26242033393bf3641d13c2da05b00b918'
(E/'phase1-provenance.json').write_text(json.dumps({'main':main,'run_id':run['id'],'run_number':run['run_number'],'artifact':chosen,'manifest':m,'archive_reused_and_rehashed':str(archive)},indent=2)+'\n')
# This Mac's Python default CA file is absent. Reuse its existing public Mozilla
# CA bundle only for this process/GET-only children; never weaken TLS or install trust.
import certifi,ssl
bundle=Path(certifi.where());assert bundle.is_file();os.environ['SSL_CERT_FILE']=str(bundle)
for name in ['HTTP_PROXY','HTTPS_PROXY','ALL_PROXY','http_proxy','https_proxy','all_proxy']:os.environ.pop(name,None)
ctx=ssl.create_default_context();assert ctx.verify_mode==ssl.CERT_REQUIRED and ctx.check_hostname
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
try:
    rows=public_readback(m)
    assert len(rows)==46 and all(r['status']==200 for r in rows)
    result={'result':'PASS','started_at':started,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha':sha,'payload':m['payload_digest'],'origin':ORIGIN,'files':rows,'public_members':46,'GET_attempts':sum(x['GET_attempts'] for x in rows),'CA_bundle':str(bundle),'CA_bundle_sha256':hashlib.sha256(bundle.read_bytes()).hexdigest(),'TLS':'normal CA chain + hostname, no bypass','SSH_or_deploy_or_POSTs':0,'server_source_limit':'Current Git main + trusted last installed receipt + fresh46public hashes; no new private server interrogation'}
except Exception as error:
    out.write_text(json.dumps({'result':'FAIL','origin':ORIGIN,'error_type':type(error).__name__,'message':str(error),'mutations':0},indent=2)+'\n');raise
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'result':'PASS','public_members':46,'GET_attempts':result['GET_attempts'],'origin':ORIGIN,'source_sha':sha}))
