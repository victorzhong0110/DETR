from extra_run import *
for arm in ['c5','fixed','scalar','gate','dec2','enc0','drop','meanGate','shuffle']:
 d=run(arm,'depth.py','E11 固定/全局/空间门控和 E12 解码深度、编码器与Dropout的局部适应','E11 P128 APS；E12 AP，0/5/11/21 步前32探针，32步全128','动态同时超过固定和标量1点，再排除容量解释。结构0.5点。均不能推断完整训练。','每臂32步，4图，AdamW .003，固定查询，两头偏置和零初始化C4通道增益可学，C4四通道一组均值，辅助损失总权1，320/533。',dict(features='../data/tcache',subset=base['subset'],weights='../data/model.pth'),None if arm=='c5' else ref)
 if arm=='c5':ref=d
