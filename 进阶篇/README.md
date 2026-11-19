# 《NVIDIA Jetson AI硬件开发实战：进阶篇》代码提取索引

共 236 个代码块。文件名格式: `p页码_序号_标识.扩展名`。

## ch02_视频流分析DeepStream

| 文件 | 页码 | 类型 | 书中上下文 |
|---|---|---|---|
| `p017_01_deepstream-app.sh` | 017 | Shell | 执行以下命令查验DeepStream 是否工作正常。 ／ 如果当前已经通过上述SDK Manager 烧录完成了DeepStream 预装的准备工作，可以 |
| `p018_01_apt_install.sh` | 018 | Shell | 可以参考如下命令安装。 ／ Time Streaming Protocol（ RTSP）服务器的功能。出现这个提示是因为缺少了这个插件库， |
| `p019_01_curl.sh` | 019 | Shell | 或者，直接使用如下命令下载DeepStream 6.3。 |
| `p019_02_mv_deepstream_sdk_v630_jetsontb.sh` | 019 | Shell | 根目录。 ／ 下载过程中可能出现中断，请重试直至下载成功。完成下载后，需要将压缩包解压至 |
| `p019_03_rm_deepstream.sh` | 019 | Shell | 软链接。 ／ 如果图2-5 中软链接“ deepstream”未能指向deepstream-6.3，可执行如下命令，重置 |
| `p019_04_mv_deepstream-app.sh` | 019 | Shell | 6.3”。 ／ 现在需要将用户二进制可执行文件路径“ /usr/bin/deepstream”软链接也指向“ deepstream- |
| `p019_05_deepstream-app.sh` | 019 | Shell | 经过上述操作后，可以使用如下命令验证DeepStream 是否可用。 ／ 6.3”。 |
| `p020_01_deepstream-test1-app_dstest1_confi.sh` | 020 | Shell | app 等），每个测试程序各有侧重，可参考如下命令进行测试。 |
| `p021_01_apt_install.sh` | 021 | Shell |  |
| `p021_02_cd_sources.sh` | 021 | Shell | 路径下，这里需要用到sudo。可参考以下命令完成克隆。 ／ DeepStream Python Apps 需要将GitHub 项目克隆在“ /opt/nvidi |
| `p021_03_apt-get_install.sh` | 021 | Shell | 下命令，先安装所需证书。 ／ 以绑定MetaData 结构与函数，并提供对应的Python 接口。现在来安装gst-python，参考以 |
| `p021_04_cd.sh` | 021 | Shell | 路径下编译安装gst-python，可参考如下命令完成该操作。 ／ 接下来，切换到/opt/nvidia/deepstream/deepstream/sourc |
| `p022_01_cd_bindings.sh` | 022 | Shell |  |
| `p022_02_cd_build.sh` | 022 | Shell | 下命令完成安装。 ／ python_apps/bindings/build 路径下获得编译好的pip wheel 文件，即“ *.whl”文件，执行以 |
| `p022_03_wget_https.sh` | 022 | Shell | 如下命令。 ／ 如果没能完成本地编译，可以使用GitHub 上对应版本编译好的文件进行安装。可参考 |
| `p022_04_cd_deepstream-test1.sh` | 022 | Shell | 令进行单路视频流分析。 ／ test1 到deepstream-test4 有多个测试程序，下面以deepstream-test1 为例。可以参考如下命 |
| `p023_01_Frame_Number.txt` | 023 | 终端输出 | 在后台日志中，我们能够直观查看当前这个测试程序识别到的目标种类及其数量。 ／ 图2-7DeepStream 示例2 |
| `p023_02_cd_deepstream-test1-usbcam.sh` | 023 | Shell | 行识别。 ／ test1-rtsp-out 等专项测试程序。以USB 摄像头调用为例，可以使用如下命令启动摄像头进 |
| `p024_01_resnet10.sh` | 024 | Shell | 调用DeepStream 做单路CSI 视频流分析，参考使用如下命令。 ／ 文件。 |
| `p025_01_enable.cfg` | 025 | 配置 | 纵向平铺展示，配置参数如下： ／ DeepStream 多路视频流分析结果需要进行整合，“ tiled-display”用于定义屏幕横向或 |
| `p026_01_enable.cfg` | 026 | 配置 | 配置灵活调整。 ／ 备支持的摄像头类型和接入数量上限存在差异，读者可以根据Jetson 设备情况，参考如下 |
| `p26-27_01_int8.cfg` | 26-27 | 配置 | int8.txt，关键配置如下： ／ int8.txt 配置文件，构建一个双路CSI 摄像头流配置文件source2_csi_dec_infer_resnet_ |
| `p027_01_cd_deepstream-app.sh` | 027 | Shell | 参考以下命令，启动双路CSI 摄像头，并将视频流画面整合。 ／ 流。如果要使用USB 摄像头，需要将camera-csi-sensor-id 替换为camera |
| `p027_02_source4_1080p_dec_infer-resn.sh` | 027 | Shell | 配置文件，可以将4 路视频文件整合至一个窗口输出，参考如下命令： ／ 流进行实时分析。使用“ source4_1080p_dec_infer-resnet_tr |
| `p027_03_cd_deepstream-app.sh` | 027 | Shell | 如果Jetson 性能足够强悍，甚至可以进行30 路视频流分析，参考如下命令： ／ 如图2-10 所示，使用DeepStream 对4 路视频文件进行实时分析， |
| `p030_01_cd_apps.sh` | 030 | Shell | 命令，完成克隆及本地编译操作。 ／ 该项目未与DeepStream 一起打包安装，所以需要手动克隆源码并本地编译。执行以下 |
| `p030_02_deepstream-redaction-app.sh` | 030 | Shell | deepstream”目录下生成可执行文件“ deepstream-redaction-app”，其命令参数说明如下所示。 ／ 编译结束后，系统会在“ /opt |
| `p031_01_deepstream-redaction-app_pgie_conf.sh` | 031 | Shell | 证人脸遮盖。 ／ 增强了系统的安全性和用户的信任。现在执行以下命令，调用“ /dev/video0”摄像头，验 |
| `p031_02_deepstream_redaction_app.py` | 031 | Python | “deepstream_redaction_app.c”中涉及摄像头操作的部分代码如下所示。 ／ “deepstream_redaction_app.c”文件， |
| `p031_03_deepstream-redaction-app_pgie_conf.sh` | 031 | Shell | 这里以视频文件作为输入，尝试遮盖车牌，可执行以下命令。 ／ 插件和经过训练的车牌识别模型，可以自动检测并遮盖视频中的车牌信息。 |
| `p032_01_cd_sample_apps.sh` | 032 | Shell | 参考如下命令。 ／ 先将工作目录切换到DeepStream 的样例程序路径下，然后使用sudo 权限克隆项目， |
| `p033_01_export_DEEPSTREAM_SAMPLE_APPS.sh` | 033 | Shell | “~/.bashrc”文件并添加以下内容。 |
| `p034_01_orgngcnvidia.sh` | 034 | Shell | Linux 版本下载。以3.48.0 版本为例，可以参考以下命令完成NGC CLI 的安装。 ／ 进入NGC CLI 软件包下载页面（https://org.n |
| `p034_02_ngc_config.sh` | 034 | Shell | 完成上述操作后，执行以下命令配置NGC CLI。 ／ 如果对版本有特定需要，读者可结合自身场景自行选择。 |
| `p034_03_cd.sh` | 034 | Shell | 可以执行以下命令完成Eigen 的安装。 ／ Eigen 是一个用于线性代数的C++ 模板库—矩阵、向量、数值求解器和相关算法， |
| `p035_01_mkdir.sh` | 035 | Shell | 执行如下命令构建一个用于存放模型的目录。 ／ 4. 下载模型 |
| `p035_02_cd.sh` | 035 | Shell | 执行以下命令完成PeopleNet 和BodyPose3DNet 两个神经网络模型的下载。 ／ 执行如下命令构建一个用于存放模型的目录。 |
| `p035_03_mv_bodypose3dnet_vdeployable_accur.sh` | 035 | Shell | 执行以下命令将上述模型移动到“$BODYPOSE3D_HOME/models”路径下。 ／ 执行以下命令完成PeopleNet 和BodyPose3DNet 两 |
| `p035_04_deepstream-app.sh` | 035 | Shell | 可以执行以下命令查看CUDA 版本号。 ／ 本号，修改对应Makefile 文件中的CUDA 版本号配置。如果不清楚当前Jetson 设备的版本号， |
| `p035_05_deepstream-app_version.txt` | 035 | 终端输出 | 如果按照本章前文的介绍正确配置DeepStream，执行上述命令后会获得以下版本信息。 ／ 可以执行以下命令查看CUDA 版本号。 |
| `p035_06_vim_Makefile.sh` | 035 | Shell | 参考执行以下两个命令，在“CUDA_VER?=”后输入刚才获得的CUDA 版本号。 ／ 因此，当前CUDA 版本号为11.4。接下来，修改两个Makefile  |
| `p036_01_cd.sh` | 036 | Shell | 完成上述两个Makefile 文件的修改后，执行以下命令完成本地编译。 |
| `p036_02_cd.sh` | 036 | Shell | 完成前面的准备工作后，执行以下命令进行姿态估计。 ／ 6. 运行应用 |
## ch03_目标检测YOLO

| 文件 | 页码 | 类型 | 书中上下文 |
|---|---|---|---|
| `p041_01_pip_install.sh` | 041 | Shell | 克隆YOLOv8。 ／ 通过对本书前面内容的学习，我们已经完成了开发环境的基本配置，可通过以下命令 |
| `p041_02_pip_install.sh` | 041 | Shell | 完成上述安装任务后，建议手动安装YOLOv8 所需的Python 库依赖。 ／ 包版本依赖错误。 |
| `p042_01_yolo_TASK.sh` | 042 | Shell | YOLOv8 命令的基本语法为： ／ 1. 命令语法 |
| `p042_02_yolo_train.sh` | 042 | Shell | 10 轮，并将初始学习率设为0.01。 ／ 使用YOLOv8 训练检测模型时可参考以下命令，这里我们使用yolov8n.pt 模型，训练 |
| `p042_03_yolo_predict.sh` | 042 | Shell | 其进行预测： ／ YOLOv8 可以直接将视频流作为输入源，参考以下命令使用预训练的图像分割模型对 |
| `p043_01_yolo_val.sh` | 043 | Shell | 完成模型训练后，可以参考以下命令对模型进行验证： ／ （3）验证模型 |
| `p043_02_yolo_export.sh` | 043 | Shell | 我们可以参考以下命令，将YOLO 模型导出为ONNX 格式： ／ 在这个过程中，需要先将模型格式转换为ONNX 格式。 |
| `p043_03_yolo_explorer.sh` | 043 | Shell | 可以使用 Ultralytics Explorer API，通过图形界面进行语义搜索和SQL 查询： ／ （5）探索数据集 |
| `p044_01_yolo_streamlit-predict.sh` | 044 | Shell | 等任务，可参考如下命令。 |
| `p044_02_yolo_solutions.sh` | 044 | Shell | 或者，使用如下命令。 ／ 等任务，可参考如下命令。 |
| `p045_01_yolo_predict.sh` | 045 | Shell | 按照YOLOv8 命令格式，YOLO 图像分类命令如下所示。 ／ 别适合在资源有限的环境中进行实时图像分类，广泛应用于智能监控和物体识别等场景。 |
| `p45-46_01_yolo_predict.sh` | 45-46 | Shell | 图像分类推理，只需要更改source 参数即可，可参考如下命令。 ／ 务（如rtsp://localhost:8554/stream）。或者，也可以将视频文件或 |
| `p046_01_yolo_predict.sh` | 046 | Shell | 按照YOLOv8 命令格式，YOLO 目标检测命令如下所示。 ／ 领域。 |
| `p047_01_yolo_predict.sh` | 047 | Shell | 如果读者需要使用自己的模型文件，可以追加相关参数，可参考如下命令。 ／ 高帧率，从而满足实时应用需求。 |
| `p047_02_yolo_predict.sh` | 047 | Shell | 按照YOLOv8 命令格式，YOLO 图像分割命令如下所示。 ／ 理解能力。 |
| `p048_01_yolo_predict.sh` | 048 | Shell | 计推理。 ／ 将Jetson 预装的DeepStream 视频作为姿态估计推理的素材，使用如下命令进行姿态估 |
| `p049_01_yolo_track.sh` | 049 | Shell | 按照YOLOv8 命令格式，YOLO 目标追踪命令如下所示。 ／ 极具价值，帮助用户实时获取关键信息。 |
| `p050_01_yolo_streamlit-predict.sh` | 050 | Shell | 执行以下命令，即可访问YOLO Web GUI 服务。 ／ 分割、追踪等任务。 |
| `p054_01_class_id_x_center.txt` | 054 | 终端输出 | 式如下： ／ 每个图像对应一个标签文件，标注图像中物体的类别、位置等信息。标注文本内容格 |
| `p54-55_01_数据集配置文件data.txt` | 54-55 | 目录结构 | 通常，完整的数据集目录结构如下： ／ 占比20%，以确保测试集有足够数据准确评估模型。 |
| `p055_01_数据集配置文件data.yaml` | 055 | YAML | 的数量和名称。 ／ 其中，数据集配置文件data.yaml 作为数据源，指定训练集和验证集的路径，以及类别 |
| `p055_02_yolo_train.sh` | 055 | Shell | 如果没有特别的需求，可以使用官方提供的预训练模型： ／ 较大差异，具体可参考表3-1。 |
| `p056_01_yolo_val.sh` | 056 | Shell | 训练完成后，可以使用以下命令评估模型在验证集上的表现。 ／ 4. 模型评估 |
| `p056_02_yolo_export.sh` | 056 | Shell | ONNX 格式或其他格式的模型以便进行推理或部署。 ／ 训练结束后，YOLO 会自动保存PyTorch 格式的最佳模型。也可以参考以下命令导出 |
| `p056_03_yolo_detect.sh` | 056 | Shell | 训练好的模型可以用于推理，参考使用如下命令。 ／ 6. 推理应用 |
| `p056_04.txt` | 056 | 目录结构 | 下载数据集后，将其解压至一个目录中，如下所示。 ／ 一个检测轨道缝隙的YOLO 模型。 |
| `p057_01_构建数据源文件data.yaml` | 057 | YAML | 构建数据源文件data.yaml，格式如下： |
| `p057_02_构建数据源文件data.sh` | 057 | Shell | 启动YOLO 模型训练任务，参考如下命令。 ／ 构建数据源文件data.yaml，格式如下： |
| `p062_01_yolo_export.sh` | 062 | Shell | YOLO 给出了将PyTorch 模型导出为TensorRT 模型的命令，如下所示。 ／ 方法1：命令方式导出TensorRT 模型 |
| `p063_01_yolo_export.sh` | 063 | Shell | 如果想要将YOLO 的PyTorch 模型导出为指定精度的TensorRT 模型，可以参考如下命令。 ／ 意 |
| `p063_02_yolo_predict.sh` | 063 | Shell | 指定输出FP16 或INT8 精度后，使用YOLO 做预测或验证时需要显式明确精度。 ／  INT8：通过 int8=True 指定导出为INT8，通常需要量 |
| `p064_01_yolo_export.sh` | 064 | Shell | 控制输出图像尺寸，可使用如下命令。 ／ 输入尺寸可能会导致目标检测精度下降。 |
| `p064_02_yolo_export.sh` | 064 | Shell | 假如将TensorRT 工作空间设为2GB，可以使用如下命令。 ／ 急任务（如紧急降落控制）。 |
| `p064_03_from.py` | 064 | Python | 代码： ／ 除了命令方式进行模型转换外，也可以使用编码方式导出TensorRT 模型，可参考如下 |
| `p065_01_mkdir_images.sh` | 065 | Shell | 这里使用的是COCO 数据集，可以参考如下命令完成数据集准备工作。 ／ 1. 准备数据集 |
| `p065_02.txt` | 065 | 目录结构 | 下载并解压后，COCO 数据集目录结构如下： ／ 这里使用的是COCO 数据集，可以参考如下命令完成数据集准备工作。 |
| `p065_03_import.py` | 065 | Python | 使用编码方式导入依赖包，并加载COCO 数据集。 ／ 2. 导入依赖包并加载数据集 |
| `p066_01_model_pt.py` | 066 | Python | 测的耗时，最终计算得出平均推理耗时及帧率。 ／ 为了保证对比效果，这里使用YOLO 模型做目标检测任务，并统计单张图片做目标检 |
| `p066_02_pt_avg_inference_time_ms.py` | 066 | Python | YOLO 目标检测推理耗时通常在毫秒级，这里需要进行时间单位转换。 ／ 测的耗时，最终计算得出平均推理耗时及帧率。 |
| `p066_03_PyTorch_模型平均推理时间.txt` | 066 | 终端输出 | 时间及帧率如下所示。 ／ 使用YOLOv8n 的PyTorch 模型和COCO 数据集5000 张图片进行目标检测，平均推理 |
| `p067_01_model_trt.py` | 067 | Python |  |
| `p067_02_TensorRT_FP32.txt` | 067 | 终端输出 | 使用YOLOv8n 的TensorRT FP32 模型，平均推理时间及帧率计算如下所示。 |
| `p067_03_model_trt.py` | 067 | Python | 参考TensorRT FP32 模型测试代码，这里仅给出关键改动点，代码如下： ／ 640 像素降至320×320 像素。 |
| `p067_04_results.py` | 067 | Python | … ／ 参考TensorRT FP32 模型测试代码，这里仅给出关键改动点，代码如下： |
| `p067_05_TensorRT_FP16.txt` | 067 | 终端输出 | 上述代码中显式指明了精度（half=True）和图片尺寸（imgsz=320），测试结果如下： ／ … |
| `p068_01_pip_install.sh` | 068 | Shell | 用ONNX 模型做转化，需要用到onnxsim 简化并优化ONNX 模型。 ／ 由于需要进行本地编译，所以要用到CMake。同时，我们在构建TensorRT 模 |
| `p069_01_git_clone.sh` | 069 | Shell | 隆 该项目。 ／ 了YOLO 各个版本的TensorRT 模型导出脚本和DeepStream 配置脚本。可执行以下命令克 |
| `p069_02_wget_https.sh` | 069 | Shell | 件，如YOLOv8s.pt，参考命令如下： ／ 可直接使用前文已经获得的YOLOv8n.pt 模型文件，也可以下载其他YOLOv8 模型文 |
| `p069_03_python3_export_yoloV8py.sh` | 069 | Shell | 此处需要使用DeepStream-Yolo 的模型转换工具将PyTorch 格式转换为TensorRT 格式。 ／ 件，如YOLOv8s.pt，参考命令如下： |
| `p069_04_export_CUDA_VER.sh` | 069 | Shell | 如果使用其他设备，请查看CUDA 版本，并参考以下命令进行配置。 ／ 版本。这里使用的是Jetson Orin Nano 设备，JetPack 版本为5.1.3 |
| `p069_05_make_nvdsinfer_custom_impl_Yolo.sh` | 069 | Shell | 目录下生成“.so”文件。请参考如下命令先做清理，再进行编译。 ／ 下面将使用CMake 开始编译，这时会在DeepStream-Yolo 的nvdsinfer |
| `p070_01_onnx-file.cfg` | 070 | 配置 | 找到“[property]”关键字，对这两个参数进行设定。 ／ 有两个参数需要注意：模型文件（onnx-file）和目标检测类别数量（num-detected- |
| `p070_02_config-file.cfg` | 070 | 配置 | 输出方式等。找到“[primary-gie]”关键字，设定推理引擎配置文件名。 ／ 在这个配置文件中，需要设定推理引擎配置文件、视频数据输入来源，以及视频数据 |
| `p070_03_type.cfg` | 070 | 配置 | 关键字，可以通过变更uri 改变视频数据来源。 ／ 为了方便快速验证，这里使用DeepStream 自带的视频作为输入源，找到“ [source0]” |
| `p070_04_deepstream-app_deepstream_app_conf.sh` | 070 | Shell | DeepStream-Yolo 目录下，使用如下命令启动DeepStream。 ／ 完成上述操作后，我们就可以启动DeepStream 并使用YOLO 完成目标 |
| `p071_01_并导出labels.cfg` | 071 | 配置 | 文件中，可参考如下命令。 ／ model_b1_gpu0_fp32.engine，并导出labels.txt，相应的配置在config_infer_primar |
| `p072_01_目标检测的脚本detect.py` | 072 | Python | 现在我们构建用于YOLO 目标检测的脚本detect.py。 ／ 的前期处理。我们在使用YOLOv8 时，只需要导入YOLO 包即可使用YOLO 的推理能力。 |
| `p072_02_def_load_model.py` | 072 | Python | 的函数。 ／ 为避免代码难以理解，这里将关键动作都定义成了函数。先构建用于加载YOLO 模型 |
| `p072_03_def_create_video_capture.py` | 072 | Python | 可以直接使用OpenCV 启动设备。 ／ 可以使用WebCam 或CSI 摄像头，这两种设备在使用时会有所不同。如果要使用WebCam， |
| `p073_01_def_build_pipeline.py` | 073 | Python |  |
| `p073_02_def_process_frame.py` | 073 | Python | 接下来构建用于YOLO 推理并可视化展示的函数。 ／ 3. 实时推理 |
| `p73-74_01_def_draw_labels.py` | 73-74 | Python | 获得检测目标后，构建以下函数提取目标类别标签，并将其显示在屏幕左上角。 ／ 接下来构建用于YOLO 推理并可视化展示的函数。 |
| `p074_01_def_main.py` | 074 | Python | 接下来，构建主函数，设置好必要参数。 ／ 使用串口通信指挥小车前进或后退等。 |
| `p075_01_服务的脚本rtsp_server.py` | 075 | Python | 先构建用于RTSP 服务的脚本rtsp_server.py。 ／ RTSP 服务的初始化。 |
| `p076_01_class_RTSPServer.py` | 076 | Python |  |
| `p076_02_def_setup_media_factory.py` | 076 | Python | 在RTSPServer 类中定义媒体工厂模式和GStreamer 管道。 ／ 3. 设置媒体工厂和GStreamer 管道 |
| `p076_03_def_get_local_ip.py` | 076 | Python | 在RTSP 服务启动的同时，可将IP 地址一同输出出来，以方便后续使用。 ／ 4. 获取内网和公网 IP 地址 |
| `p077_01_if___name.py` | 077 | Python |  |
| `p077_02_apt_update.sh` | 077 | Shell | 在Ubuntu 平台上可以使用如下命令安装VLC。 ／ 户的首选播放器，适用于多个平台，包括 Windows、macOS、Linux、Android 和 iOS |
| `p078_01_目标检测脚本detect_rtsp.py` | 078 | Python | 视频流。 ／ 支持RTSP 服务的YOLO 目标检测脚本detect_rtsp.py。这里使用OpenCV 直接捕获RTSP |
| `p079_01_def_main.py` | 079 | Python | 问RTSP 服务。 ／ 在主函数中将RTSP 服务的URL 地址传入上述函数中，即可让YOLO 目标检测组件访 |
| `p079_02_python_rtsp_serverpy.sh` | 079 | Shell | 现在，分别打开两个终端窗口，依次启动两个脚本，如下所示。 ／ 问RTSP 服务。 |
## ch04_姿态估计MediaPipe

| 文件 | 页码 | 类型 | 书中上下文 |
|---|---|---|---|
| `p083_01_python_pip.sh` | 083 | Shell |  |
| `p083_02_mediapipe.sh` | 083 | Shell | 支持，如通过克隆源码构建MediaPipe 的Docker 镜像。 ／ 当然，也可以访问https://github.com/google/mediapipe. |
| `p083_03_MediaPipe示例程序.py` | 083 | Python | MediaPipe 包和OpenCV 包。 ／ 使用MediaPipe 来识别手势动作，将手势用点、线进行连接并展示画面。首先，导入 |
| `p83-84_01_mp_hands.py` | 83-84 | Python | 和最小跟踪置信度，然后使用MediaPiple 自带的绘制工具绘制手部关键点。 ／ 其次，导入MediaPipe 手部跟踪模块，并初始化手部模型，为其设定最小检 |
| `p084_01_cap.py` | 084 | Python | 最后，我们来构建一个视频流，将画面一帧一帧地进行识别，并展示识别后的手势。 |
| `p084_02_INFO.txt` | 084 | 终端输出 | 当第一次运行MediaPipe 程序时，可能会出现以下提示信息： ／ 仿生机械手同步执行任务。 |
| `p86-87_01_hand_gesture_recognizer.py` | 86-87 | Python | 首先，导入必要的依赖包，并进行一些简要的初始条件配置，代码如下所示。 ／ hand_gesture_recognizer.py。 |
| `p87-88_01_def_initialize_recognizer.py` | 87-88 | Python | 可以使用自己训练好的模型来进行特定的手势识别。 ／ 接下来是初始化手势模型识别工作。这里加载了gesture_recognizer.task 模型，读者也 |
| `p88-89_01_def_print_result.py` | 88-89 | Python | 势的文本输出到日志。 ／ GestureRecognizer 对象。以下是部分print_result 函数代码，作用是计算帧率，并将识别手 |
| `p089_01_def_get_gesture.py` | 089 | Python | 对象中提取手势文本信息，以下是该函数的实现代码。 ／ 在上述函数实现过程中使用了get_gesture 函数。这个函数用于从GestureRecognizerR |
| `p089_02_mp_hands.py` | 089 | Python | 以及绘图样式控制。 ／ MediaPipe 通过以下三个常用组件，依次完成手部关键点跟踪、手部关键点连接绘图， |
| `p89-90-91_01_def_draw_hand_landmarks.py` | 89-90-91 | Python | 支持使用多种颜色进行标识。 ／ 通过draw_hand_landmarks 函数，可以对手势进行关键点标注、关键点线段连接，并 |
| `p91-92_01_def_process_frame.py` | 91-92 | Python | 现在，构建图像处理函数process_frame，用于实时视频手势识别。 |
| `p092_01_def_main.py` | 092 | Python | 定动作进行识别。 ／ 完成上述函数编写后，下面进行整合。这里使用摄像头作为图像数据来源，对手势特 |
| `p94-95_01_面部表情识别.py` | 94-95 | Python | 率计算、字体样式等设定全局变量。 ／ 接下来，使用MediaPipe 编写面部表情识别程序。首先，引入需要的包，并为后续帧 |
| `p095_01_BaseOptions.py` | 095 | Python | 这里会用到MediaPipe 的一些类，可以先将它们初始化，以便于后续调用。 |
| `p096_01_storagegoogleapis.py` | 096 | Python | 1/face_landmarker.task）下载该文件。 ／ 官网（https://storage.googleapis.com/mediapipe-mode |
| `p96-97_01_def_classify_expression.py` | 96-97 | Python | 键点（78 ～87 点）相对位置的变化，可以判断出特定表情，如微笑、痛苦，或是中性表情。 ／ 定义3 个基本表情：微笑（Smiling）、中性（Neutral） |
| `p97-98_01_def_draw_landmarks_on_image.py` | 97-98 | Python | 下面，将面部关键点标记在图像画面上，构建面部关键点网格，并进行表情分析。 ／ 以根据眼睛等其他关键点的相对坐标来更精准地判断表情。 |
| `p098_01_def_process_face_landmarks.py` | 098 | Python | 像画面实时展示。 ／ 完成上述操作后，就可以把表情识别结果以及帧率计算结果写入全局变量中，以便图 |
| `p98-99_01_def_main.py` | 98-99 | Python | 人脸表情，并将识别结果输出到画面中。 ／ 至此，我们完成了必要的前置工作，可以将上述函数逐一整合，通过摄像头逐帧识别 |
| `p101_01_import.py` | 101 | Python | 接下来，使用MediaPipe 构建三维物体检测程序。首先，引入需要的包。 ／ 对接，提升用户体验。 |
| `p102_01_def_init_objectron.py` | 102 | Python |  |
| `p102_02_def_find_objectron.py` | 102 | Python | 当检测到目标后，通过以下函数对其构建三维模型，并在画面中进行展示。 ／ 初始化Objectron 对象的同时，根据索引返回当前检测目标的名称。 |
| `p102-103_01_def_config_up.py` | 102-103 | Python | 当然，若希望能够在使用过程中切换检测对象，就需要用到下面这个函数。 ／ 当检测到目标后，通过以下函数对其构建三维模型，并在画面中进行展示。 |
| `p103-104_01_def_main.py` | 103-104 | Python | 通过上述函数，我们可以使用特定按键循环切换模型索引，该功能在main 函数中实现。 |
## ch05_Jetson本地大模型

| 文件 | 页码 | 类型 | 书中上下文 |
|---|---|---|---|
| `p113_01_curl_https.sh` | 113 | Shell | 在Linux 系统中，可以执行以下命令安装Ollama。 ／ Ollama 提供了能适用于不同操作系统的安装方式，包括 Linux、Windows 和 macO |
| `p113_02_Ollama_is.txt` | 113 | 文本 | 问http://127.0.0.1:11434/，就能在浏览器中获得以下提示。 ／ 执行完上述命令后，Ollama 就已经安装到本地并开启了API 服务，如果这 |
| `p114_01_pip_install.sh` | 114 | Shell | Jetson 设备上安装torch 库，请参考本书前文的内容。可以通过以下命令安装Python 依赖库。 ／ 为了能通过自然语言使用Ollama 服务，请确保已 |
| `p114_02_pip_install.sh` | 114 | Shell | 这需要预先安装Ollama 库，使用如下命令完成相应操作。 ／ 在Jetson 平台上部署Ollama 后，可通过Python 脚本使用Ollama 提供的大模 |
| `p114_03_ollama.txt` | 114 | 终端输出 | 经过前述操作，Ollama 已经能正常运行了，可以执行如下命令验证Ollama 版本。 ／ 3. 访问Ollama |
| `p114_04_ollama.txt` | 114 | 终端输出 | 或 ／ 经过前述操作，Ollama 已经能正常运行了，可以执行如下命令验证Ollama 版本。 |
| `p114_05_ollama.txt` | 114 | 终端输出 | 也可以使用如下命令查看Ollama 帮助信息。 ／ 或 |
| `p114_06_ollama.txt` | 114 | 终端输出 | 或 ／ 也可以使用如下命令查看Ollama 帮助信息。 |
| `p115_01_ollama.txt` | 115 | 终端输出 | Ollama 命令基本格式： ／ 些命令。 |
| `p115_02_ollama_serve.txt` | 115 | 终端输出 | 手动启动Ollama 服务，命令如下所示。 ／ 自动启动Ollama 服务。 |
| `p115_03_Error.txt` | 115 | 终端输出 | 细心的读者会注意到下面这条错误提示，可以直接忽略它。 ／ 初次执行上述命令时，系统会自动生成公私钥，如图5-3 所示。 |
| `p116_01_ollama_pull.txt` | 116 | 终端输出 | 绍了诸多大模型，这里选用通义千问Qwen2:7B 模型作为示例，使用如下命令拉取该模型。 ／ 仅仅运行Ollama 服务并不能使用大模型服务，还需要拉取相应的模 |
| `p116_02_ollama_push.txt` | 116 | 终端输出 | 使用push 命令部署到本地Ollama 服务中，可参考如下命令。 ／ 部分国外模型通过国内网络可能无法直接访问，可以通过其他方式下载到本地，然后 |
| `p117_01_ollama_list.txt` | 117 | 终端输出 |  |
| `p117_02_ollama_show.txt` | 117 | 终端输出 | 刚拉取的模型。 ／ 不同模型在参数集、文本长度、嵌入长度等维度都有差异，可以使用如下命令查看刚 |
| `p118_01_ollama_run.txt` | 118 | 终端输出 | 我们可以直接使用如下命令调用指定模型，并进入聊天模式。 ／ 读者可以自行尝试。 |
| `p118_02_bye.txt` | 118 | 终端输出 | 如果想要结束对话，可以在对话过程中直接输入以下命令。 ／ 图 5-7Ollama 服务—运行模型：聊天模式 |
| `p119_01_ollama_run.txt` | 119 | 终端输出 | 我们也可以使用如下命令进行单次问答。 |
| `p119_02_ollama_ps.txt` | 119 | 终端输出 | 和GPU 比例。 ／ 可以通过以下命令查看当前正在运行的模型，并能较为清晰地获悉当前模型占用的CPU |
| `p119_03_ollama_stop.txt` | 119 | 终端输出 | 当运行某个模型长时间没有反应时，可以使用如下命令终止该模型运行。 ／ 8. 终止运行（stop） |
| `p120_01_ollama_cp.txt` | 120 | 终端输出 | 型作为模板复制为自己的模型。 ／ 拉取模型的最终目的都是为了构建自己特定领域的模型，可以参考如下命令将某个模 |
| `p120_02_ollama_cp.txt` | 120 | 终端输出 | 参考如下命令，将Qwen 2:1.5B 复制为新的模型My-Q wen2:1.5B。 ／  DESTINATION：为目标模型名称。 |
| `p120_03_ollama_rm.txt` | 120 | 终端输出 | 如果不想继续使用某个模型，可以使用如下命令进行删除。 ／ 10. 删除模型（rm） |
| `p121_01_FROM_llama2.modelfile` | 121 | Modelfile | Modelfile 文件格式参考如下： ／ 的create 命令可创建一个新模型。 |
| `p122_01_ollama_create.txt` | 122 | 终端输出 | 配置好Modelfile 文件后，可以通过如下命令创建新模型。 ／ （2）创建模型 |
| `p122_02_ollama_run.txt` | 122 | 终端输出 | 最后，通过如下命令运行新创建的模型。 ／ （3）运行模型 |
| `p124_01_docker_pull.sh` | 124 | Shell | Open WebUI 是一个Docker 服务，可以通过如下命令拉取Open WebUI 镜像。 ／ 1. 拉取镜像 |
| `p125_01_docker_run.sh` | 125 | Shell | 务地址绑定，具体命令如下所示。 ／ 使用Open WebUI 作为Ollama 的用户交互界面，需要通过参数方式将后端Ollama 服 |
| `p128_01.json` | 128 | JSON | Ollama 提供了用于HTTP API 交互的JSON 格式，主要包含以下几个字段。 ／ 5.4.1使用HTTP API 方式访问Ollama 服务 |
| `p129_01_apt_update.sh` | 129 | Shell | 装过滤工具。 |
| `p129_02_curl_POST.sh` | 129 | Shell | 现在，使用如下命令访问Ollama 的HTTP API 服务。 ／ 装过滤工具。 |
| `p129_03_ollama-python.sh` | 129 | Shell | Ollama 提供的Python 对应库可使用如下命令安装。 ／ ollama-python.git。 |
| `p130_01_from.py` | 130 | Python | 一次性问答实现方式，可以参考如下代码完成交互。 ／ 1. 一次性问答模式 |
| `p130_02_from.py` | 130 | Python | 多轮交互问答模式除了需要引入chat 包外，还需要构建消息体。 ／ 容简述。 |
| `p130_03_def_start_conversation.py` | 130 | Python | 首先，构建一个消息体，设定AI 机器人的角色为编程助手。 ／ 多轮交互问答模式除了需要引入chat 包外，还需要构建消息体。 |
| `p131_01_while_True.py` | 131 | Python | 其次，因为需要进行多轮会话，所以让程序循环进行会话，直至输入“ exit”终止聊天。 |
| `p131_02_response.py` | 131 | Python | 最后，在循环中调用chat 函数进行会话，并输出会话结果。 ／ 其次，因为需要进行多轮会话，所以让程序循环进行会话，直至输入“ exit”终止聊天。 |
## ch06_JetsonAI视觉云台

| 文件 | 页码 | 类型 | 书中上下文 |
|---|---|---|---|
| `p138_01_i2cdetect_1.sh` | 138 | Shell | 如下命令检测I2C 设备。 ／ 当PCA9685 与Jetson 连接正常时，可以通过运行i2cdetect 命令来扫描I2C 设备，参考 |
| `p139_01_pip_install.sh` | 139 | Shell | 可以使用如下命令安装Adafruit ServoKit 库。 ／ 源实现复杂控制任务；可扩展性好，用户能结合其他传感器数据动态控制舵机角度。 |
| `p139-140_01_import.py` | 139-140 | Python | 置、PWM 频率等参数。 ／ 控制器、舵机，以及驱动舵机转动等。该类包括舵机对应的PCA9685 通道编号、初始位 |
| `p140_01_def_move_servos.py` | 140 | Python | 因等待舵机转动导致画面卡顿刷新，这里为舵机分配了独立线程。 ／ 接下来，定义舵机移动控制函数，控制舵机达到目标位置。为了避免目标识别过程中 |
| `p140-141_01_if___name.py` | 140-141 | Python | 现在，测试舵机转动。 ／ 因等待舵机转动导致画面卡顿刷新，这里为舵机分配了独立线程。 |
| `p143_01_class_PositionalPID.py` | 143 | Python | 根据上述公式，位置式PID 算法实现如下： ／ pid |
| `p143_02_pid.py` | 143 | Python | 在具体使用位置式PID 算法控制舵机时，可以参考如下示例。 ／ 的控制信号能够对舵机、步进电机等执行机构实施精准控制。 |
| `p144_01_setpoint.py` | 144 | Python | 控制目标值与实际值。 ／ 值为50。为了使程序能够模拟出舵机移动的过程，将实际值设为0。因此，通过如下变量 |
| `p144_02_for.py` | 144 | Python | 接下来，进行100 次循环，来模拟舵机根据PID 信号移动。 ／ 控制目标值与实际值。 |
| `p145_01_class_IncrementalPID.py` | 145 | Python | 根据上述公式，增量式PID 算法实现如下。 |
| `p145-146_01_pid.py` | 145-146 | Python | 参考位置式PID 算法，增量式PID 算法使用示例如下所示。 ／ 所以对于内存要求较低。 |
| `p147_01_from.py` | 147 | Python | 首先，导入YOLO 等必要的Pyhton 包。 ／ 标识别的帧率。 |
| `p147-148_01_def_calculate_fps.py` | 147-148 | Python | 其次，定义一个用于计算帧率的函数。 ／ 首先，导入YOLO 等必要的Pyhton 包。 |
| `p148_01_if___name.py` | 148 | Python | 再次，加载YOLO 模型，打开摄像头并做相应配置。 ／ 上述帧率计算方法较为简单，读者可根据自己的需要进行调整。 |
| `p148_02_prev_time.py` | 148 | Python | 接着，初始化用于计算帧率的变量。 ／ 有必要预先控制摄像头分辨率配置。 |
| `p148-149_01_while_capisOpened.py` | 148-149 | Python | 现在，打开摄像头，并记录当前帧处理时间。 ／ 接着，初始化用于计算帧率的变量。 |
| `p149_01_results.py` | 149 | Python | 这里开始使用YOLO 模型进行目标识别，并将识别结果回传回来。 |
| `p149_02_prev_time.py` | 149 | Python | 最后，计算帧率并将帧率绘制在图像右上角。 ／ 这里开始使用YOLO 模型进行目标识别，并将识别结果回传回来。 |
| `p151_01_from.py` | 151 | Python | 类（ServoController），以及YOLO、OpenCV 和NumPy 等Pyhton 包。 ／ 首先，需要使用到本章前文所提到的位置式PID 算法类（ |
| `p151_02_class_ObjectDetector.py` | 151 | Python | 接下来，构建目标检测类并完成初始化。 ／ 类（ServoController），以及YOLO、OpenCV 和NumPy 等Pyhton 包。 |
| `p151_03_def_draw_center_lines.py` | 151 | Python | 为了能更好地辨认被检测目标在屏幕中的位置，使用以下函数绘制屏幕中心线。 ／ 以上PID 参数仅供参考。 |
| `p152_01_def_draw_top_banner.py` | 152 | Python | 为了使字体便于识别，在屏幕上方绘制横幅条，作为字体展示时的底色。 |
| `p152-153_01_def_track_object.py` | 152-153 | Python | 幕分辨率与二维舵机转动角度区间的映射。这样就能够将屏幕坐标点转换为舵机移动角度。 ／ 现在，来构建目标追踪函数。这里会用到NumPy 库的interp 函数，通 |
| `p153-154_01_def_process_frame.py` | 153-154 | Python | 追踪目标等操作。 ／ 接下来，定义图像处理函数。在这一函数中，完成中心线绘制、目标检测、驱动舵机 |
| `p154_01_if___name.py` | 154 | Python | 追踪。 ／ 最后，启动摄像头，初始化舵机控制器，并创建目标检测类实例，完成二维云台目标 |
## ch07_JetsonAI语音机器人

| 文件 | 页码 | 类型 | 书中上下文 |
|---|---|---|---|
| `p159_01_pip_install.sh` | 159 | Shell | Whisper 的部署较为简单，参考如下命令即可完成Whisper 的本地部署。 ／ 1. 部署Whisper |
| `p160_01_whisper_audiomp3.sh` | 160 | Shell | 使用如下命令在本地调用Whisper，将音频文件转换为文字。 ／ （1）命令方式 |
| `p160_02_import.py` | 160 | Python | 同样，可以使用编码方式调用Whisper，参考代码如下。 ／ （2）编码方式 |
| `p161_01_import.py` | 161 | Python |  |
| `p161-162_01_import.py` | 161-162 | Python | 提升Whisper 语音识别效率的参考代码如下。 ／ 能显著提升多轮对话中的语音识别效率。 |
| `p162_01_if___name.py` | 162 | Python | 最后，调用函数完成语音识别。 |
| `p164_01_pip_install.sh` | 164 | Shell |  |
| `p164_02_edge-tts.sh` | 164 | Shell | Edge TTS 可以通过如下命令，查看所支持的语音包。 ／ （1）命令方式 |
| `p164_03_edge-tts_zh-CN-YunyangNeural.sh` | 164 | Shell | 通过如下命令，可以将文本转为音频文件。 ／ Edge TTS 可以通过如下命令，查看所支持的语音包。 |
| `p164_04_edge-tts_zh-CN-YunyangNeural.sh` | 164 | Shell | 放，参考命令如下。 ／ Edge TTS 默认将文本转为MP3 格式的音频文件，可以使用FFmpeg 直接转换格式并播 |
| `p165_01_apt_install.sh` | 165 | Shell | 能等领域。如果Jetson 没有安装FFmpeg，可以通过如下命令安装。 |
| `p165_02_ffmpeg_inputmp3.sh` | 165 | Shell | 可以通过如下命令对音频进行转码。 ／ 能等领域。如果Jetson 没有安装FFmpeg，可以通过如下命令安装。 |
| `p165_03_import.py` | 165 | Python | 成并播放音频。 ／ Edge TTS 隐式调用TorchAudio，支持使用GPU 加速。可以参考如下方式完成音频合 |
| `p166_01_def_main.py` | 166 | Python | 最后，通过异步方式调用上述音频合成实现函数。 ／ 了磁盘I/O 操作带来的时间开销，还使整个音频处理流程更加流畅，显著提升了整体效率。 |
| `p166_02_pip_install.sh` | 166 | Shell | 在此基础上自动适配音频设备采样率。 ／ 通过本章前面内容的学习，我们可以构建一个用于音频采集和音频播放的实现类，并 |
| `p166-167_01_import.py` | 166-167 | Python | 设备ID 与采样率。 ／ 首先，导入依赖包并构建一个音频处理工具类，预先设置好音频采集设备、音频播放 |
| `p167_01_class_AdaptiveAudioTool.py` | 167 | Python |  |
| `p167-168-169_01_def__get_valid_sample_rate.py` | 167-168-169 | Python | 然后构建两个私有函数，用于音频设备采样率适配。 |
| `p169-170_01_def_play.py` | 169-170 | Python | 接着，构建音频播放函数，播放音频数据。 |
| `p170_01_if___name.py` | 170 | Python | 最后，通过以下方式模拟音频录制与播放。 |
| `p171_01_音频-文本双向转换工具类.py` | 171 | Python |  |
| `p171-172_01_def_auto_speech_recognition.py` | 171-172 | Python | 接下来，构建音频识别函数。 |
| `p172_01_def_text_to_speech.py` | 172 | Python | 接着，构建异步音频合成函数。 |
| `p173_01_import.py` | 173 | Python | 因为音频合成函数需要异步调用，所以在使用时需要预先定义异步调用函数。 |
| `p174_01_from.py` | 174 | Python | 预先定义一个类，用于初始化聊天机器人的模型。 ／ 现语音聊天功能。 |
| `p174-175_01_def_get_ollama_response.py` | 174-175 | Python | 3）语音合成并播放。 ／ 2）自然语言处理并给出回应。 |
| `p175_01_if___name.py` | 175 | Python | 最后，整体调用，进行5 轮对话直到说“退出”终止聊天。 |
| `p177_01_import.py` | 177 | Python | 态等。 ／ 动作是否触发。在这里，我们先实现一个RGB 控制器类，用于初始化RGB 引脚设置、状 |
| `p177-178_01_def_red_blink.py` | 177-178 | Python | 状态。 ／ 接下来，构建用于各个RGB 灯光控制的实现函数，并在函数执行后返回其GPIO 引脚 |
| `p178_01_if___name.py` | 178 | Python | 最后，进行测试。 |
| `p179_01_class_VoiceChatBot.py` | 179 | Python | Ollama 本地大模型回复的函数，增加几行代码用于意图识别。 |
| `p179_02_model_reply.py` | 179 | Python | 在上述代码实现中，通过以下代码过滤用户意图关键词。 ／ Ollama 本地大模型回复的函数，增加几行代码用于意图识别。 |
| `p179-180_01_def__handle_light_intent.py` | 179-180 | Python | 上文函数的具体实现如下所示。 ／ 在上述代码实现中，通过以下代码过滤用户意图关键词。 |

## 类型统计

- Python: 97
- Shell: 96
- 终端输出: 28
- 配置: 7
- 目录结构: 3
- YAML: 2
- 文本: 1
- Modelfile: 1
- JSON: 1
