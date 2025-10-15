# run_01
from solution import egg_timer

tests = [
    (3, ['S', 'M', 'H']),
    (5, ['H', 'H', 'S', 'M', 'S']),
    (4, ['M', 'S', 'H', 'S']),
    (1, ['H']),
    (6, ['S', 'S', 'S', 'M', 'H', 'H'])
]

for i, (n, arr) in enumerate(tests, 1):
    print(f"Test {i}: {egg_timer(n, arr)}")
