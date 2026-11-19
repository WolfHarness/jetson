# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第152-153页 (PDF第162页, PDF第163页)
# 上下文: 幕分辨率与二维舵机转动角度区间的映射。这样就能够将屏幕坐标点转换为舵机移动角度。 ／ 现在，来构建目标追踪函数。这里会用到NumPy 库的interp 函数，通

def track_object(self, target_center, screen_center):
    """
    根据目标中心点和屏幕中心点的坐标，计算舵机的目标角度，并控制舵机移动到相应位置。

    :param target_center: 目标的中心点坐标，格式为(x, y)，类型为元组。
    :param screen_center: 屏幕的中心点坐标，格式为(x, y)，类型为元组。
    """
    # 解包目标中心点的坐标
    target_x, target_y = target_center
    # 解包屏幕中心点的坐标
    screen_x, screen_y = screen_center

    # 水平舵机转动角度计算
    offset_x = target_x - screen_x
    posX = self.pid_x.update(offset_x)
    target_degree_x = int(np.interp(posX, [-screen_x, screen_x], [20, 160]))

    # 垂直舵机转动角度计算
    offset_y = target_y - screen_y
    posY = self.pid_y.update(offset_y)
    target_degree_y = int(np.interp(posY, [-screen_y, screen_y], [20, 160]))

    # 输出目标中心点的坐标
    print(f"Target Center:({target_x},{target_y})")
    # 输出屏幕中心点的坐标
    print(f"Screen Center:({screen_x},{screen_y})")
    # 输出舵机的目标移动角度
    print(f"Move :({target_degree_x},{target_degree_y})")

    # 控制舵机移动到计算得到的目标角度
    self.servo_controller.move_servos(target_degree_x, target_degree_y)
