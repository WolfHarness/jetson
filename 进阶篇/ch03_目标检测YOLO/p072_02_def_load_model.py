# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第072页 (PDF第82页)
# 上下文: 的函数。 ／ 为避免代码难以理解，这里将关键动作都定义成了函数。先构建用于加载YOLO 模型

# 定义YOLO模型：PyTorch模型或TensorRT模型
def load_model(model_path):
    """加载YOLO模型"""
    model = YOLO(model_path, task="detect")
    return model
