import multiprocessing
from ultralytics import YOLO

if __name__ == '__main__':
    multiprocessing.freeze_support()

    # 加载yolov8的预训练模型
    model = YOLO('yolov8n.pt')

    # 训练用户自定义的数据集
    # 减小Batch Size以减少内存占用
    model.train(data='safehat.yaml', epochs=100, batch=2)

    # 使用验证集验证效果
    model.val()