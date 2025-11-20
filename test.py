from fairino import Robot

robot = Robot.RPC('192.168.58.2')

error = robot.ActGripper(index=1, action=1)  # action=1 激活
if error: print(f"激活失败: {error}")

pos_left_up =[-518.414, -116.249, 129.105,92.554, 0.194, -89.869]
pos_turnup =[-516, -116.019, 205.827, 92.399, 0.193, -89.959]
pos_ll = [-522.547, 23.758, 200.286, 94.349, -1.318, -89.349]
pos_turndown = [-515.775, 35.743, 127.798, 93.798, -1.371, -88.455]
speed = 10

robot.MoveL(desc_pos=pos_left_up, tool=0, user=0, vel=speed)

robot.MoveGripper(
    index=1,      # 夹爪编号
    pos=47,        # 位置百分比 [100=全开, 0=全闭]
    vel=10,       # 速度百分比
    force=10,     # 力矩百分比
    maxtime=10000,# 最大等待时间（ms），建议 ≥2000 防超时
    block=0,      # 0=阻塞（等待完成）
    type=0,       # 0=平行夹爪
    rotNum=0, rotVel=0, rotTorque=0  # 旋转参数（平行夹爪无需）
)
# 直接执行运动（MoveL默认阻塞）
robot.MoveL(desc_pos=pos_turnup, tool=0, user=0, vel=speed)
robot.MoveL(desc_pos=pos_ll, tool=0, user=0, vel=speed)
robot.MoveL(desc_pos=pos_turndown, tool=0, user=0, vel=speed)

robot.MoveGripper(
    index=1,      # 夹爪编号
    pos=20,        # 位置百分比 [100=全开, 0=全闭]
    vel=10,       # 速度百分比
    force=10,     # 力矩百分比
    maxtime=10000,# 最大等待时间（ms），建议 ≥2000 防超时
    block=0,      # 0=阻塞（等待完成）
    type=0,       # 0=平行夹爪
    rotNum=0, rotVel=0, rotTorque=0  # 旋转参数（平行夹爪无需）
)