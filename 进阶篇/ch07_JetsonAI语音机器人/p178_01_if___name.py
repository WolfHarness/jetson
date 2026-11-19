# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第178页 (PDF第188页)
# 上下文: 最后，进行测试。

if __name__ == "__main__":
    rgb = RGBController()
    try:
        while True:
            rgb.red_blink()
            rgb.green_blink()
            rgb.blue_blink()
    except KeyboardInterrupt:
        print("程序被用户中断")
    finally:
        # 清理GPIO设置
        GPIO.cleanup()
