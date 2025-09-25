from warrior import *  # 引入类型与工具，使 IDE 识别；本文件主要驱动流程
from game import *     # 引入 game 控制器（包含城市/总部与事件推进）


def main():
    # 读第一行（可能一次性或分多行给出 5 个数）
    first = input().strip()                # 原始输入行
    tokens = first.split()                 # 按空格切分
    while len(tokens) < 5:                 # 若不足 5 个，就继续读下一行补齐
        tokens += input().split()
    M, N, R, K, T = map(int, tokens[:5])  # 解析战场参数（见 tests）
    lifeVals = list(map(int, input().split()))  # 五类武士的生命值/成本
    atkVals = list(map(int, input().split()))   # 五类武士的攻击力

    # 将输入映射为内部数据结构
    strengths = {'dragon': lifeVals[0], 'ninja': lifeVals[1], 'iceman': lifeVals[2], 'lion': lifeVals[3], 'wolf': lifeVals[4]}
    attacks   = {'dragon': atkVals[0],  'ninja': atkVals[1],  'iceman': atkVals[2],  'lion': atkVals[3],  'wolf': atkVals[4]}

    # 创建游戏控制器，后续根据时间触发事件
    g = game(M, strengths, n=N, r=R, k=K, t=T, attacks=attacks)
    hour = 0                               # 当前小时
    minute = 0                             # 当前分钟
    while hour * 60 + minute <= T and not g.end:  # 未超时且未结束
        g.hour = hour                      # 写入时间（用于打印）
        g.minute = minute
        if minute == 0:                    # 00：生产
            g.produce()
        elif minute == 5:                  # 05：狮子逃跑
            g.lionEcsape()
        elif minute == 10:                 # 10：行军
            g.march()
        elif minute == 20:                 # 20：产生命元
            g.produceLife()
        elif minute == 30:                 # 30：收集
            g.collect()
        elif minute == 35:                 # 35：射箭
            g.shoot()
        elif minute == 38:                 # 38：用炸弹
            g.useBomb()
        elif minute == 40:                 # 40：战斗
            g.battle()
        elif minute == 50:                 # 50：总部报元素
            g.reportLife()
        elif minute == 55:                 # 55：武器报告
            g.reportWeapons()
        minute += 1                         # 分钟+1
        if minute == 60:                    # 进位到下一小时
            minute = 0
            hour += 1


if __name__ == "__main__":
    main()
