# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第069页 (PDF第79页)
# 上下文: 目录下生成“.so”文件。请参考如下命令先做清理，再进行编译。 ／ 下面将使用CMake 开始编译，这时会在DeepStream-Yolo 的nvdsinfer

make -C nvdsinfer_custom_impl_Yolo clean
make -C nvdsinfer_custom_impl_Yolo
