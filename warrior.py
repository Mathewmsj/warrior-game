class Warrior:
    def __init__(self, color, warriorType, id, strength):
        self.color = color        # 阵营颜色
        self.type = warriorType   # 类型名（dragon/ninja/iceman/lion/wolf）
        self.id = id              # 武士编号
        self.strength = strength  # 初始生命值，同时也常被当作基础攻击
        self.weapons = []         # 武器名列表（便于狼掠夺时合并）
        self.morale = None        # 龙用：士气
        self.loyalty = None       # 狮用：忠诚
        # 武器与战斗数值
        self.arrows = 0           # 剩余箭数量
        self.bomb = 0             # 炸弹数量
        self.sword = 0            # 剑数量（用于统计展示）
        self.arrowPower = 0       # 箭伤害 R
        self.swordPower = 0       # 当前剑伤害
        self.attack = strength    # 当前攻击力
        self.hp = strength        # 当前生命值

    def damage(self, amount):
        if amount <= 0:           # 非正伤害无影响
            return 0
        self.hp -= amount         # 扣血
        return amount

    def willDie(self, incoming_damage, sword_power=0):
        total_damage = max(0, incoming_damage + sword_power)  # 预测总伤害
        return self.hp - total_damage <= 0                    # 是否致死


class Lion(Warrior):
    def __init__(self, color, id, strength, loyalty):
        super().__init__(color, 'lion', id, strength)  # 继承初始化
        self.loyalty = loyalty                         # 忠诚初值


class Dragon(Warrior):
    def __init__(self, color, id, strength, morale, weapon):
        super().__init__(color, 'dragon', id, strength)
        self.morale = morale
        if weapon:
            self.weapons.append(weapon)                 # 可能的初始武器


class Ninja(Warrior):
    def __init__(self, color, id, strength, weapon1, weapon2):
        super().__init__(color, 'ninja', id, strength)
        if weapon1:
            self.weapons.append(weapon1)
        if weapon2:
            self.weapons.append(weapon2)


class Iceman(Warrior):
    def __init__(self, color, id, strength, weapon):
        super().__init__(color, 'iceman', id, strength)
        if weapon:
            self.weapons.append(weapon)


class Wolf(Warrior):
    def __init__(self, color, id, strength):
        super().__init__(color, 'wolf', id, strength)


# weapon helpers
def weaponNameById(wid):
    # 0->剑 1->炸弹 2->箭 其余返回 None
    if wid == 0:
        return 'sword'
    elif wid == 1:
        return 'bomb'
    elif wid == 2:
        return 'arrow'
    return None
