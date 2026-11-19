# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第036页 (PDF第46页)
# 上下文: 完成上述两个Makefile 文件的修改后，执行以下命令完成本地编译。

# 构建BodyPose3DNet的自定义nvinfer解析器
cd $BODYPOSE3D_HOME/sources/nvdsinfer_custom_impl_BodyPose3DNet

sudo make

# 构建deepstream-pose-estimation-app应用程序
cd $BODYPOSE3D_HOME/sources
sudo make
