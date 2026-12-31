"""Verify the rendered report against the original CSV and immutable ledger."""
import csv
import json
import re
from pathlib import Path


def rows(name):
    with Path(f'docs/DETR-{name}.csv').open() as f:
        return list(csv.DictReader(f))


def check():
    validation=rows('validation')
    assert len(validation)==103
    origin=rows('competing-hypotheses')
    for p,q in zip(origin,validation,strict=True):
        for k in ('编号','主题','解释A及预测','解释B及预测'):
            assert p[k]==q[k],(k,p['编号'])
    current={r['编号']+side:r[side+'判定'] for r in validation[:89] for side in 'AB'}
    before={}
    for line in Path('docs/validation-history/decisions.psv').read_text().splitlines():
        k,a,b,*_=line.split('|')
        if k[0] in ('F','Q'):
            for side,label in zip('AB',[a,b]):
                before[k+side]={'未':'仍无法区分','支':'支持','弱':'削弱'}[label]
    assert len(current)==len(before)==178
    kept={k for k,v in before.items() if v!='仍无法区分'}
    assert len(kept)==53 and all(before[k]==current[k] for k in kept)
    unresolved=rows('undecided')
    updates=rows('updates')
    assert len(unresolved)+len(updates)==125
    assert {r['假设'] for r in unresolved}=={k for k,v in current.items() if v=='仍无法区分'}
    assert {r['假设']:r['判定'] for r in updates}=={k:v for k,v in current.items() if k not in kept and v!='仍无法区分'}
    assert all(all(x for k,x in r.items() if k!='证据编号') for r in unresolved)
    assert all(r['关联方案'] for r in updates)
    main=Path('docs/DETR-validation.md').read_text()
    idx=Path('docs/DETR-run-index.md').read_text()
    details=Path('docs/DETR-validation-runs.md').read_text()
    for r in validation[:89]:
        part=main.rsplit('### '+r['编号']+'　',1)[1].split('\n### ',1)[0]
        for side in 'AB':
            assert re.search(r'^\|'+side+'　.*?'+re.escape('|**'+r[side+'判定']+'**|'),part,re.M),r['编号']+side
        for rid in r['纳入运行ID'].split():
            d=Path('experiments/runs')/rid
            assert json.loads((d/'end.json').read_bytes())['status']=='completed'
            assert rid not in r['失败排除ID'].split()
    for d in Path('experiments/runs').glob('*/'):
        assert idx.count('['+d.name+'](')==1,d
        if d.name<'20261229T232742Z':continue
        p=json.loads((d/'plan.json').read_bytes())
        assert d.name in details
        assert (d/'notes').exists()
        for key in p['hypotheses'].split():
            if p.get('protocol')=='P02' and key=='P01R':
                assert p['kind']=='engineering'
                continue
            r=next(r for r in validation if r['编号']==key[:3])
            assert d.name in (r['纳入运行ID']+' '+r['失败排除ID']).split(),key
    review=rows('P-review')
    assert len(review)==82 and len({r['假设'] for r in review})==82
    assert all(r['原判定']=='仍无法区分' and current[r['假设']]==r['本轮判定'] for r in review)
    assert all(all(r[k].strip() for k in ('本轮结果或缺口','判别信号','下一步设计','材料及最低成本')) for r in review)
    assert {r['假设'] for r in review if r['本轮判定']=='仍无法区分'}=={r['假设'] for r in unresolved}
    run_table=rows('P-runs')
    used={r['方案'] for r in run_table if r['纳入范围'] in ('条件对照','精度规划')}
    assert [r['方案'] for r in run_table if r['纳入范围']=='精度规划']==['P34R']
    for r in review:
        if r['本轮方案']!='无同协议可用输入':
            assert set(r['本轮方案'].split())<=used, r['假设']
    for doc in (main,idx,details,Path('docs/DETR-followup.md').read_text(),
                Path('docs/DETR-development.md').read_text()):
        for href in re.findall(r'\]\((\.\./experiments/runs/[^)]+)\)',doc):
            assert (Path('docs')/href).exists(),href
    print(len(current),'predictions,',len(updates),'updated,',len(unresolved),'unresolved, ledger links OK')


if __name__=='__main__':
    check()
