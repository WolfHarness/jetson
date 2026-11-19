# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第035页 (PDF第45页)
# 上下文: 执行以下命令完成PeopleNet 和BodyPose3DNet 两个神经网络模型的下载。 ／ 执行如下命令构建一个用于存放模型的目录。

# 下载模型PeopleNet
cd ~/Downloads
ngc registry model download-version "nvidia/tao/peoplenet:deployable_quantized_v2.5"

# 下载模型BodyPose3DNet
ngc  registry model download-version "nvidia/tao/bodypose3dnet:deployable_accuracy_v1.0"
