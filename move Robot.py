from fairino import Robot

# 与机器人控制器建立连接，连接成功返回一个机器人对象
robot = Robot.RPC('192.168.58.2')

# 定义正方形的四个顶点位置 (笛卡尔坐标)
desc_pos1 = [-130, -440,257, 91, 0, -1]  # 左下角
desc_pos2 = [ -200, -430, 257, 91, 0, -1]  # 右下角
desc_pos3 = [-200, -415, 534, 91, 0, -1]  # 右上角
desc_pos4 = [-130,  400, 534, 0.0, 0.0, 0.0]  # 左上角

# 其他参数设置
tool = 0  # 工具号
user = 0  # 工件号
vel = 50.0  # 速度百分比
blendR = 0.0  # 平滑半径，0表示到位停止

# 移动到起始点
rtn = robot.MoveL(desc_pos=desc_pos1, tool=tool, user=user, vel=vel, blendR=blendR)
print(f"Move to start point errcode: {rtn}")

# 划出正方形的四条边
rtn = robot.MoveL(desc_pos=desc_pos2, tool=tool, user=user, vel=vel, blendR=blendR)
print(f"First line errcode: {rtn}")

rtn = robot.MoveL(desc_pos=desc_pos3, tool=tool, user=user, vel=vel, blendR=blendR)
print(f"Second line errcode: {rtn}")

rtn = robot.MoveL(desc_pos=desc_pos4, tool=tool, user=user, vel=vel, blendR=blendR)
print(f"Third line errcode: {rtn}")

rtn = robot.MoveL(desc_pos=desc_pos1, tool=tool, user=user, vel=vel, blendR=blendR)
print(f"Fourth line errcode: {rtn}")

# 关闭连接
robot.CloseRPC()