# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第021页 (PDF第31页)
# 上下文: 路径下，这里需要用到sudo。可参考以下命令完成克隆。 ／ DeepStream Python Apps 需要将GitHub 项目克隆在“ /opt/nvidi

# 切换到DeepStream源代码目录
cd /opt/nvidia/deepstream/deepstream/sources

# 克隆deepstream_python_apps仓库，指定分支v1.1.8，并仅克隆该分支
sudo git clone --branch v1.1.8 --single-branch https://github.com/NVIDIA-AI-IOT/deepstream_python_apps.git

# 进入克隆下来的仓库目录
cd deepstream_python_apps

# 初始化并更新仓库中的子模块
sudo git submodule update --init
