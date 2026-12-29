from next_run import R,S,run
for mode in ['zero','damage']:
 run('tail-'+mode,'tail.py',mode,'20261228T202156Z-ee754473ebe6',dict(images='../data/images',weights='../data/model.pth',ann='../data/ann2.json',ids=S/'images.json',part1=R/'20261228T193721Z-5d73740b9e10'/'outputs',part2=R/'20261228T193744Z-57cdbf28ebe3'/'outputs'),'E06 自注意力同槽限制与其他损伤是否相似？','只在第4到6层改变自注意力。zero输出置零，damage随机置零30% QKV投影权重。该臂为'+mode,'重复数、同类覆盖、近邻损失和AP','重复率增多且覆盖同时下降限制单纯去重解释。权重损伤不等同删除模块。','32图各一次前段与尾段',n=32)
