# 打包镜像 docker save travel:v1.0 -o image.tar
echo "开始执行全流程，请注意：在复现文件根目录下执行本脚本:bash images/run.sh"
echo "开始加载镜像"
docker load -i images/image.tar

echo "开始运行镜像"
docker run --name test1 --rm -v /$(pwd)/data/raw_data:/app/raw_data -v /$(pwd)/data/code/configs:/app/configs -v /$(pwd)/data/prediction_result:/app/output -v /$(pwd)/data/user_data/:/app/user_data  travel:v1.0
echo "运行结束"