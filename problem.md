# 1️⃣ Egg Timer — Div2A

## Problem

You run a small egg shop. Each customer orders one egg type:

- S = Soft (5 min)  
- M = Medium (8 min)  
- H = Hard (11 min)  

You have **one pot** and can boil only one egg at a time. Eggs can be boiled in any order. Each customer waits until their egg is ready. Compute the **minimum total waiting time** of all customers.

## Input

- First line: integer N (1 ≤ N ≤ 10^5) — number of orders  
- Second line: N characters (S, M, H) — egg types  

## Output

- Single integer: minimum total waiting time in minutes

---

# 2️⃣ Multi-Pot Synchronization — Div2C

## Problem

You have **K pots** and **N eggs**, each requiring T[i] minutes to boil. You can cook up to K eggs simultaneously (one per pot). After finishing, pots are immediately available. Find the **minimum total completion time** to boil all eggs.

## Input

- First line: N K (1 ≤ N ≤ 10^5, 1 ≤ K ≤ 1000)  
- Second line: N integers T[i] (1 ≤ T[i] ≤ 10^4) — boil times  

## Output

- Single integer: minimum total time in minutes

---

# 3️⃣ Soft-Boil Synchronization — Div1B

## Problem

You have N eggs, K pots, and a cooldown time R seconds after each batch. You can cook **up to K eggs per batch**, and each batch takes **max(T[i] of batch)** seconds. After each batch, pots need **R seconds cooldown** before reuse. Eggs can be scheduled in any order. Find the **minimum total time** to boil all eggs.

## Input

- First line: N K R (1 ≤ N ≤ 10^5, 1 ≤ K ≤ 1000, 0 ≤ R ≤ 10^4)  
- Second line: N integers T[i] (1 ≤ T[i] ≤ 10^4) — boil times in seconds

## Output

- Single integer: minimum total time in seconds
