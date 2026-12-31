"""Audit P series from repository root. Report unavailable external files separately."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse
import base64
import csv
import hashlib
import io
import json
import subprocess
import zlib
import zipfile

R = Path('experiments/runs')
D = Path('docs')
ARCHIVED = '20261230T080758Z-3fea4baf2b3d'

def read(path):
    return json.loads(path.read_bytes())

@lru_cache(None)
def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def source(sha1):
    return subprocess.check_output(['git', 'rev-parse', sha1+'^{tree}'], text=True).strip()

def audit(require_external=False):
    tally = Counter()
    ids = set()
    protocols = {}
    for d in sorted(R.glob('*/')):
        if d.name < ARCHIVED:
            continue
        plan = read(d/'plan.json')
        k = plan['protocol']
        start = read(d/'start.json')
        end = read(d/'end.json')
        assert k not in protocols, k
        protocols[k] = d
        assert sha(d/'plan.json') == sha(Path(f'experiments/plans/dev-{k}.json')), k
        assert source(start['source_commit']) == start['source_tree'], k
        assert start['id'] == d.name and (R/start['parent']/'end.json').exists(), k
        assert list((d/'notes').glob('*.json')), k
        if k != 'P01':
            assert start['parent'] == plan['parent'], k
        tally[end['status']] += 1
        ids.add(d.name)
        if k == 'P01':
            assert end['returncode'] is None and end['status'] == 'incomplete'
            assert set(end['files']) == {'plan.json', 'start.json'}
        if end['status'] == 'completed':
            assert end['returncode'] == 0 and end['code_unchanged']
            if k=='P00':
                captures=[e for f in sorted((d/'outputs').glob('events-*.jsonl')) for e in map(json.loads,f.open())]
                assert [e['phase'] for e in captures]==['split','source','source']
                assert all(e['rc']==0 for e in captures[1:])
            else:
                read(d/'outputs/summary.json')
            assert sha(d/'inputs.jsonl') == sha(d/'inputs.after.jsonl'), k
        if not (d/'inputs.jsonl').exists():
            continue
        for e in map(json.loads, (d/'inputs.jsonl').open()):
            path = Path(e['file'])
            if not path.is_file() and str(path).startswith('../'):
                tally['external_missing'] += 1
                if require_external:
                    raise FileNotFoundError(path)
                continue
            assert sha(path) == e['sha256'] and path.stat().st_size == e['bytes'], (k, path)
            tally['verified_inputs'] += 1
    with (D/'DETR-P-runs.csv').open() as f:
        table = list(csv.DictReader(f))
    assert {row['运行ID'] for row in table} == ids and len(table) == len(ids)
    split = read(Path(read(protocols['P01']/'plan.json')['inputs']['split']))
    assert len(split) == len(set(split)) == 5000
    assert split == sorted(split,key=lambda i:(hashlib.sha256(f'detr-v1|42|{i}'.encode()).hexdigest(),i))
    def events(k,phase):
        for f in sorted((protocols[k]/'outputs').glob('events-*.jsonl')):
            for e in map(json.loads,f.open()):
                if e['phase'] == phase:
                    yield e
    def images(k,phase):
        return [e['image'] for e in events(k,phase)]
    def complete(k):
        return k in protocols and read(protocols[k]/'end.json')['status'] == 'completed'
    assert images('P02','identity')[:512] == split[:512]
    for k,phase,lo,hi in [('P03','forward',256,512),('P06','grid',256,512),
                          ('P05','allocation',256,512),('P11','audit',256,512),
                          ('P18','forward',512,1000),('P19','audit',512,1000)]:
        if complete(k):
            assert images(k,phase) == split[lo:hi], k
    for k,phase,lo,hi,arm,num in [
          ('P20R','rank',256,512,None,1),('P24','rank',512,1000,None,1),
          ('P12','crop',256,320,'wholeHigh',1),('P12B','crop',320,448,'wholeHigh',1),
          ('P23','arm',320,384,'full',1),('P26','midpoint',256,384,'11',1),
          ('P25E','path',256,512,'top',1),('P25H','path',512,1000,'top',1),
          ('P29E','selection',256,512,None,4),('P29H','selection',512,1000,None,4),
          ('P30R','stability',256,1000,'paired',1),
          ('P31','choice',512,640,None,1),('P31','view',512,640,None,7),
          ('P31','privileged',512,640,None,1),('P33R','bound',512,640,None,1)]:
        if complete(k):
            records=[e['image'] for e in events(k,phase) if arm is None or e['arm']==arm]
            assert records == [index for index in split[lo:hi] for _ in range(num)], (k,phase)
    for k,prior in [('P01R','P01'),('P06s42R','P06s42'),('P20R','P20'),('P30R','P30'),('P33R','P33')]:
        if complete(k):
            assert read(protocols[k]/'start.json')['parent']==protocols[prior].name
            assert read(protocols[prior]/'end.json')['status'] in ('failed','incomplete')
    for f in ['plan.json','start.json']:
        path=protocols['P01']/f
        assert path.read_bytes()==subprocess.check_output(['git','show','1ba274d2f0da4cff415bea398eafa039d9ee84c7:'+str(path)])
    if complete('P17'):
        assert set(images('P17','source')) == set(split[512:1000])
    for k in ('P03','P18'):
        if not complete(k):
            continue
        o=protocols[k]/'outputs'
        for j,e in enumerate(events(k,'forward')):
            assert e['step'] == j
            for tag,count in [('layers',1),('quota',6)]:
                raw=b''.join(f.read_bytes() for f in sorted(o.glob(f'{tag}{j}.*.b64')))
                buf=zlib.decompress(base64.b64decode(raw,validate=True))
                with zipfile.ZipFile(io.BytesIO(buf)) as archive:
                    assert len(archive.namelist()) == count and archive.testzip() is None
            tally['verified_image_pairs'] += 1
    # Check the second model independently, including each raw class/query index.
    for key,n in [('P05',256),('P24',488)]:
        if not complete(key):continue
        for j in range(n):
            chunks=sorted((protocols[key]/'outputs').glob(f'raw{j}.*.b64'))
            buf=zlib.decompress(base64.b64decode(b''.join(f.read_bytes() for f in chunks),validate=True))
            with zipfile.ZipFile(io.BytesIO(buf)) as archive:
                assert set(archive.namelist())=={'a.npy','b.npy','k.npy','z.npy'}
                assert archive.testzip() is None
            tally['verified_rt_arrays']+=1
    if complete('P32'):
        records=list(events('P32','restore'))
        assert len({e['file'] for e in records})==len(records)==291
        for e in records:
            if not e['match']:
                tally['legacy_unavailable']+=1
            elif Path(e['file']).is_file():
                assert sha(Path(e['file']))==e['expected']
                tally['legacy_verified']+=1
            elif require_external:raise FileNotFoundError(e['file'])
            else:tally['legacy_absent_here']+=1
    print('P ledger',dict(tally))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--require-external',action='store_true')
    audit(parser.parse_args().require_external)
