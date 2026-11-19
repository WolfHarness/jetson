# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第140-141页 (PDF第150页, PDF第151页)
# 上下文: 现在，测试舵机转动。 ／ 因等待舵机转动导致画面卡顿刷新，这里为舵机分配了独立线程。

if __name__ == "__main__":
    # 创建舵机控制器实例
    controller = PTServoController(
        servo_max_x=160, servo_max_y=160, servo_min_x=20, servo_min_y=20
    )
    controller.move_servos(-10, -20)  # 将两个舵机移动到负角度位置
    time.sleep(1)
    controller.move_servos(480, 280)  # 将两个舵机移动到溢出角度位置
    time.sleep(1)
    controller.move_servos(30, 30)    # 将两个舵机移动到30°位置
    time.sleep(1)
    controller.move_servos(90, 90)    # 将两个舵机移动到90°位置
    time.sleep(1)
