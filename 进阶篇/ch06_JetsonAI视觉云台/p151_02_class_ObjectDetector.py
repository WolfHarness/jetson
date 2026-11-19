# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第151页 (PDF第161页)
# 上下文: 接下来，构建目标检测类并完成初始化。 ／ 类（ServoController），以及YOLO、OpenCV 和NumPy 等Pyhton 包。

class ObjectDetector:
    def __init__(self, cap, model_path='best.engine', class_id=0, servo_controller=ServoController()):
        """
        初始化摄像头、模型、PID算法等
        :param cap: 摄像头
        :param model_path: 模型文件路径
        :class_id: 检测目标分类
        :param servo_controller: 舵机控制类
        """
        self.model = YOLO(model_path, task='detect')  # 加载YOLO模型
        self.class_id = class_id                      # 锁定追踪目标
        self.servo_controller = servo_controller      # 设置舵机控制器
        # 初始化PID参数
        self.pid_x = PositionalPID(0.25, 0, 0.05)
        self.pid_y = PositionalPID(0.25, 0, 0.05)
        # 配置摄像头
        self.cap = cap
