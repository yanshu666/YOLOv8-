#coding:utf-8

# 图片及视频检测结果保存路径
save_path = 'save_data'

# 使用的模型路径
model_path = 'runs/detect/train/weights/best.pt'

names = {0:'Hardhat',1:'Mask', 2:'No-Hardhat', 3:'No-Mask', 4:'No-Safety Vest', 5:'Person', 6:'Safety Cone', 7:'Safety Vest', 8:'machinery', 9:'vehicle'}

CH_names = ['安全帽', '口罩', '无安全帽', '无口罩', '无安全背心', '人','安全锥','安全背心','机械(挖掘机)','车辆']
