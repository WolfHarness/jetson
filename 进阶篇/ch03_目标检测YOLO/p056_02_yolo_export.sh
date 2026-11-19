# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第056页 (PDF第66页)
# 上下文: ONNX 格式或其他格式的模型以便进行推理或部署。 ／ 训练结束后，YOLO 会自动保存PyTorch 格式的最佳模型。也可以参考以下命令导出

yolo export model=runs/train/exp/weights/best.pt format=onnx
