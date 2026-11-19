# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第103-104页 (PDF第113页, PDF第114页)
# 上下文: 通过上述函数，我们可以使用特定按键循环切换模型索引，该功能在main 函数中实现。

def main():
    """
    主函数，启动视频流捕获，处理帧并显示Objectron检测结果。
    """
    # 初始化视频流捕获
    capture = cv.VideoCapture(0)                               # 打开默认摄像头
    print("capture get FPS : ", capture.get(cv.CAP_PROP_FPS))  # 输出捕获的帧率
    pTime = cTime = 0                                          # 初始化时间变量

    # 初始化Objectron模型，默认使用'Shoe'模型
    mpobjectron, model_name = init_objectron(model_index=0)
    model_index = 0

    while capture.isOpened():
        ret, frame = capture.read()                            # 从视频流读取每一帧
        action = cv.waitKey(1) & 0xFF  # 获取键盘输入的内容

        if action == ord('q'):                                 # 按'q'键退出
            break
        if action == ord('f') or action == ord('F'):    # 按'f'键或'F'键切换模型
            mpobjectron, model_name, model_index = config_up(
                mpobjectron, model_index)

        # 查找并绘制Objectron对象
        frame = find_objectron(mpobjectron, frame, model_name)

        # 计算帧率并显示在图像上
        cTime = time.time()                                    # 获取当前时间
        fps = 1 / (cTime - pTime)                              # 计算帧率
        pTime = cTime                                          # 更新上一帧时间
        text = "FPS : " + str(int(fps))                        # 显示帧率
        cv.putText(frame, text, (20, 30),
                cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)  # 在图像上显示帧率
        cv.imshow('3D Object Detection', frame)                # 显示图像帧
    # 释放视频捕获并关闭所有窗口
    capture.release()
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()
