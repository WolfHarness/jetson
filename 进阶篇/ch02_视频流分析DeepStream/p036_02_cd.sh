# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第036页 (PDF第46页)
# 上下文: 完成前面的准备工作后，执行以下命令进行姿态估计。 ／ 6. 运行应用

cd $BODYPOSE3D_HOME/sources

./deepstream-pose-estimation-app --input file://$BODYPOSE3D_HOME/streams/bodypose.mp4
