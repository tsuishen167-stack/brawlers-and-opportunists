# ============================================================
# Brawlers and Opportunists - sim.py
# 乱暴者と日和見主義のシミュレーション(サイコロ版)
#
# ルールは単純です。
#  - 2人ずつペアになって、食べ物を争います
#  - 点数が高い人ほど、次の世代にたくさん増えます
#  - 死んだ人は0点で、次の世代に残れません
# ============================================================

import random

# ---------------- 設定(ここだけ変えれば実験できます) ----------------
N = 1000      # 全員の人数
GEN = 60      # 何世代くり返すか
RUNS = 50     # 何回シミュレーションするか
V = 1.0       # 食べ物の価値(取れたら、この点数が入る)
C = 0.6       # 殴り合いのケガの代償(両方が戦うと、この点数を引く)
S = 0.5       # 襲われたとき生き残る確率(全員同じ)

# 介入(乱暴者が増えすぎたら、日和見が止めに入る)
LIMIT = 0.5   # 乱暴者がこの割合を超えたら介入が始まる
K = 2.0       # 圧力の強さ(乱暴者が多いほど介入されやすい)
P = 1.0       # 介入された乱暴者の罰(点数を引く)
I = 0.2       # 介入する側のコスト(少しだけ点数を引く)

# ---------------- 登場する3つのタイプ ----------------
#  "乱" = 乱暴者        : 必ず襲う
#  "逃" = 日和見(逃げる): 戦わない。分け合うだけ
#  "冷" = 日和見(冷酷)  : 襲うこともある。介入もする
NAME = {
    "乱": "乱暴者",
    "逃": "日和見(逃げる)",
    "冷": "日和見(冷酷)",
}
BRAWLER = "乱"          # 乱暴者
OPPORTUNISTS = ("逃", "冷")  # 日和見の2種


def attacks(me, other):
    """自分は相手を襲うか?"""
    if me == "乱":
        return True   # 乱暴者は必ず襲う
    if me == "冷":
        return True   # 冷酷タイプも襲う(生存率が全員同じなので、相手は選ばない)
    return False      # 逃げるタイプは戦わない


def pressure(pop):
    """介入の確率。乱暴者の割合が LIMIT を超えた分だけ上がる"""
    brawlers = sum(1 for x in pop if x == BRAWLER)
    rate = brawlers / len(pop)
    q = (rate - LIMIT) * K
    return min(1.0, max(0.0, q))


def one_generation(pop):
    """1世代ぶん進めて、次の世代の全員を返す"""
    random.shuffle(pop)        # ランダムに並べてペアを作る
    q = pressure(pop)          # この世代の介入の確率
    score = [0.0] * len(pop)   # 全員の点数(はじめは0)

    for i in range(0, len(pop) - 1, 2):
        a, b = pop[i], pop[i + 1]   # ペアの2人

        # --- 介入:日和見が乱暴者に会ったら、止めに入ることがある ---
        a_stops = a in OPPORTUNISTS and b == BRAWLER and random.random() < q
        b_stops = b in OPPORTUNISTS and a == BRAWLER and random.random() < q
        if a_stops or b_stops:
            # 乱暴者は罰(-P)、止めた側も少しコスト(-I)。殺し合いは起きない
            if a_stops:
                score[i] = max(0.05, 1 - I)
                score[i + 1] = max(0.05, 1 - P)
            else:
                score[i] = max(0.05, 1 - P)
                score[i + 1] = max(0.05, 1 - I)
            continue

        # --- ふつうの争い ---
        a_hit = attacks(a, b)   # aはbを襲う?
        b_hit = attacks(b, a)   # bはaを襲う?
        a_dead = b_hit and random.random() > S   # 襲われたら確率で死ぬ
        b_dead = a_hit and random.random() > S

        food_a = 0.0   # aの食べ物の点数
        food_b = 0.0   # bの食べ物の点数
        if a_hit and b_hit:
            # 殴り合い:両方ケガの代償
            food_a = food_b = -C
            if a_dead and not b_dead:
                food_b += V          # bが勝って食べ物を得る
            elif b_dead and not a_dead:
                food_a += V          # aが勝って食べ物を得る
            elif not a_dead:
                food_a += V / 2      # 両方生き残り:半分こ
                food_b += V / 2
        elif a_hit:
            food_a = V   # aが奪う
        elif b_hit:
            food_b = V   # bが奪う
        else:
            food_a = food_b = V / 2   # 両方戦わない:分け合う

        # 死んだ人は0点。生きていたら 1 + 食べ物の点数
        if not a_dead:
            score[i] = max(0.05, 1 + food_a)
        if not b_dead:
            score[i + 1] = max(0.05, 1 + food_b)

    # 点数が高い人ほど、次の世代にたくさん選ばれる
    return random.choices(pop, weights=score, k=N)


def one_run():
    """1回のシミュレーション:最初の顔ぶれから GEN 世代まで"""
    pop = ["乱"] * 800 + ["逃"] * 140 + ["冷"] * 60
    for _ in range(GEN):
        pop = one_generation(pop)
    return pop


# ---------------- 実行 ----------------
total = {k: 0 for k in NAME}
for _ in range(RUNS):
    result = one_run()
    for k in NAME:
        total[k] += result.count(k)

print(f"{GEN}世代後の平均人数({RUNS}回の平均)")
for k in NAME:
    print(f" {NAME[k]}:{total[k] / RUNS:.1f}人")
