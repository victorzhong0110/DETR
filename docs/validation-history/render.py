"""Render the 2026-12-30 adjudication. No model evaluation, edits to runs or fitting."""
from pathlib import Path
from collections import Counter, defaultdict
from io import StringIO
import argparse
import csv
import json

H = Path(__file__).resolve().parent
D = H.parent
R = D.parent / "experiments/runs"
labels = {'支': '支持', '弱': '削弱', '未': '仍无法区分'}
audit = {
    'X09': ('15', '原优选 478，原随机 479，差在一个批次的一个面积组。源自两条轨迹的可选池不同。三次参考轨迹抽样逐格配齐 478 项，支持 A。'),
    'X10': ('11', '随机臂有 12 步池不足，累计少 12 项，支持 A。固定轨迹上仅 1 步可部分选择，不能视为有效等额比较。'),
    'X11': ('13', 'dual 和 isolated 的状态逐元素相同，支持 B。未比较两种可学习的原生结构。'),
    'X12': ('31', '共同 P32 第 5 和 32 步两组共四个 AP 的重放误差均小于 1e−12。提前换分母和终点脆弱性是两件事。')
}
sections = {
    'F01':'F01–09　层间回退、标签与定位', 'F10':'F10–17　评分、校准与截断',
    'F18':'F18–25　查询预算与注意力', 'F26':'F26–32　窗口、尺度与融合',
    'F33':'F33–40　匹配与优化', 'F41':'F41–50　监督、教师与迁移',
    'Q01':'Q01–13　论文对照（一）', 'Q14':'Q14–26　论文对照（二）',
    'Q27':'Q27–39　论文对照（三）', 'X01':'X01–14　原记录核查'
}
def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def require(value, msg):
    if not value:
        raise ValueError(msg)

def console(n, failed):
    num = int(n[1:])
    if num <= 27:
        return 'first'
    if num <= 31:
        return 'further'
    if num <= 36:
        return 'heads'
    if num == 37:
        return 'tie' if failed else 'retry'
    return {38:'pair',39:'trace',43:'L43' if failed else 'L43-retry'}.get(num,n)

def safe(text):
    return text.replace('|', '&#124;').replace('\n',' ')

def runs():
    links, failed, plans, statuses = {}, {}, {}, Counter()
    index = []
    pages = ['# L01–43　逐次运行与证据', '',
             '[判定总表](DETR-validation.md) · [全部登记](DETR-run-index.md) · [恢复说明](validation-history/README.md)', '',
             '每个 L 编号对应一个检验方案，失败与重试各有独立登记。计划含来源、输入、反驳条件与预算，启动记录含完整命令、环境和源码树。批注按原文保留。原始流与逐步事件位于登记目录，摘要仅作导航。', '']
    ids = sorted({p.split('/')[2] for p in (H/'new-blobs.txt').read_text().splitlines()
                  if '  experiments/runs/' in p})
    for rid in ids:
        folder = R/rid
        note, = (folder/'notes').glob('*.json')
        p,s,e,a = map(read, [folder/'plan.json',folder/'start.json',folder/'end.json',note])
        n, parent, status, outcome = p['protocol'],s['parent'],e['status'],a['outcome']
        bad = status=='failed'
        statuses[status] += 1
        require(s['id']==rid and (R/parent).is_dir() and parent==p['parent'], rid)
        log=console(n,bad)+'.log'
        require(rid in (H/'console'/log).read_text(),log+' '+rid)
        u='../experiments/runs/'+rid+'/'
        idx = f"|[{rid}]({u})|[{n}]({u}plan.json)|{parent}|[{status}]({u}end.json)|[{outcome}]({u}notes/{note.name})|"
        index.append(idx)
        if bad:
            failed[n]=rid
        else:
            require((folder/'outputs/summary.json').exists() and n not in links,n)
            if n in failed:
                require(parent==failed[n], n+' retry')
            links[n],plans[n] = rid,p
        tag = '首试失败，排除' if bad else ('重试完成' if n in failed else '完成')
        pages += [f'## {n}　{p["question"]}（{tag}）', '',
                  f'[{rid}]({u}) · 父记录 [{parent}](../experiments/runs/{parent}/) · [{status}]({u}end.json) · [{outcome}]({u}notes/{note.name})', '',
                  f'**设计**　{p["split"]}。{p["change"]}', '',
                  f'**判据**　{p["decision_rule"].rstrip()}', '',
                  f'**批注**　{a["text"]}', '',
                  f'[计划]({u}plan.json) · [启动]({u}start.json) · [输入]({u}inputs.jsonl) · [原始流]({u}streams/) · [过程事件]({u}outputs/) · [控制台](validation-history/console/{log})'
                  + ('' if bad else f' · [摘要]({u}outputs/summary.json)'), '']
    require(statuses=={'completed':43,'failed':2} and set(failed)=={'L37','L43'}, statuses)
    require(sorted(links)==[f'L{i:02}' for i in range(1,44)],'protocol list')
    return links, failed, plans, index, pages

def render(check):
    links, failed, plans, extra, pages = runs()
    rows = list(csv.reader((D/'DETR-competing-hypotheses.csv').open(encoding='utf-8-sig',newline='')))
    header, rows = rows[0], rows[1:]
    keys = [f'{g}{i:02}' for g,k in [('F',50),('Q',39),('X',14)] for i in range(1,k+1)]
    require([r[0] for r in rows]==keys,'hypothesis order')
    lines = (H/'decisions.psv').read_text().splitlines()
    dec = {k:values for k,*values in (l.split('|') for l in lines)}
    require(len(lines)==89 and list(dec)==keys[:89],'decisions')
    md = [(H/'overview.md').read_text().rstrip(),'',
          '|来源|问题数|有本轮检验或相关侧证|支持|削弱|仍无法区分|双方均未决|双方均获局部支持|',
          '|---|---:|---:|---:|---:|---:|---:|---:|']
    for name,prefix in [('实验观察','F'),('论文分歧','Q'),('合计','')]:
        sub=[v for k,v in dec.items() if k.startswith(prefix)]
        c=Counter(k for v in sub for k in v[:2])
        md.append(f"|{name}|{len(sub)}|{sum(v[2]!='-' for v in sub)}|{c['支']}|{c['弱']}|{c['未']}|{sum(v[:2]==['未','未'] for v in sub)}|{sum(v[:2]==['支','支'] for v in sub)}|")
    md += ['', '与检验关联只表示有相应测量。论文分歧中有些仅有冻结探针的侧证，有些只能核算表内关系。没有新检验的行不进入已执行计数。', '',
           ' · '.join(f'[{k}](#{k.lower()})' for k in sections),'',
           (H/'findings.md').read_text().rstrip(), '']
    buf=StringIO(newline='')
    writer=csv.writer(buf,quoting=csv.QUOTE_ALL,lineterminator='\n')
    fields = ['编号','类别','主题','A判定','B判定','解释A及预测','解释B及预测','本轮证据与限制','最低成本后续检验或停点','本轮方案','纳入运行ID','失败排除ID','本轮操作','预设判据']+header[3:5]+header[7:]
    writer.writerow(fields)
    used=defaultdict(list)
    for r in rows:
        k,group,title,obs,scope,ha,hb,design,resource,old,source,legacy,refs=r
        if k in sections:
            md += [f'<a id="{k.lower()}"></a>', '', '## '+sections[k], '']
        if k[0]=='X':
            sa=sb='记录核查，不计入假设'
            codes,reason=audit.get(k,('-',design))
            follow=scope
        else:
            a,b,codes,reason,follow=dec[k]
            sa,sb=labels[a],labels[b]
        ns=[] if codes=='-' else ['L'+v for v in codes.split()]
        require(len(ns)==len(set(ns)), k)
        for n in ns:
            used[n].append(k)
        ids=' '.join(links[n] for n in ns)
        excluded=' '.join(failed[n] for n in ns if n in failed)
        op,rule=(' '.join(n+' '+plans[n][key] for n in ns) for key in ['change','decision_rule'])
        writer.writerow([k,group,title,sa,sb,ha,hb,reason,follow,' '.join(ns),ids,excluded,op,rule,obs,scope]+r[7:])
        evidence=' · '.join(f'[{n}](../experiments/runs/{links[n]}/outputs/summary.json)' for n in ns)
        md += [f'### {k}　{title}', '', f'[原观察]({source})　{obs}', '']
        if k.startswith('X'):
            md += [f'**{old}**　{reason}', '', f'**处置与边界**　{follow}', '']
        else:
            md += ['|解释及原预测|本轮判定|','|---|---|',f'|A　{safe(ha)}|**{sa}**|', f'|B　{safe(hb)}|**{sb}**|','',
                   f'**证据与限制**　{reason}','','**最低成本下一步或停点**　'+follow,'']
        md += [evidence or ('沿用原核查记录' if k.startswith('X') else '仅设计，缺同协议材料，未开新运行'), '']
    require(set(links)==set(used),'unreferenced protocol')
    dest = D/'DETR-run-index.md'
    index=dest.read_text()
    require(index.endswith('\n') and index.count('|[2026') in (180,225), 'index structure')
    tail='\n'.join(extra)+'\n'
    if not index.endswith(tail):
        require(index.count('|[2026')==180,'do not rewrite the previous index')
        index+=tail
    outputs={'DETR-validation.md':'\n'.join(md),'DETR-validation.csv':buf.getvalue(),
             'DETR-validation-runs.md':'\n'.join(pages),dest.name:index}
    for name, content in outputs.items():
        target=D/name
        if check:
            require(target.read_bytes()==content.encode(),name)
        elif target==dest:
            if not target.read_text().endswith(tail):
                with target.open('ab') as f:
                    f.write(tail.encode())
        else:
            with target.open('xb') as f:
                f.write(content.encode())
    print('OK: 89 A/B pairs, 14 audits, 43 linked protocols, 45 attempts, index through run 225.')

if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('--check',action='store_true',help='verify existing files without writing')
    render(arg.parse_args().check)
