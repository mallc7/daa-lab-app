import algorithms

def test_exp2():
    # Test Merge Sort Trace
    m_arr, m_trace = algorithms.run_mergesort_trace(['L', 'F', 'S', 'R', 'G', 'C', 'J', 'M'])
    print("Merge Sort Sorted Result:", m_trace[-1] if m_trace else m_arr)
    assert sorted(['L', 'F', 'S', 'R', 'G', 'C', 'J', 'M']) == m_arr, "Merge sort output mismatch"

    # Test Quick Sort Trace
    q_arr, q_trace = algorithms.run_quicksort_trace([-2, 87, -1, -44, -40, -47, 1, -64, 95, 77])
    print("Quick Sort Step count:", len(q_trace))
    
    # Test Benchmarking
    bench_res = algorithms.run_benchmarks(sizes=[100, 500], types=["Integers"])
    print("Benchmarking test success!")
    print("Merge Sort Time (100 ints):", bench_res["Merge Sort"]["time"]["Integers"][100])
    print("Quick Sort Memory (100 ints):", bench_res["Quick Sort"]["memory"]["Integers"][100])

if __name__ == "__main__":
    test_exp2()
