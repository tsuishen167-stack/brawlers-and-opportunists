# Brawlers and Opportunists

**Next mission: save the fleeing type.**
In every version so far, the ones who run away grow at first — then fade out.
Can a rule change keep them alive?

A small Python simulation you run in the terminal.
乱暴者と日和見主義の世界を、ターミナルで何百回も試すシミュレーションです。

## Idea

1000 people compete for food. Each generation,
people are paired at random. A brawler attacks,
and the attacked person survives by chance.

| Group | Share | Behavior |
|---|---|---|
| Native brawler (地元の乱暴者) | 50% | Always attacks. High survival (home advantage). |
| Outsider brawler (よそ者の乱暴者) | 30% | Always attacks. Low survival. |
| Opportunist (日和見主義) | 20% | Mostly runs away. Some are cruel and only attack weak targets. |

Whoever wins a fight gets food and multiplies.
At the end of each generation, the population is reset to 1000.

## Run

```
python3 sim.py
```

No libraries needed. Python 3 only.

## Change the rules

Edit the top of `sim.py`:

- `N`: population size
- `GEN`: number of generations
- `RUNS`: number of simulations
- `SURV`: survival rate when attacked, per group

## Next ideas

- Betrayal and other strategies
- A reason for the outsiders' high death rate

## Sample output

```
30世代後の平均人数
 地元の乱暴者:1000.0人
 よそ者の乱暴者:0.0人
 日和見(逃げる):0.0人
 日和見(冷酷):0.0人
```

After 30 generations, the native brawlers take everything.
Home advantage (75% survival when attacked) decides the world.

## Versions and results

- `sim.py` (v1) — direct multiplication. Natives take all 1000.
- `sim_v2.py` — points decide the next generation. Balance appears at fight cost C ≈ 1.5.
- `sim_v3.py` — opportunists intervene when brawlers pass a limit. Natives 892, cruel opportunists 94.
- `sim_v4.py` — outsiders' survival raised to 0.40. Outsiders still die out at every setting.
- `sim_v5.py` — three types, equal survival (0.5) for all. The balance finally holds:

```
60世代後の平均人数
 乱暴者:431.9人
 日和見(逃げる):0.0人
 日和見(冷酷):568.1人
```

With equal survival, the cruel opportunists — who attack everyone
and also intervene — end up on top. The fleeing type still dies out:
never fighting means never gaining food.
