# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第027页 (PDF第37页)
# 上下文: 如果Jetson 性能足够强悍，甚至可以进行30 路视频流分析，参考如下命令： ／ 如图2-10 所示，使用DeepStream 对4 路视频文件进行实时分析，

cd /opt/nvidia/deepstream/deepstream/samples/configs/deepstream-app

deepstream-app -c source30_1080p_dec_infer-resnet_tiled_display_int8.yml
