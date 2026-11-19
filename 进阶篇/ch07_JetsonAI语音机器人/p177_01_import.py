# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第177页 (PDF第187页)
# 上下文: 态等。 ／ 动作是否触发。在这里，我们先实现一个RGB 控制器类，用于初始化RGB 引脚设置、状

# GPIO控制RGB灯珠
import Jetson.GPIO as GPIO
import time

class RGBController:
    def __init__(self):
        # 定义引脚
        self.RED_PIN = 11
        self.GREEN_PIN = 13
        self.BLUE_PIN = 15
        self._setup()

    # 设置GPIO模式
    def _setup(self):
        GPIO.setmode(GPIO.BOARD)
        # 设置引脚为输出模式
        GPIO.setup(self.RED_PIN, GPIO.OUT)
        GPIO.setup(self.GREEN_PIN, GPIO.OUT)
        GPIO.setup(self.BLUE_PIN, GPIO.OUT)
        GPIO.output(self.RED_PIN, GPIO.LOW)
        GPIO.output(self.GREEN_PIN, GPIO.LOW)
        GPIO.output(self.BLUE_PIN, GPIO.LOW)
