# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第031页 (PDF第41页)
# 上下文: “deepstream_redaction_app.c”中涉及摄像头操作的部分代码如下所示。 ／ “deepstream_redaction_app.c”文件，

source = gst_element_factory_make ("v4l2src", "camera-source");
g_object_set (G_OBJECT (source), "device", "/dev/video0", NULL);
