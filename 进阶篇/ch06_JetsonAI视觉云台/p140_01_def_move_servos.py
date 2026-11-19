# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第140页 (PDF第150页)
# 上下文: 因等待舵机转动导致画面卡顿刷新，这里为舵机分配了独立线程。 ／ 接下来，定义舵机移动控制函数，控制舵机达到目标位置。为了避免目标识别过程中

def move_servos(self, angle_x, angle_y):
    """
    控制二维云台舵机移动到目标角度。
    """
    thread = Thread(target=self._move_servos_thread, args=(angle_x, angle_y))
    thread.start()

def _move_servos_thread(self, angle_x, angle_y):
    """
    二维云台舵机移动控制
    """
    print("Target Angles:({}, {})".format(angle_x, angle_y))
    angle_x = max(self.servo_min_x, min(angle_x, self.servo_max_x))
    angle_y = max(self.servo_min_y, min(angle_y, self.servo_max_y))

    self.kit.servo[self.servo_pin_x].angle = angle_x
    self.kit.servo[self.servo_pin_y].angle = angle_y
    time.sleep(0.1)

    current_angle_x = self.kit.servo[self.servo_pin_x].angle
    current_angle_y = self.kit.servo[self.servo_pin_y].angle
    print("Current Angles:({}, {})".format(current_angle_x, current_angle_y))
