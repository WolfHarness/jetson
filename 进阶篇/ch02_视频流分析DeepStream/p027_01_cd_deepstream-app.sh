# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第027页 (PDF第37页)
# 上下文: 参考以下命令，启动双路CSI 摄像头，并将视频流画面整合。 ／ 流。如果要使用USB 摄像头，需要将camera-csi-sensor-id 替换为camera

cd /opt/nvidia/deepstream/deepstream/samples/configs/deepstream-app

deepstream-app -c source2_csi_dec_infer_resnet_int8.txt
