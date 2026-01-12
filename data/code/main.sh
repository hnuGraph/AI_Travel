echo "=======请在code目录下执行本脚本========"
pip install -r requirements.txt
mv configs/global_bak.yaml configs/global_tmp.yaml
mv configs/global.yaml configs/global_bak.yaml
mv configs/global_tmp.yaml configs/global.yaml
python generate_multi_stage.py 
mv configs/global_bak.yaml configs/global_tmp.yaml
mv configs/global.yaml configs/global_bak.yaml
mv configs/global_tmp.yaml configs/global.yaml