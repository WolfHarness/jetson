# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第4章 姿态估计MediaPipe · 印刷第96-97页 (PDF第106页, PDF第107页)
# 上下文: 键点（78 ～87 点）相对位置的变化，可以判断出特定表情，如微笑、痛苦，或是中性表情。 ／ 定义3 个基本表情：微笑（Smiling）、中性（Neutral）

def classify_expression(face_landmarks):
    """
    根据面部关键点判断表情分类

    参数:
    face_landmarks -- 面部关键点列表

    返回:
    表情类别("Neutral", "Pain", "Smiling")
    """
    try:
        mouth_left = face_landmarks[61]
        mouth_right = face_landmarks[291]
        mouth_top = face_landmarks[0]
        mouth_bottom = face_landmarks[17]

        mouth_width = abs(mouth_right.x - mouth_left.x)
        mouth_height = abs(mouth_top.y - mouth_bottom.y)
        smile_ratio = mouth_width / mouth_height
        if smile_ratio > 1.5:
            return "Neutral"
        elif mouth_height / mouth_width > 1.2:
            return "Pain"
        else:
            return "Smiling"

    except IndexError:
        print("Face landmark index error, unable to classify expression.")
        return "Unknown"
    except AttributeError as e:
        print(f"AttributeError: {e}")
        return "Unknown"
