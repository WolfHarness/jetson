# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第022页 (PDF第32页)

# 编译
cd deepstream_python_apps/bindings
sudo mkdir build
cd build
sudo cmake ..  \
    -DPYTHON_MAJOR_VERSION=3 \
    -DPYTHON_MINOR_VERSION=8 \
    -DPIP_PLATFORM=linux_aarch64
-DDS_PATH=/opt/nvidia/deepstream/deepstream/
sudo make -j$(nproc)
