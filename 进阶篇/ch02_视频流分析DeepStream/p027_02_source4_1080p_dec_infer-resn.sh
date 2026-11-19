# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第027页 (PDF第37页)
# 上下文: 配置文件，可以将4 路视频文件整合至一个窗口输出，参考如下命令： ／ 流进行实时分析。使用“ source4_1080p_dec_infer-resnet_tr

cd /opt/nvidia/deepstream/deepstream/samples/configs/deepstream-app

deepstream-app -c source4_1080p_dec_infer-resnet_tracker_sgie_tiled_display_int8.txt
