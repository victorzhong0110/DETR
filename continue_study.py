from extra_run import *
import argparse
def old(a):
 return next(f.parent for f in sorted(R.glob('*/plan.json')) if json.load(f.open())['change']==a and json.load((f.parent/'end.json').open())['status']=='completed')
def execute(a,file,q,metric,rule,stop,inputs,parent,kind='research',seed=42,baseline='DETR R50 e632da11, frozen',split='T128 + P128, V4000 excluded',**params):
 plan=dict(kind=kind,question=q,baseline=baseline,change=a,metric=metric,decision_rule=rule,stop_rule=stop+' Stop on missing inputs or nonfinite values.',dataset='COCO 2017 bbox',split=split,seed=seed,inputs={k:str(v) for k,v in inputs.items()},parameters=params)
 path=Path('experiments/plans/continue-'+a+'.json')
 path.open('x').write(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
 subprocess.run(['git','add',str(path)],check=True)
 subprocess.run(['git','commit','-qm','Register '+a],check=True)
 subprocess.run(['python3','ledger.py','run','--plan',str(path),'--parent',parent,'--','python3',file,a],check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
if __name__=='__main__':
 execute('cacheIntegrity','integrity.py','Can the recovered feature and sigmoid caches reproduce all saved predictions?','SHA256, maximum absolute error, P128 metrics','Require identical hashes, image order, decoded outputs and scores','256 images per model, no updates',dict(subset=base['subset'],features='../data/tcache',rth='../data/rth',source=old('tc')/'outputs',rt=old('rtcache')/'outputs',expected=old('baselineRT')/'outputs/summary.json'),old('tc').name,kind='engineering',baseline='tc + baselineRT archived predictions')
