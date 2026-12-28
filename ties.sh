set -e
for variant in global size;do
python3 - "$variant" <<'PY'
import sys,json,subprocess
from pathlib import Path
review=json.loads(next(Path('experiments/runs').glob('*/outputs/review.json')).read_bytes())
variant=sys.argv[1]
p=json.load(open('experiments/plans/d256-cal'+variant+'.json'))
ids=review['runs']
for key,idx in [('original','calraw'),('calibrated','cal'+variant)]:
 p['inputs'][key]='experiments/runs/'+ids[idx]+'/outputs'
p.update(question='事后探索校准分箱并列是否解释AP损失',change='保持校准值主排序，仅用原始分数打破并列，不再拟合',metric='后128图 COCO AP 与分箱及原始对比，离散分数数',decision_rule='AP恢复提示排序信息被压平。新的秩分数不能再用来报告校准误差。')
f='experiments/plans/tie-'+variant+('-retry' if variant=='global' else '')+'.json'
open(f,'x').write(json.dumps(p,ensure_ascii=False,indent=2))
subprocess.run(['git','add',f],check=True)
subprocess.run(['git','commit','-m','Freeze exploratory tie control '+variant],check=True)
subprocess.run(['python3','ledger.py','run','--parent','20261228T194730Z-aae40dd0b393' if variant=='global' else ids['cal'+variant],'--plan',f,'--','python3','tie.py'],check=True)
PY
done
