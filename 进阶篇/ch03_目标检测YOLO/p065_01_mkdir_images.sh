# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第3章 目标检测YOLO · 印刷第065页 (PDF第75页)
# 上下文: 这里使用的是COCO 数据集，可以参考如下命令完成数据集准备工作。 ／ 1. 准备数据集

# 创建存放COCO数据集的目录
mkdir -p coco/images
mkdir -p coco/annotations

# 下载COCO 2017验证集图像
wget http://images.cocodataset.org/zips/val2017.zip -O coco/images/val2017.zip

# 下载COCO 2017验证集标注文件
wget http://images.cocodataset.org/annotations/annotations_trainval2017.zip -O coco/annotations/annotations_trainval2017.zip

# 解压数据集
unzip coco/images/val2017.zip -d coco/images/
unzip coco/annotations/annotations_trainval2017.zip -d coco/annotations/
