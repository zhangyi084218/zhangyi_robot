from fairino import Robot

robot = Robot.RPC('192.168.58.2')

# 请替换为你的实际位姿（单位：mm, °）
pos_left_down  = [-130, -440,257, 91, 0, -1]
pos_right_down = [-200, -430, 257, 91, 0, -1]
pos_right_up   = [-200, -415, 534, 91, 0, -1]
pos_left_up    = [-130, -400,534, 91, 0, -1]

speed = 10  # 速度百分比

# 依次移动（直线运动）
robot.MoveL(desc_pos=pos_left_down,  tool=0, user=0, vel=speed)
robot.MoveL(desc_pos=pos_right_down, tool=0, user=0, vel=speed)
robot.MoveL(desc_pos=pos_right_up,   tool=0, user=0, vel=speed)
robot.MoveL(desc_pos=pos_left_up,    tool=0, user=0, vel=speed)
robot.MoveL(desc_pos=pos_left_down,  tool=0, user=0, vel=speed)  # 闭合
