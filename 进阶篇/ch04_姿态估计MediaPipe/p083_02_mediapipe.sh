# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第083页 (PDF第93页)
# 上下文: 支持，如通过克隆源码构建MediaPipe 的Docker 镜像。 ／ 当然，也可以访问https://github.com/google/mediapipe.

git clone --depth 1 https://github.com/google/mediapipe.git
cd mediapipe

# 构建Docker镜像
docker build --tag=mediapipe .

# 运行Docker镜像
docker run -it --name mediapipe mediapipe:latest
