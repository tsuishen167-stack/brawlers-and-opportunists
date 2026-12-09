# ============================================================
# Brawlers and Opportunists - sim_math.py
# サイコロなし版。運ではなく「平均点」だけで計算します。
#
# 考え方は3ステップだけです。
#  1. 乱暴者が多いほど、介入の圧力が上がる
#  2. 各タイプの「平均点」を出す
#  3. 平均より点が高いタイプが増え、低いタイプが減る
# これを N_STEP 回くり返すと、最後の割合に落ち着きます。
# ============================================================

# ---------------- 設定 ----------------
N_STEP = 200   # 何回くり返すか
V = 1.0        # 食べ物の価値
C = 0.6        # 殴り合いのケガの代償
S = 0.5        # 襲われて生き残る確率
LIMIT = 0.5    # 介入ライン(乱暴者がこの割合を超えたら圧力が上がる)
K = 2.0        # 圧力の強さ
P = 1.0        # 介入された乱暴者の罰
I = 0.2        # 介入する側のコスト

T = ["乱", "逃", "冷"]  # 乱暴者/逃げる/冷酷


def attacks(me, op):
    # 自分が相手を襲うか
    if me == "乱":
        return True
    if me == "冷":
        return op == "逃"  # 弱い相手だけ
    return False


def base(me, op):
    # 介入なしのときの、1回の出会いの平均点
    a = attacks(me, op)
    b = attacks(op, me)
    if a and b:
        # 殴り合い:勝つ場合(0.25)と、両方生き残る場合(0.25)を足す
        win = 0.25 * (1 - C + V)
        draw = 0.25 * (1 - C + V / 2)
        return win + draw
    if a:
        return 1 + V   # 奪う
    if b:
        return S       # 襲われる(生き残った分だけ)
    return 1 + V / 2   # 分け合う


def pay(me, op, q):
    # 介入ありの平均点(qは介入の確率)
    p = base(me, op)
    if me == "乱" and op != "乱":
        # 日和見に介入される:確率qで罰を受ける
        return (1 - q) * p + q * max(0.05, 1 - P)
    if me != "乱" and op == "乱":
        # 自分が介入する側:確率qでコストを払う
        return (1 - q) * p + q * max(0.05, 1 - I)
    return p


# 最初の割合:乱暴者80%、逃げる14%、冷酷6%
x = {"乱": 0.8, "逃": 0.14, "冷": 0.06}

#何回頼んでoutputしてもらっても意味不明
for t in range(N_STEP):
    # ステップ1:圧力qを出す(乱暴者が多いほど強い)
    q = min(1.0, max(0.0, (x["乱"] - LIMIT) * K))

    # ステップ2:各タイプの平均点を出す
    # (相手の割合で重みをつけて、payを全部足す)
    f = {}
    for me in T:
        f[me] = sum(x[op] * pay(me, op, q) for op in T)

    # 全体の平均点
    avg = sum(x[m] * f[m] for m in T)

    # ステップ3:平均より高いタイプは増え、低いタイプは減る
    x = {m: x[m] * f[m] / avg for m in T}

    if t % 20 == 0:
        print(t, {m: round(x[m], 3) for m in T})

print("最後:", {m: round(x[m], 3) for m in T})
