"""Pure public-variable model of the proposed systemd final override/unset."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
APEX='https://qshair.com.ua';OLD='https://quality-service-hair.165-245-223-138.sslip.io'
def effective_environment(prior):
    env=dict(prior)
    for line in (HERE/'origin-apex-only.env.example').read_text().splitlines():
        key,value=line.split('=',1);assert key=='QS_ORIGIN' and value==APEX;env[key]=value
    conf=(HERE/'95-temporary-origin-retirement.conf').read_text().splitlines()
    assert conf==['[Service]','EnvironmentFile=/etc/qs-forms/origin-apex-only.env','UnsetEnvironment=QS_ADDITIONAL_ORIGIN']
    # systemd applies UnsetEnvironment as the final step after EnvironmentFiles.
    env.pop('QS_ADDITIONAL_ORIGIN',None)
    return env
