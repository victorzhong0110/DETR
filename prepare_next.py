from next_run import run,R,S
import sys
def fetch(stage,parent,inputs):
 return run('fetch-'+stage,'acquire_next.py',stage,parent,inputs,'冻结样本清单与获取数据','按预先划分取图，不允许按检测结果替换','哈希、大小、数量','不完整则停止并另行登记重试','一次固定清单')
if sys.argv[1]=='train':
 a=fetch('split',S.parent.name,dict(source='../data/train.json'))
 fetch('train',a,dict(source=R/a/'outputs/subset.json'))
else:
 fetch('hold',S.parent.name,dict(source='../data/ann2.json',split=S/'split.json'))
