# Brawlers and Opportunists

ど素人がギリギリ理解できるコード
(Code a complete beginner can just barely understand.)

**Next mission: save the fleeing type.**
In every version so far, the ones who run away grow at first — then fade out.
Can a rule change keep them alive?

A small Python simulation you run in the terminal.
乱暴者と日和見主義の世界を、ターミナルで何百回も試すシミュレーションです。

## Idea

1000 people compete for food over 60 generations.
Each generation, people are paired at random and points decide
who multiplies into the next generation.

| Group | Start | Behavior |
|---|---|---|
| Brawler (乱暴者) | 800 | Always attacks. |
| Opportunist, fleeing (日和見・逃げる) | 140 | Never fights. Shares food when it can. |
| Opportunist, cruel (日和見・冷酷) | 60 | Attacks everyone, and intervenes against brawlers. |

- Stealing from the gentle pays. Brawler vs brawler costs injuries.
- The dead score zero. Higher points, more children next generation.
- When brawlers pass half the population, opportunists intervene:
  the brawler is punished, the intervener pays a small cost.

## Run

```
python3 sim.py        # the simulation, with dice
python3 sim_math.py   # the same world, no dice — pure averages
```

No libraries needed. Python 3 only.

## Result (50 runs, after 60 generations)

```
60世代後の平均人数
 乱暴者:431.9人
 日和見(逃げる):0.0人
 日和見(冷酷):568.1人
```

With equal survival (0.5) for all, the cruel opportunists end on top.
The fleeing type dies out around generation 38 — not by being killed
(it dies the least of all), but by never earning food.

## Simple math — what one meeting is worth

Average score from one meeting (v5 rules, survival 0.5 for all).
Higher score = more children in the next generation.

| Meeting | Your average score |
|---|---|
| Fighter vs fighter | **0.58** |
| Fighter vs fleeing | **2.0** |
| Fleeing vs fighter | **0.5** |
| Fleeing vs fleeing | **1.5** |
| Cruel vs anyone | Same as fighter — plus the intervention bonus |

The whole story in three lines:

- Fighting is a bad deal (0.58) — that is why brawlers shrink when there are only brawlers.
- Robbing the fleeing is the best deal (2.0) — that is why fighters and the cruel hunt them.
- The fleeing type's good life (1.5) needs other fleeing types — but there are only 140 of them, so most of its meetings are the 0.5 kind. That is the math of why it fades.

## sim_math.py — the same world, no dice

`sim_math.py` skips the dice. Each type's average score is worked out
from the meeting table above, and types with above-average scores grow.

It runs 200 steps and settles at the same ending as the simulation:

```
brawlers 0.628 / fleeing 0.0 / cruel 0.372
```

## Saving the fleeing type (tested)

Give running away a real meaning: when attacked, the fleeing type
escapes completely with probability ESCAPE (no death, no food stolen).

- ESCAPE 0.2 → brawlers 461, fleeing 238, cruel 301 — all three survive
- ESCAPE 0.3 → brawlers 457, fleeing 394, cruel 150 — all three survive
- ESCAPE 0.5 → fleeing takes over (622)

## Change the rules

Edit the top of `sim.py`: `N`, `GEN`, `RUNS`, `V`, `C`,
and the intervention set `LIMIT`, `K`, `P`, `I`.
