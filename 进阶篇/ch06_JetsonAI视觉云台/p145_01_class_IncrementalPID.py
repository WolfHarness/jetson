# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第6章 JetsonAI视觉云台 · 印刷第145页 (PDF第155页)
# 上下文: 根据上述公式，增量式PID 算法实现如下。

# 增量式PID算法
class IncrementalPID:
    def __init__(self, Kp, Ki, Kd, T):
        self.Kp = Kp          # 比例系数Kp
        self.Ki = Ki          # 积分系数Ki
        self.Kd = Kd          # 微分系数Kd
        self.T = T             # 采样周期T
        self.prev_error = 0   # 初始上个时刻误差
        self.prev_prev_error = 0  # 初始化上上个时刻误差
        self.prev_output = 0   # 初始化上个时刻控制输出

    # 根据设定值和当前实际值计算控制信号
    def update(self, setpoint, current_value):
        # 计算当前误差
        error = setpoint - current_value
        # 计算误差差值
        delta_error = error - self.prev_error
        # 计算上个时刻误差与上上个时刻误差的差值
        delta_prev_error = self.prev_error - self.prev_prev_error

        # 根据增量式PID算法的公式计算控制量的增量
        '''控制量的增量由比例项（Kp * 误差变化量）、积分项（Ki * 当前误差 * 采样周期）和微分项（Kd * (误差变化量 - 上一误差变化量)）组成'''
        delta_output = self.Kp * delta_error + self.Ki * error * self.T + self.Kd * (delta_error - delta_prev_error)

        # 更新控制量
        output = self.prev_output + delta_output
        # 更新上上个时刻误差
        self.prev_prev_error = self.prev_error
        # 更新上一个时刻误差
        self.prev_error = error
        # 更新上一个时刻的控制输出
        self.prev_output = output

        return output
