# 镜像使用说明
本镜像用于对旅行攻略数据集生成code的一键运行和结果产出
本镜像使用的基础镜像为ubuntu:22.04，具体制作指令可以参考根目录的`Dockerfile`

## 依赖说明
本镜像安装的python版本为3.12，pip安装的依赖已经位于`data/user_data/requirements.txt`中，具体而言有以下依赖
```text
openai==1.106.1
PyMySQL==1.1.1
Requests==2.32.5
pyomo==6.9.2
pyyaml
tqdm
```

## 使用说明
通过在复现文件根目录（即**images文件夹的父目录**）执行以下指令可以直接运行：
```bash
bash images/run.sh
```
* 注意：最好是在**bash终端**中执行以上命令，否则可能因为docker的目录映射报错而出错
* 经验证，在windows的git bash中执行上述指令可以有效运行

### 数据集替换和配置替换
* 运行脚本中已自动做了raw_data目录映射，因此直接替换raw_data中的question.json(需确保文件名和内容格式一致)即可实现数据集替换
* 运行脚本中已自动做了configs目录映射，因此修改data/code/configs中的global.yaml可以将配置同步至镜像中.(**关于base_url和api_key的替换请参考data下的README文件**)
  
### 输出文件
* 运行结束后，会在prediction_result中产生一个code文件夹，包含了答案代码，以及一个`predict.json`
* 系统会在user_data中同步产生logs文件夹，包含了每一个问题的模型调用的原始回复