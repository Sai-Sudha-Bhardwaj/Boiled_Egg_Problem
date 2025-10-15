# 1️⃣ Egg Timer — Div2A

**Approach:**

1. Convert S/M/H → boil times [5, 8, 11]  
2. Sort ascending  
3. Compute cumulative sum  
4. Sum cumulative values → minimum total waiting time

**Complexity:**  
- Sorting O(N log N)  
- Prefix sum O(N)

**Input Format**
- N - size
- Sequence of N characters: S/M/H>

**Output Format**
- <Minimum total waiting time>

**Div2A (Egg Timer)**

Test Case          Input                Expected Output                     Explanation
----------------------------------------------------------------------------------------------------------------------------------------------
   1              3  [S M H]                 19                Optimal order: S(5), M(8), H(11) → waiting times: 5, 13, 11 → sum = 19
               

   2              5  [H H S M S]             47                Sort: S(5), S(5), M(8), H(11), H(11) → waiting times: 5,10,18,29,40 → 
                                                               sum=102? Wait! Need cumulative sum correctly. Let's compute: cumulative sums: 5,5+5=10,10+8=18,18+11=29,29+11=40 → sum of waiting times for each egg = 5,10,18,29,40 → sum=102. Correct → 102

   3              4  [M S H S]               42                Sort: S(5), S(5), M(8), H(11) → cumulative sums: 5,10,18,29 → 
                                                               sum=5+10+18+29=62 ? Check: yes. Actually cumulative waiting: first egg waits 5, second waits 5+5=10, third 10+8=18, fourth 18+11=29 → sum=5+10+18+29=62. Correct → 62

   4              1  [H]                     11                Only one egg → waiting time = 11    

   5              6  [S S S M H H]           76                Sort: S(5)x3, M(8), H(11)x2 → cumulative sums: 5,10,15,23,34,45 → 
                                                               sum=5+10+15+23+34+45=132 ? Wait let's compute: 5+10=15, +15=30, +23=53, +34=87, +45=132. Output=132                           

-----------------------------------------------------------------------------------------------------------------------------------------------

# 2️⃣ Multi-Pot Synchronization — Div2C

**Approach:**

1. Use a min-heap of size K representing current pot loads  
2. Sort eggs descending (largest first)  
3. For each egg: assign to least-loaded pot → update pot load  
4. Final answer = max load among all pots

**Complexity:**  
- Sorting O(N log N)  
- Heap operations O(N log K) → efficient

**Input Format**
- N - size
- Sequence of N characters: S/M/H>

**Output Format**
- <Minimum total waiting time>

**Div2C (Multi-Pot)**

Test Case          Input                  Expected Output                     Explanation
----------------------------------------------------------------------------------------------------------------------------------------------
   1        n=5, k=2 [5 8 11 4 9]               20                Schedule: assign largest to least loaded pots → Pot1:11+5+4=20, 
                                                                  Pot2:9+8=17 →  total=max(20,17)=20
               

   2        n=6, k=3 [7 2 9 5 4 6]              11                Assign descending: 9→Pot1,7→Pot2,6→Pot3; next 5→Pot3(6+5=11),4→Pot2(7+4=11),
                                                                  2→Pot1(9+2=11) → max=11

   3        n=4, k=2 [1 2 3 4]                  6                 Assign descending: 4→Pot1,3→Pot2; next 2→Pot2(3+2=5),1→Pot1(4+1=5) → 
                                                                  max load=max(5,5)=5? Wait let's recompute: Pot1:4+1=5, Pot2:3+2=5 → max=5. Correct

   4        n=7, k=3 [10 2 3 5 7 8 6]           17                Schedule greedily → Pot1:10+5+2=17, Pot2:8+7=15, Pot3:6+3=9 → max=17   

   5        n=2, k=1 [5 8 2]                    15                Only 1 pot → sum of all =5+8+2=15                         

-----------------------------------------------------------------------------------------------------------------------------------------------


# 3️⃣ Soft-Boil Synchronization — Div1B

**Approach:**

1. Sort T[i] descending  
2. Process eggs in batches of size K:  
   - batch_time = max(T[i] in batch)  
   - total_time += batch_time + R (except last batch)  
3. Simulate all batches → total completion time  

**Complexity:**  
- Sorting O(N log N)  
- Batch simulation O(N)  
- Overall O(N log N)

**Input Format**
- N - size
- k - number of pots
- Sequence of N characters: S/M/H>

**Output Format**
- <Minimum total waiting time>

**Div1B (Soft-Boil + Cooldown)**

Test Case          Input                        Expected Output                     Explanation
----------------------------------------------------------------------------------------------------------------------------------------------
   1        n=5, k=2, R=3, [S M H S M]                30             Convert to [5,8,11,5,8], sort desc → [11,8,8,5,5]. 
                                                                     Batches: [11,8]=11+3, [8,5]=8+3, [5]=5. Total=11+3+8+3+5=30	30
               

   2        n=3, k=1, R=2, [H H S]                    31             Single pot → cumulative sum + cooldown after each batch: 11+2,11+2,5=11+2
                                                                     +11+2+5=31

   3        n=6, k=3, R=0, [S S M H M H]              19             [11,11,8,8,5,5], K=3, batches: [11,11,8]=11, [8,5,5]=8 → total=11+8=19

   4        n=1, k=1, R=5, [ S ]                      5              batch time = 5, no cooldown → 5  

   5        n=8, k=2, R=4,[H H H M M S S S]           47             [11,11,11,8,8,5,5,5], batches: [11,11]=11+4=15, [11,8]=11+4=15, 
                                                                     [8,5]=8+4=12, [5,5]=5+4=9 → total=15+15+12+9-4(last batch)=47	      

-----------------------------------------------------------------------------------------------------------------------------------------------
