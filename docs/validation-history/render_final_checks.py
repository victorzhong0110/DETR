"""Rebuild and verify the two final feasibility tables using only sealed summaries."""
import json
from pathlib import Path

root = Path('experiments/runs')
report = Path('docs/DETR-development.md').read_text()


def summary(run):
    d = root / run
    assert json.loads((d/'end.json').read_bytes())['status']=='completed'
    return json.loads((d/'outputs/summary.json').read_bytes())


def display(lines):
    text = '\n'.join(lines)
    assert text in report
    print(text, end='\n\n')


def precision():
    data = summary('20261231T003314Z-614f0e7ce6c1')
    rows = {v['role']:v for v in data['projections'] if v['assumption']=='pilot_rate'}
    lines = ['|方案|原始批上限|按原率预计有效批|95% 半宽|最小可辨差|差为 0.05 时的功效|',
             '|---|---:|---:|---:|---:|---:|']
    for key,label in [('128_additional','仅加 128 图'),('reserve128','另留 128 图探针'),('reuse_probe','复用原 P128')]:
        v = rows[key]
        lines.append(f"|{label}|{v['raw']}|{v['effective']}|{v['half_width']:.4f}|{v['mde80']:.4f}|{v['power05']:.1%}|")
    display(lines)


def phase():
    data = summary('20261231T003633Z-302fbdca3b4d')
    cs = data['contrasts']
    def cell(key):
        c = cs[key]
        center = c['point'][0]
        left,right = [row[0] for row in c['interval']]
        return f'{center:+.3f} [{left:+.3f}, {right:+.3f}]'.replace('-','−')
    def hits(key):
        return f"{cs[key]['point'][1]:+g}".replace('-','−')
    lines = ['|核心相位|平衡组身份|近同步 AP 差和 95% 区间|直接距离 AP 差和 95% 区间|近同步 / 直接距离的小目标命中差|',
             '|---|---|---:|---:|---:|']
    for pair in ['00','01','10','11','']:
        a,b = 'near'+pair,'nearMinusMiddle'+pair
        label = pair[0]+'|'+('原' if pair[1]=='0' else '交换') if pair else '平均|等权'
        lines.append(f'|{label}|{cell(a)}|{cell(b)}|{hits(a)} / {hits(b)}|')
    display(lines)


if __name__ == '__main__':
    precision()
    phase()
