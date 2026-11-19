# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第021页 (PDF第31页)
# 上下文: 路径下编译安装gst-python，可参考如下命令完成该操作。 ／ 接下来，切换到/opt/nvidia/deepstream/deepstream/sourc

cd 3rdparty/gstreamer/subprojects/gst-python/
meson setup build
cd build
ninja
ninja install
