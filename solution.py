# solution.py
import heapq

# --------------------------------------------------
# 🥚 Div2A — Egg Timer
# --------------------------------------------------

def egg_timer(n, arr):
    time_map = {'S': 5, 'M': 8, 'H': 11}
    boil_times = sorted([time_map[x] for x in arr])
    total, prefix = 0, 0
    for t in boil_times:
        prefix += t
        total += prefix
    return total


# --------------------------------------------------
# 🍳 Div2C — Multi-Pot Synchronization
# --------------------------------------------------

def multi_pot_sync(n, k, arr):
    # If sequence is already times, use directly; else convert chars
    time_map = {'S': 5, 'M': 8, 'H': 11}
    times = [time_map.get(x, x) for x in arr]
    times.sort(reverse=True)

    heap = [0] * k  # pots with current loads
    heapq.heapify(heap)

    for t in times:
        least = heapq.heappop(heap)
        heapq.heappush(heap, least + t)

    return max(heap)


# --------------------------------------------------
# 🧂 Div1B — Soft-Boil Synchronization
# --------------------------------------------------

def soft_boil_sync(n, k, r, arr):
    time_map = {'S': 5, 'M': 8, 'H': 11}
    times = [time_map[x] for x in arr]
    times.sort(reverse=True)

    total_time = 0
    for i in range(0, n, k):
        batch = times[i:i + k]
        batch_time = max(batch)
        total_time += batch_time
        if i + k < n:
            total_time += r  # cooldown after each batch except last
    return total_time


# --------------------------------------------------
# 🧮 CLI Helper
# --------------------------------------------------

if __name__ == "__main__":
    mode = input("Enter mode (A / C / B): ").strip().upper()

    if mode == 'A':
        n = int(input("Enter N: "))
        arr = input("Enter sequence (space-separated S/M/H): ").split()
        print(egg_timer(n, arr))

    elif mode == 'C':
        n, k = map(int, input("Enter N K: ").split())
        arr = input("Enter sequence (space-separated S/M/H): ").split()
        print(multi_pot_sync(n, k, arr))

    elif mode == 'B':
        n, k, r = map(int, input("Enter N K R: ").split())
        arr = input("Enter sequence (space-separated S/M/H): ").split()
        print(soft_boil_sync(n, k, r, arr))
