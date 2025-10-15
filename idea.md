# Boiled Egg Competitive Programming Problem Ideas

This document describes the evolution of three original problem variants themed around boiling eggs. Each variant increases in algorithmic complexity and is suitable for Codeforces Div2/Div1 contests.

---

## 1️⃣ Egg Timer — Div2A (Easy / Greedy / Sorting)

**Core Idea:**  
- Single pot, one egg at a time.  
- Each egg has a boil time: Soft (5), Medium (8), Hard (11).  
- Goal: Minimize **total waiting time** of all customers.  

**Thought Process:**  
- Initial concept: Serve eggs in the order they arrive → too trivial.  
- Rejected variant: Randomly choosing eggs → non-optimal.  
- Final formulation: Sort eggs by boil time ascending → cumulative sum → minimum total waiting time.  

**Algorithmic Concept:**  
- Sorting + prefix sum.  
- Complexity: O(N log N)

---

## 2️⃣ Multi-Pot Synchronization — Div2C (Medium / Greedy Load Balancing)

**Core Idea:**  
- Multiple pots (K), can cook K eggs in parallel.  
- Each egg has a boil time `T[i]`.  
- Goal: Minimize **total completion time** (makespan).  

**Thought Process:**  
- Initial concept: Use a pot per egg without scheduling → suboptimal.  
- Considered: Exhaustive search → too slow for large N.  
- Final formulation: Greedy scheduling: assign the next egg to the **least-loaded pot**.  

**Algorithmic Concept:**  
- Greedy with priority queue (min-heap).  
- Complexity: O(N log K)

---

## 3️⃣ Soft-Boil Synchronization — Div1B (Hard / Batch Scheduling with Cooldown)

**Core Idea:**  
- Multiple pots (K) and cooldown time (R) after each batch.  
- Each egg has boiling time `T[i]`.  
- Goal: Minimize total completion time considering cooldowns.  

**Thought Process:**  
- Initial concept: Parallelize without cooldown → incorrect.  
- Rejected variant: Cooldown per pot individually → complex but unnecessary.  
- Final formulation: Group eggs in batches of size K, sort descending by time, simulate batches including cooldown.  

**Algorithmic Concept:**  
- Greedy + batch scheduling.  
- Complexity: O(N log N)
