from continue_study import *
inp=dict(features='../data/tcache',subset=base['subset'])
execute('commonSwitch','local_controls.py','E07 固定free轨迹，近似平局是否有可区分的同额保留机会？','改配图事件、接管、丢失、可选批次','不足10个可选步暂停因果推断。总数相同随机仅描述','32固定图×32检查点，1000次全池无放回，不回写优化器',dict(**inp,free=old('free')/'outputs'),old('randpersist').name,baseline='free consecutive states, mean changed cost .13517',split='T first 32')
for a in ['localRef','logCost','batchReg','reject30']:
 execute(a,'local_controls.py','S-H1 仅改变分类代价(-log p)、回归项全批归一化或将IoU<.3的匹配改为背景（不重配）之一，能否改善小目标？','APS, AP, switches vs same-state -p, per-image small positive gradient before batch reduction','APS +1 and AP loss <=.5. Reference must match k1 within .001 AP','32x4 AdamW .003 clip .1, fixed biases only, 320/533',dict(**inp,reference=old('k1')/'outputs/summary.json'),old('k1' if a=='localRef' else 'localRef').name,baseline='localRef per-image CE and box loss')
