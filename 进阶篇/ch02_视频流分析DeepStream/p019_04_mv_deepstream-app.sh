# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第019页 (PDF第29页)
# 上下文: 6.3”。 ／ 现在需要将用户二进制可执行文件路径“ /usr/bin/deepstream”软链接也指向“ deepstream-

sudo mv /usr/bin/deepstream-app /usr/bin/deepstream-app-old
sudo ln -s /opt/nvidia/deepstream/deepstream-6.3/bin/deepstream-app /usr/bin/deepstream-app
