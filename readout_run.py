from continue_study import *
arms=['c5','fixed','scalar','gate','meanGate','shuffle']
source=old('tc')/'outputs'
shapes=[x['shape'][1:] for p in source.glob('events*.jsonl') for x in map(json.loads,p.open()) if x['phase']=='features'][128:]
execute('gateReadout','fusion_readout.py','S-H2 Q38 固定网格下的尺度偏好和定位分解；C5 的门控值是零增量占位，无物理含义','AP50 AP75 APS, relative norm and GT center gate by area','Require AP replay; >.01 absolute gate mean difference only descriptive, +1 APS required versus both fixed and scalar','P128 cached endpoint, one readout per arm',dict(features='../data/tcache',subset=base['subset'],source=source,**{a:old(a)/'outputs' for a in arms}),old('gate').name,arms=arms,shapes=shapes)
