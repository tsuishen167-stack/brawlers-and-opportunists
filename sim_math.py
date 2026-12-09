N_STEP = 200   # 何回くり返すか
V = 1.0        # 食べ物の価値
C = 0.6        # 殴り合いのケガの代償
S = 0.5        # 襲われて生き残る確率
LIMIT = 0.5    # 介入ライン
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
    # 介入なしの平均点
    a = attacks(me, op)
    b = attacks(op, me)
    if a and b:
        # 殴り合い
        win = 0.25 * (1 - C + V)
        draw = 0.25 * (1 - C + V / 2)
        return win + draw
    if a:
        return 1 + V   # 奪う
    if b:
        return S       # 襲われる
    return 1 + V / 2   # 分け合う

def pay(me, op, q):
    # 介入ありの平均点
    p = base(me, op)
    if me == "乱" and op != "乱":
        # 日和見に介入される
        return (1 - q) * p + q * max(0.05, 1 - P)
    if me != "乱" and op == "乱":
        # 自分が介入する側
        return (1 - q) * p + q * max(0.05, 1 - I)
    return p

x = {"乱": 0.8, "逃": 0.14, "冷": 0.06}
#　こっから意味不明
for t in range(N_STEP):
    # 乱暴者が多いほど圧力が強い
    q = min(1.0, max(0.0, (x["乱"] - LIMIT) * K))
    # 各タイプの平均点
    f = {}
    for me in T:
        f[me] = sum(x[op] * pay(me, op, q) for op in T)
    avg = sum(x[m] * f[m] for m in T)
    # 平均より高いタイプが増える
    x = {m: x[m] * f[m] / avg for m in T}
    if t % 20 == 0:
        print(t, {m: round(x[m], 3) for m in T})

print("最後:", {m: round(x[m], 3) for m in T})
