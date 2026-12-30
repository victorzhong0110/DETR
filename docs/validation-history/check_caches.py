"""Decode and verify N19/N20 caches. Never replace existing files."""
import argparse
import base64
import hashlib
import json
import zlib
from pathlib import Path


def recover(root, write=False):
    for d in sorted(Path('experiments/runs').glob('*/')):
        p=json.loads((d/'plan.json').read_bytes())
        key=p.get('protocol')
        if key not in ('N19','N19R','N20'):
            continue
        ref={}
        for f in sorted((d/'outputs').glob('events-*.jsonl')):
            for row in map(json.loads,f.open()):
                if row['phase'] in ('features','dc5'):
                    ref[row['step']]=row.get('sha256',row.get('digest'))
        assert len(ref)==(256 if key.startswith('N19') else 128)
        for j,h in ref.items():
            target=root/d.name/f'{j}.npz'
            raw=zlib.decompress(base64.b64decode((d/'outputs'/f'{j}.npz.b64').read_bytes(),validate=True))
            assert hashlib.sha256(raw).hexdigest()==h
            if write:
                target.parent.mkdir(exist_ok=True,parents=True)
                if not target.exists():
                    with target.open('xb') as stream:
                        stream.write(raw)
                assert hashlib.sha256(target.read_bytes()).hexdigest()==h
        print(key,d.name,len(ref),'written or verified' if write else 'verified')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--dest',type=Path,default=Path('../data'))
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    recover(args.dest,args.write)
