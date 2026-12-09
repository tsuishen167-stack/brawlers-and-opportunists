import random

N = 1000     # 全員の人数
GEN = 60     # 何世代やるか
RUNS = 50    # 何回シミュレーションするか
V = 1.0      # 食べ物の価値
C = 0.6      # 殴り合いのケガの代償
LIMIT = 0.5  # 乱暴者の割合の介入ライン
K = 2.0      # 圧力の強さ
P = 1.0      # 介入された乱暴者の罰
I = 0.2      # 介入する側のコスト

SURV = {
    "地": 0.75,  # 地元の乱暴者(地の利)
    "外": 0.40,  # よそ者の乱暴者
    "逃": 0.40,  # よそ者の日和見(逃げる)
    "冷": 0.40,  # よそ者の日和見(冷酷)
}
NAME = {
    "地": "地元の乱暴者",
    "外": "よそ者の乱暴者",
    "逃": "よそ者の日和見(逃げる)",
    "冷": "よそ者の日和見(冷酷)",
}
BR = ("地", "外")  # 乱暴者
OP = ("逃", "冷")  # 日和見

def attacks(me, other):
    # 自分が相手を襲うか決める
    if me in BR:
        return True  # 乱暴者は必ず襲う
    if me == "冷":
        # 死にやすい相手だけ狙う
        return (1 - SURV[other]) >= 0.5
    return False  # 逃げる人は戦わない

def pressure(pop):
    # 乱暴者が多いほど圧力が強い
    r = sum(1 for x in pop if x in BR) / len(pop)
    return min(1.0, max(0.0, (r - LIMIT) * K))

def one_gen(pop):
    random.shuffle(pop)  # ランダムに並べる
    q = pressure(pop)  # 介入する確率
    w = [0.0] * len(pop)  # 点数
    for i in range(0, len(pop) - 1, 2):
        a, b = pop[i], pop[i + 1]
        # 日和見が乱暴者に会ったら介入するか
        a_in = a in OP and b in BR
        b_in = b in OP and a in BR
        a_in = a_in and random.random() < q
        b_in = b_in and random.random() < q
        if a_in or b_in:
            # 介入:乱暴者に罰、日和見にコスト
            fa, fb = (-I, -P) if a_in else (-P, -I)
            w[i] = max(0.05, 1 + fa)
            w[i + 1] = max(0.05, 1 + fb)
            continue  # 殺し合いは起きない
        ah = attacks(a, b)  # aがbを襲う?
        bh = attacks(b, a)  # bがaを襲う?
        a_dead = bh and random.random() > SURV[a]
        b_dead = ah and random.random() > SURV[b]
        fa = fb = 0.0
        if ah and bh:
            # 殴り合い:ケガの代償
            fa = fb = -C
            if a_dead and not b_dead:
                fb += V
            elif b_dead and not a_dead:
                fa += V
            elif not a_dead:
                fa += V / 2
                fb += V / 2
        elif ah:
            fa = V  # aが奪う
        elif bh:
            fb = V  # bが奪う
        else:
            fa = fb = V / 2  # 分け合う
        if not a_dead:
            w[i] = max(0.05, 1 + fa)
        if not b_dead:
            w[i + 1] = max(0.05, 1 + fb)
    # 点数が高い人ほど次世代に増える
    return random.choices(pop, weights=w, k=N)

def one_run():
    pop = ["地"] * 500 + ["外"] * 300
    pop += ["逃"] * 140 + ["冷"] * 60
    for _ in range(GEN):
        pop = one_gen(pop)
    return pop

total = {k: 0 for k in NAME}
for _ in range(RUNS):
    pop = one_run()
    for k in NAME:
        total[k] += pop.count(k)

print(f"{GEN}世代後の平均人数")
for k in NAME:
    print(f" {NAME[k]}:{total[k] / RUNS:.1f}人")
