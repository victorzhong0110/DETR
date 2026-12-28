import json,sys,subprocess
from pathlib import Path
name,mode,parent,question,change,metric,rule,*files=sys.argv[1:]
path=Path('experiments/plans')/(name+'.json')
p=dict(kind='engineering' if mode in ['select','acquire','check'] else 'research',question=question,baseline='DETR-R50 e632da11 非 DC5、FP32、100 查询，或指定原表未加组件行',change=change,metric=metric,seed=(int(mode[12:]) if mode.startswith('replayrandom') else 42),dataset='COCO 2017 val bbox 或指定文献原表，详见输入角色',split='SHA256 detr-v1|42|图号，按序前8/后248，校准128+128。文献按表内条件配对。',decision_rule=rule,stop_rule='一次指定配置，输入异常或非有限立即停。仅开发筛查，不因方向改阈值，不训练。',inputs=dict(f.split('=',1) for f in files),external_weights=True,protocol='docs/DETR-low-cost-experiments.md',sources=['https://huggingface.co/datasets/merve/coco/resolve/main/annotations/instances_val2017.json','https://dl.fbaipublicfiles.com/detr/detr-r50-e632da11.pth','https://github.com/victorzhong0110/DETR/blob/2950279f1a23a7c441fdea71e36a1c430ad62b81/docs/DETR-contradictions-and-assumptions.md'])
path.open('x').write(json.dumps(p,ensure_ascii=False,indent=2)+'\n')
subprocess.run(['git','add',str(path)],check=True)
subprocess.run(['git','commit','-m','Freeze '+name],check=True)
sys.exit(subprocess.call(['python3','ledger.py','run','--plan',str(path)]+(['--parent',parent] if parent!='-' else [])+['--','python3','stage.py',mode]))
