import random

N = 1000     # 全員の人数
GEN = 30     # 何世代やるか
RUNS = 100   # 何回シミュレーションするか

# 襲われたとき生き残る確率
SURV = {
    "地": 0.75,  # 地元(地の利)
    "外": 0.25,  # よそ者
    "逃": 0.50,  # 日和見(逃げる)
    "冷": 0.50,  # 日和見(冷酷)
}
NAME = {
    "地": "地元の乱暴者",
    "外": "よそ者の乱暴者",
    "逃": "日和見(逃げる)",
    "冷": "日和見(冷酷)",
}

def attacks(me, other):
    # 自分が相手を襲うか決める
    if me in ("地", "外"):
        return True  # 乱暴者は必ず襲う
    if me == "冷":
        # 死亡率が高い相手だけ狙う
        return (1 - SURV[other]) >= 0.5
    return False  # 逃げる人は戦わない

def one_gen(pop):
    random.shuffle(pop)  # ランダムに並べる
    nxt = []
    for i in range(0, len(pop) - 1, 2):
        a, b = pop[i], pop[i + 1]
        a_hit = attacks(a, b)  # aがbを襲う?
        b_hit = attacks(b, a)  # bがaを襲う?
        # 襲われた側は確率で死ぬ
        b_dead = a_hit and random.random() > SURV[b]
        a_dead = b_hit and random.random() > SURV[a]
        if not a_dead:
            nxt.append(a)
        if not b_dead:
            nxt.append(b)
        # 相手を倒したら食べ物で増える
        if b_dead and not a_dead:
            nxt.append(a)
        if a_dead and not b_dead:
            nxt.append(b)
    # 人数をNに戻す
    return random.choices(nxt, k=N)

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
