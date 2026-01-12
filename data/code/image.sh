# 本脚本为容器内执行脚本，由images/run.sh自动执行，无需执行
cd /app
echo "=======当前使用的配置========"
cat configs/global.yaml
echo -e "\n============================"
cp -rf configs /app/data/code
cp -rf /app/raw_data/* /app/data/raw_data
mkdir -p /app/output/code
python3 data/code/generate_multi_stage.py
