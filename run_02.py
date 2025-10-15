# run_02
from solution import multi_pot_sync

tests = [
    (5, 2, [5, 8, 11, 4, 9]),
    (6, 3, [7, 2, 9, 5, 4, 6]),
    (4, 2, [1, 2, 3, 4]),
    (7, 3, [10, 2, 3, 5, 7, 8, 6]),
    (3, 1, [5, 8, 2])
]

for i, (n, k, arr) in enumerate(tests, 1):
    print(f"Test {i}: {multi_pot_sync(n, k, arr)}")
