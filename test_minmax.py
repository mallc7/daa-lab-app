import algorithms

def test_minmax_cases():
    test_cases = [
        [22, 13, -5, 8, 90, 41, 0, 77],
        [100, 45, 12, 89, 234, 1, 99],
        [5],
        [10, 20],
        [-1, -5, -3, -9]
    ]

    for arr in test_cases:
        G, root_id, steps, maximum, minimum = algorithms.run_minmax(arr)
        expected_min = min(arr)
        expected_max = max(arr)
        assert minimum == expected_min, f"Failed min for {arr}: got {minimum}, expected {expected_min}"
        assert maximum == expected_max, f"Failed max for {arr}: got {maximum}, expected {expected_max}"
        print(f"PASS: Array {arr} -> Min: {minimum}, Max: {maximum}, Steps: {len(steps)}")

if __name__ == "__main__":
    test_minmax_cases()
