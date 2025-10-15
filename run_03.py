# run_03
from solution import soft_boil_sync

tests = [
    (5, 2, 3, ['S', 'M', 'H', 'S', 'M']),
    (3, 1, 2, ['H', 'H', 'S']),
    (6, 3, 0, ['S', 'S', 'M', 'H', 'M', 'H']),
    (1, 1, 5, ['S']),
    (8, 2, 4, ['H', 'H', 'H', 'M', 'M', 'S', 'S', 'S'])
]

for i, (n, k, r, arr) in enumerate(tests, 1):
    print(f"Test {i}: {soft_boil_sync(n, k, r, arr)}")
