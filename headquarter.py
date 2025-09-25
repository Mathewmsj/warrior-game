from warrior import *  # 导入所有武士类型与工具
from warrior import weaponNameById  # 根据编号返回武器名


class Headquarter:
    def __init__(self, color, life, strengths, arrowPower=0, attacks=None):
        self.color = color  # 'red' 或 'blue'
        self.life = life  # 当前总部生命元总量
        self.strengths = strengths  # 各类型武士的生命元消耗 dict
        self.arrowPower = arrowPower  # 箭伤害 R
        self.attacks = attacks or {}  # 各类型武士攻击力字典（缺省时用生命值代替）
        if color == "red":  # 红方的生产顺序
            self.order = ['iceman', 'lion', 'wolf', 'ninja', 'dragon']
        else:  # 蓝方的生产顺序
            self.order = ['lion', 'dragon', 'ninja', 'iceman', 'wolf']
        self.idx = 0  # 轮到的生产类型索引
        self.count = {t: 0 for t in ['dragon', 'ninja', 'iceman', 'lion', 'wolf']}  # 各类型生产计数
        self.id = 1  # 下一个出生武士的全局编号
        self.stopped = False  # 是否已宣布停止
        self.warriors = []  # 保存生产出的武士对象（用于报表）

    def _fmt_time(self, hour):
        return f"{hour:03d}:00"  # 固定格式 HHH:00

    def produce(self, hour):
        if self.stopped:  # 已停止则直接返回停止行
            return f"{self._fmt_time(hour)} {self.color} headquarter stops making warriors"

        tried = 0  # 本小时尝试次数（最多 5 种）
        while tried < 5:
            wtype = self.order[self.idx]  # 当前尝试的类型
            strength = self.strengths[wtype]  # 该类型需要的生命元
            if strength <= self.life:  # 能负担就生产
                self.life -= strength  # 扣除生命元
                wid = self.id  # 分配ID
                self.id += 1
                self.count[wtype] += 1  # 类型计数+1

                extra = None  # 可能的第二行输出
                if wtype == 'dragon':  # 龙：1件武器 + 士气
                    wid3 = wid % 3
                    wname = weaponNameById(wid3)
                    morale = 0.0 if strength == 0 else self.life / strength
                    wobj = Dragon(self.color, wid, strength, morale, wname)
                    wobj.attack = self.attacks.get('dragon', strength)
                    wobj.hp = strength
                    wobj.alive = True
                    if wname == 'arrow':
                        wobj.arrows = 3
                        wobj.arrowPower = self.arrowPower
                    elif wname == 'bomb':
                        wobj.bomb = 1
                    elif wname == 'sword':
                        sp = int(wobj.attack * 0.2)
                        if sp > 0:
                            wobj.sword = 1
                            wobj.swordPower = sp
                    extra = f"Its morale is {morale:.2f}"
                elif wtype == 'ninja':  # 忍者：两件武器
                    w1 = weaponNameById(wid % 3)
                    w2 = weaponNameById((wid + 1) % 3)
                    wobj = Ninja(self.color, wid, strength, w1, w2)
                    wobj.attack = self.attacks.get('ninja', strength)
                    wobj.hp = strength
                    wobj.alive = True
                    for ww in (w1, w2):
                        if ww == 'arrow':
                            wobj.arrows += 3
                            wobj.arrowPower = self.arrowPower
                        elif ww == 'bomb':
                            wobj.bomb += 1
                        elif ww == 'sword':
                            sp = int(wobj.attack * 0.2)
                            if sp > 0:
                                wobj.sword += 1
                                wobj.swordPower += sp
                elif wtype == 'iceman':  # 冰人：一件武器
                    wname = weaponNameById(wid % 3)
                    wobj = Iceman(self.color, wid, strength, wname)
                    wobj.attack = self.attacks.get('iceman', strength)
                    wobj.hp = strength
                    wobj.alive = True
                    if wname == 'arrow':
                        wobj.arrows = 3
                        wobj.arrowPower = self.arrowPower
                    elif wname == 'bomb':
                        wobj.bomb = 1
                    elif wname == 'sword':
                        sp = int(wobj.attack * 0.2)
                        if sp > 0:
                            wobj.sword = 1
                            wobj.swordPower = sp
                elif wtype == 'lion':  # 狮子：记录忠诚
                    wobj = Lion(self.color, wid, strength, self.life)
                    wobj.attack = self.attacks.get('lion', strength)
                    wobj.hp = strength
                    wobj.alive = True
                    extra = f"Its loyalty is {self.life}"
                else:  # wolf
                    wobj = Wolf(self.color, wid, strength)
                    wobj.attack = self.attacks.get('wolf', strength)
                    wobj.hp = strength
                    wobj.alive = True

                self.warriors.append(wobj)  # 保存对象
                base = f"{self._fmt_time(hour)} {self.color} {wtype} {wid} born"  # 第一行
                self.idx = (self.idx + 1) % 5  # 轮转到下一个类型
                return base + ("\n" + extra if extra else "")  # 返回字符串（可能包含第二行）

            self.idx = (self.idx + 1) % 5  # 当前类型不行就换下一个
            tried += 1

        self.stopped = True  # 五种都不行则停止
        return f"{self._fmt_time(hour)} {self.color} headquarter stops making warriors"
