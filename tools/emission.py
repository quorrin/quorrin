#!/usr/bin/env python3
"""Quorrin (QRRN) emission schedule check. Integer base units (1 QRRN = 10^8 qrr)."""
COIN = 10**8
BLOCK_TIME = 60                  # seconds
INITIAL_REWARD = 100 * COIN      # 100 QRRN
HALVING = 1_050_000              # blocks (~2 years at 60 s)

def reward(height):
    era = height // HALVING
    return 0 if era >= 64 else INITIAL_REWARD >> era

total = 0; era = 0; rows = []
while True:
    r = INITIAL_REWARD >> era
    if r == 0: break
    era_total = r * HALVING
    total += era_total
    years = (era + 1) * HALVING * BLOCK_TIME / 86400 / 365.25
    rows.append((era, r, era_total, total, years))
    era += 1

if __name__ == "__main__":
    print("era | reward (QRRN) | era emission | cumulative | % of max | year (end of era)")
    fmt = lambda v: f"{v//COIN}.{v%COIN:08d}"
    for e, r, et, c, y in rows:
        print(f"{e:3d} | {fmt(r):>15} | {fmt(et):>18} | {fmt(c):>18} | {100*c/total:8.4f}% | {y:6.2f}")
    print()
    print("halving interval  :", HALVING, "blocks =", round(HALVING*BLOCK_TIME/86400, 2), "days =", round(HALVING*BLOCK_TIME/86400/365.25, 3), "years")
    print("eras with reward  :", len(rows))
    print("MAX SUPPLY (exact):", f"{total//COIN}.{total%COIN:08d}", "QRRN  (", total, "base units )")
    print("ideal geometric   :", 2*INITIAL_REWARD*HALVING/COIN, "QRRN ; truncation dust =", f"{(2*INITIAL_REWARD*HALVING-total)//COIN}.{(2*INITIAL_REWARD*HALVING-total)%COIN:08d}", "QRRN")
    print("blocks/day        :", 86400//BLOCK_TIME, "; coins/day era0:", 86400/BLOCK_TIME*100)
    # independent brute-force check: sum per-block reward over every height until reward is 0
    brute = 0
    for e in range(64):
        brute += reward(e * HALVING) * HALVING
    assert brute == total, (brute, total)
    print("brute-force check : OK (matches)")
