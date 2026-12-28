from next_run import R,S,run
base=dict(ann='../data/ann2.json',ids=S/'images.json')
for mode in ['base32','base64','full','low','density']:
 inputs=dict(base)
 if mode.startswith('base') or mode=='full':inputs.update(part1=R/'20261228T193721Z-5d73740b9e10'/'outputs',part2=R/'20261228T193744Z-57cdbf28ebe3'/'outputs')
 else:inputs.update(weights='../data/model.pth',images='../data/images')
 if mode=='density':inputs.update(low=R/prev/'outputs')
 prev=run('region-'+mode,'region.py',mode,prev if mode=='density' else '20261228T193721Z-5d73740b9e10',inputs,'E04 Q14 Q20 同图整图与局部重看','原始基线或同类NMS 0.7，单图100上限；'+mode,'AP小目标为主，AP、APL、AR和同类覆盖','G0加密度窗比G1的APS增量至少1点，总AP不低于−0.5。不可只凭像素近似认定等时。','前32或64图各一视图',n=32 if mode=='base32' else 64)
