# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第139-140页 (PDF第149页, PDF第150页)
# 上下文: 置、PWM 频率等参数。 ／ 控制器、舵机，以及驱动舵机转动等。该类包括舵机对应的PCA9685 通道编号、初始位

# PCA9685舵机控制
# 为舵机转动分配独立线程
import time
from threading import Thread
from adafruit_servokit import ServoKit

class ServoController:
    def __init__(
        self,
        servo_pin_x=0,
        servo_pin_y=7,
        servo_min_x=0,
        servo_max_x=180,
        servo_min_y=0,
        servo_max_y=180,
    ):
        """
        初始化舵机控制器。
        """
        self.kit = ServoKit(channels=16)  # 初始化PCA9685控制器
        self.servo_pin_x = servo_pin_x
        self.servo_pin_y = servo_pin_y
        self.servo_max_x = servo_max_x
        self.servo_max_y = servo_max_y
        self.servo_min_x = servo_min_x
        self.servo_min_y = servo_min_y
        self._setup_servos()     # 设置舵机初始位置和PWM范围

    def _setup_servos(self):
        """
        设置舵机初始位置和PWM范围。
        """
        self.kit.frequency = 60  # 设置频率
        self.kit.servo[self.servo_pin_x].angle = 90
        self.kit.servo[self.servo_pin_y].angle = 90
        self.kit.servo[self.servo_pin_x].set_pulse_width_range(500, 2500)
        self.kit.servo[self.servo_pin_y].set_pulse_width_range(500, 2500)
