from ultralytics import YOLO #在代码中导入yolo模块

# 导入训练好的模型best.pt
model = YOLO('best.pt')

# 寻找数据进行测试，将图片或者视频数据写入接口
model.predict('.jpg', save=True)
model.predict('.mp4', save=True)

# 自己构建数据
# classes = [0, 2]表示是否佩戴安全帽，line_width = 30表示指定识别框的字体大小为30
model.predict('mine1.jpg', save=True, classes = [0,2], line_width = 30)