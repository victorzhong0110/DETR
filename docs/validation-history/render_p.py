"""Rebuild publication tables from the pre-P snapshot and signed-off resolution entries."""
from pathlib import Path
from collections import Counter,defaultdict
import csv, io, json, re, subprocess

D=Path('docs')
H=D/'validation-history'
R=Path('experiments/runs')
BASE='b517d7bd51cf273dce6c7825485524428b55d955'
FIRST='20261230T080758Z-3fea4baf2b3d'
unknown='仍无法区分'
def original(name):
    return subprocess.check_output(['git','show',BASE+':docs/DETR-'+name],text=True)
def data(name):return list(csv.DictReader(io.StringIO(original(name+'.csv'))))
def emit(name,rows):
    with (D/f'DETR-{name}.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),quoting=csv.QUOTE_ALL,lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def table(rows):
    def row(cols):return '|'+'|'.join(str(x).replace('|','&#124;').replace('\n',' ') for x in cols)+'|\n'
    return row(rows[0])+row(['---']*len(rows[0]))+''.join(row(r.values()) for r in rows)
def get(p):return json.loads(p.read_bytes())
def link(d,name,target=''):return f'[{name}](../{d}/{target})'
def words(*v):return ' '.join(dict.fromkeys(' '.join(v).split()))
main=original('validation.md')
idx=original('run-index.md').rstrip()+'\n'
detail=original('validation-runs.md').replace('# L、M、N 系列','# L、M、N、P 系列',1).rstrip()+'\n\n## P 系列　开发扩样与恢复\n\n'
# N25o137aligned failed before writing outputs. Git cannot retain an empty directory.
empty='20261230T072218Z-6ed333ad1027'
assert not any(name.startswith('outputs/') for name in get(R/empty/'end.json')['files'])
detail=detail.replace(f'[输出](../experiments/runs/{empty}/outputs/)',f'[未产出，见封存清单](../experiments/runs/{empty}/end.json)')
table_runs=[]
by=defaultdict(list)
tally=Counter()
for d in sorted(R.glob('*/')):
    if not d.is_dir():continue
    end=get(d/'end.json')
    status=end['status']
    tally[status]+=1
    if d.name<FIRST:continue
    p=get(d/'plan.json')
    start=get(d/'start.json')
    parent=start['parent']
    k=p['protocol']
    note=sorted((d/'notes').glob('*.json'))[-1]
    n=get(note)
    outcome=n['outcome']
    valid=status=='completed' and outcome!='invalid'
    primary='排除' if not valid else '材料核验' if outcome=='engineering' else '精度规划' if k=='P34R' else '条件对照'
    for item in set(x[:3] for x in p['hypotheses'].split() if x[0] in 'FQ'):
        by[item].append((k,d,valid,p,n))
    rec={'方案':k,'运行ID':d.name,'父编号':parent,'状态':status,'退出码':end.get('returncode'),'纳入范围':primary,
         '源码提交':start['source_commit'],'源码树':start['source_tree'],'种子':p['seed'],'数据划分':p['split'],
         '子进程耗时ns':end.get('child_elapsed_ns'),'原始文件数':len(end['files']),'证据目录':str(d),'批注':n['text']}
    table_runs.append(rec)
    note_url=link(d,outcome,note.relative_to(d))
    idx+='|'+ '|'.join([link(d,d.name),link(d,k,'plan.json'),parent,link(d,status,'end.json'),note_url])+'|\n'
    detail+=f"### {k}　{p['hypotheses']}\n\n"+' · '.join([link(d,d.name),link(R/parent,'父记录 '+parent),link(d,'冻结计划','plan.json'),link(d,'启动与环境','start.json'),link(d,status,'end.json'),note_url])+'\n\n'
    detail+=f"**设计**　{p['change']} {p['split']}。\n\n**判据**　{p['decision_rule']}\n\n**{primary}**　{n['text']}\n\n"
emit('P-runs',table_runs)
(D/'DETR-run-index.md').write_text(idx)
(D/'DETR-validation-runs.md').write_text(detail.rstrip()+'\n')
validation=data('validation')
previous=data('undecided')
updates=data('updates')
original_changes=len(updates)
qdetail={row[0]:row[1:] for row in csv.reader((H/'P-literature.psv').open(),delimiter='|')}
families={}
for name,keys,materials,question in csv.reader((H/'P-families.psv').open(),delimiter='|'):
    for item in keys.split():
        assert item not in families
        families[item]=(name,materials,question)
assert set(families)=={x['假设'][:3] for x in previous}
results=get(H/'P-decisions.json')
checks=[]
pending=[]
for r in previous:
    key=r['假设']
    item=key[:3]
    family_name,shared,contrast=families[item]
    obs=results.get(key,{})
    status=obs.get('status',unknown)
    protocols=[k for k,d,v,p,n in by[item] if v and key in p['hypotheses'].split() and n['outcome']!='engineering']
    evidence=words(r['证据编号'],' '.join(protocols))
    reason=obs.get('reason',r['未决原因'])
    design=obs.get('design',r['最小判别设计'])
    cost=obs.get('cost',r['数据、算力和时间估计'])
    if key[0]=='Q':
        family,predA,predB,need=qdetail[item]
        criterion=predA if key[-1]=='A' else predB
        assert criterion!='—'
        if 'kind' not in obs:
            kind='原协议缺料，已有代理' if evidence else '原协议缺料'
        else:kind=obs['kind']
        if '原协议缺料' in kind:reason=reason+' 当前归档还缺'+need+'。'
        design=design+' 判别信号为'+criterion+'。'
    else:
        kind=obs['kind']
        criterion=obs['criterion']
        design=design+' '+criterion
    entry=dict(r,未决原因=reason,最小判别设计=design,证据编号=evidence,停点类型=kind,解释族=family_name)
    entry['数据、算力和时间估计']=cost
    if status==unknown:pending.append(entry)
    else:
        assert protocols
        updates.append(dict(假设=key,判定=status,局部依据=reason,关联方案=' '.join(protocols)))
    checks.append(dict(假设=key,解释族=family_name,共享材料=shared,共同对照=contrast,原判定=unknown,本轮判定=status,处理类型=kind,本轮结果或缺口=reason,判别信号=criterion,下一步设计=design,材料及最低成本=cost,本轮方案=' '.join(protocols) or '无同协议可用输入',历史及本轮证据=evidence))
assert len(checks)==82 and len(pending)+len(updates)==125
emit('P-review',checks)
emit('undecided',pending)
familystats=[]
for name,keys,materials,question in csv.reader((H/'P-families.psv').open(),delimiter='|'):
    group=[x for x in checks if x['解释族']==name]
    counts=Counter(x['本轮判定'] for x in group)
    familystats.append(dict(解释族=name,起始=len(group),支持=counts['支持'],削弱=counts['削弱'],未决=counts[unknown],共享材料=materials,共同对照=question))
emit('P-families',familystats)
emit('updates',updates)
seen=defaultdict(list)
for x in checks:seen[x['假设'][:3]].append(x)
for row in validation[:89]:
    item=row['编号']
    if not seen[item]:continue
    tag='### '+item+'　'
    head,section=main.rsplit(tag,1)
    cut=re.search(r'\n(?:<a id=|#{2,3} )',section)
    part,sep,tail=section[:cut.start()],'',section[cut.start():]
    additions=[]
    stops=[]
    for x in seen[item]:
        side=x['假设'][-1]
        assert row[side+'判定']==unknown
        row[side+'判定']=x['本轮判定']
        part=re.sub(r'(^\|'+side+r'　[^\n]+?\|\*\*)仍无法区分(\*\*\|)',lambda m:m[1]+x['本轮判定']+m[2],part,flags=re.M)
        additions.append(f"{side} {x['本轮判定']}。{x['本轮结果或缺口']}")
        stops.append(side+'　'+x['下一步设计']+' '+x['材料及最低成本'])
    row['本轮证据与限制']+=' P 复核。'+' '.join(additions)
    row['最低成本后续检验或停点']=' '.join(stops)
    links=[]
    for k,d,valid,p,n in by[item]:
        col='纳入运行ID' if valid else '失败排除ID'
        row[col]=words(row[col],d.name)
        row['本轮方案']=words(row['本轮方案'],k)
        row['本轮操作']+=' '+k+' '+p['change']
        row['预设判据']+=' '+k+' '+p['decision_rule']
        links.append(link(d,k+(' 排除' if not valid else ' 材料' if n['outcome']=='engineering' else '')))
    part=part.replace('**最低成本下一步或停点**','**历史停点**')
    part=part.rstrip()+'\n\n**P 系列复核**　'+' '.join(additions)+'\n\n'
    if links:part+=' · '.join(links)+'\n\n'
    part+='**最低验证成本与判别信号**\n\n'+'\n\n'.join(stops)+'\n\n'
    main=head+tag+part+sep+tail
emit('validation',validation)
count=sum(tally.values())
main=main.replace('L、M、N 登记','L、M、N、P 登记').replace('全部 355 次',f'全部 {count} 次').replace('原125条中更新43条',f'原125条中更新{len(updates)}条').replace('M/N 续核','M/N/P 续核')
for title,group,n in [('实验观察',validation[:50],50),('论文分歧',validation[50:89],30),('合计',validation[:89],80)]:
    a=[(r['A判定'],r['B判定']) for r in group]
    c=Counter(x for pair in a for x in pair)
    line='|'+title+'|'+'|'.join(map(str,[len(a),n,c['支持'],c['削弱'],c[unknown],a.count((unknown,unknown)),a.count(('支持','支持'))]))+'|'
    main=re.sub(r'^\|'+title+r'\|\d+\|\d+\|\d+\|\d+\|\d+\|\d+\|\d+\|$',line,main,count=1,flags=re.M)
main=main.replace('2026-12-30 ·','2026-12-31 ·',1)
main=main.replace('每项 CPU 计划预算 120 秒。','L 阶段每项 CPU 计划预算 120 秒。P 阶段见各计划的停止条件。')
main=main.replace('**控制每张图的真实目标数后', '[开发扩样与缓存复核](DETR-development.md) · [82 条逐项复核](DETR-P-review.csv) · [P 系列登记](DETR-P-runs.csv)\n\n**历史观察　控制每张图的真实目标数后')
(D/'DETR-validation.md').write_text(main)
history=original('followup.md').split('## 逐项改判')[0].split('\n',1)[1]
history=history.replace('## 最终限定复核','### N 阶段限定复核').replace('共有 355 次登记','当时共有 355 次登记')
text=f"""# 82 条未决解释的开发集复核

[复核报告与来源](DETR-development.md) · [82 条逐项清单](DETR-P-review.csv) · [P 系列登记](DETR-P-runs.csv) · [178 条判定](DETR-validation.md) · [剩余成本](DETR-undecided.csv)

本轮从 62 条局部支持、34 条强版本削弱、82 条未决出发。新增 {len(updates)-original_changes} 条局部改判。现为 **{c['支持']} 条局部支持、{c['削弱']} 条削弱、{c[unknown]} 条未决**。89 对解释中两侧独立计数。另有 14 项记录审计。原 125 条未决累计更新 {len(updates)} 条。

登记 {count} 条，其中正常完成 {tally['completed']}、失败 {tally['failed']}、不完整 {tally['incomplete']}、中断 {tally['interrupted']}、登记异常 {tally['registration_error']}。P01 无法核实退出码。正常退出只表示程序完成，仍须核对批注和端点。P 阶段的材料核验和 P34R 的精度规划只用于判断可行性，不能用来判定机制方向。V4000 为早期用过、当前冻结的历史评估集。

## 七组共享对照

[两项最终复核](DETR-development.md#最后两项可行性检查) · [验证优先级、算法候选和相近论文](DETR-next.md) · [分组统计](DETR-P-families.csv) · [运行与复核](validation-history/README.md)

{table(familystats)}
## 本轮局部改判

{table(updates[original_changes:])}
## 逐项停点

成本从所列材料可用时起算。授权、原实现移植及人工复标单列或另计。A、B 常用同一个对照，时长不相加。重抽不增加样本量。短训与冻结筛查都不能代替原训练日程。

{table(pending)}
## 累计改判

{table(updates)}
## 历史记录　M 与 N 阶段
{history}"""
(D/'DETR-followup.md').write_text(text.rstrip()+'\n')
print(count,tally,c,len(updates),len(pending))
