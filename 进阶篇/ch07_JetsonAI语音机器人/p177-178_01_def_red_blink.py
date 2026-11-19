# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第177-178页 (PDF第187页, PDF第188页)
# 上下文: 状态。 ／ 接下来，构建用于各个RGB 灯光控制的实现函数，并在函数执行后返回其GPIO 引脚

# 控制红色灯闪烁
def red_blink(self):
    GPIO.output(self.RED_PIN, GPIO.HIGH)
    GPIO.output(self.GREEN_PIN, GPIO.LOW)
    GPIO.output(self.BLUE_PIN, GPIO.LOW)
    time.sleep(1)
    return self._check_pin_status(self.RED_PIN, GPIO.HIGH)

# 控制绿色灯闪烁
def green_blink(self):
    GPIO.output(self.RED_PIN, GPIO.LOW)
    GPIO.output(self.GREEN_PIN, GPIO.HIGH)
    GPIO.output(self.BLUE_PIN, GPIO.LOW)
    time.sleep(1)
    return self._check_pin_status(self.GREEN_PIN, GPIO.HIGH)
# 控制蓝色灯闪烁
def blue_blink(self):
    GPIO.output(self.RED_PIN, GPIO.LOW)
    GPIO.output(self.GREEN_PIN, GPIO.LOW)
    GPIO.output(self.BLUE_PIN, GPIO.HIGH)
    time.sleep(1)
    return self._check_pin_status(self.BLUE_PIN, GPIO.HIGH)

# 同时开启所有灯
def turn_on(self):
    GPIO.output(self.RED_PIN, GPIO.HIGH)
    GPIO.output(self.GREEN_PIN, GPIO.HIGH)
    GPIO.output(self.BLUE_PIN, GPIO.HIGH)
    time.sleep(1)
    return (self._check_pin_status(self.RED_PIN, GPIO.HIGH) and
            self._check_pin_status(self.GREEN_PIN, GPIO.HIGH) and
            self._check_pin_status(self.BLUE_PIN, GPIO.HIGH))

# 同时关闭所有灯
def turn_off(self):
    GPIO.output(self.RED_PIN, GPIO.LOW)
    GPIO.output(self.GREEN_PIN, GPIO.LOW)
    GPIO.output(self.BLUE_PIN, GPIO.LOW)
    return (self._check_pin_status(self.RED_PIN, GPIO.LOW) and
            self._check_pin_status(self.GREEN_PIN, GPIO.LOW) and
            self._check_pin_status(self.BLUE_PIN, GPIO.LOW))

# 检查引脚状态
def _check_pin_status(self, pin, expected_status):
    return GPIO.input(pin) == expected_status
