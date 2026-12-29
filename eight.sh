set -e
s=$(cat ../sid)
l=experiments/runs/$s/outputs/images.json
inputs=(list=$l weights=../data/model.pth)
for i in {0..7}; do inputs+=("$i=../data/images/$(python3 -c "import json;print(json.load(open('$l'))[$i]['file_name'])")"); done
python3 launch.py ref$1 reference "${2:-$s}" 核验标准入口 关闭辅助输出前八张 FP32末层输出 严格加载并核验有限性 "${inputs[@]}"
id=$(ls -t experiments/runs|head -1)
python3 launch.py check$1 check "$id" 验证逐层导出 仅开启辅助输出同图同权重 末层最大绝对误差 类别相同且绝对差不超过1e-5 "${inputs[@]}" ref=experiments/runs/$id/outputs
ls -t experiments/runs|head -1 >../checkid
