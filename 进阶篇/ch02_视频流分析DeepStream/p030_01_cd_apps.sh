# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第030页 (PDF第40页)
# 上下文: 命令，完成克隆及本地编译操作。 ／ 该项目未与DeepStream 一起打包安装，所以需要手动克隆源码并本地编译。执行以下

# 克隆Redaction with DeepStream
cd /opt/nvidia/deepstream/deepstream/sources/apps

sudo git clone --branch DS_6.3 https://github.com/NVIDIA-AI-IOT/redaction_with_deepstream.git

# 本地编译
cd redaction_with_deepstream
sudo make
