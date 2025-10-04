# hash_analysis.py
import statistics
import csv
from typing import List, Callable

SAMPLE_KEYS = [
    'apple', 'banana', 'orange', 'grape', 'melon', 'kiwi', 'mango', 'papaya', 'peach', 'plum',
    'alice', 'bob', 'carol', 'dave', 'eve', 'frank', 'grace', 'heidi', 'ivan', 'judy',
    'key1', 'key2', 'key3', 'key4', 'key5', 'key6', 'key7', 'key8', 'key9', 'key10'
]

def hash_sum_ascii(key: str, m: int) -> int:
    return sum(ord(c) for c in key) % m

def hash_polynomial(key: str, m: int, base: int = 31) -> int:
    h = 0
    for c in key:
        h = (h * base + ord(c)) % m
    return h

def analyze_distribution(hash_func: Callable[[str, int], int],
                        keys: List[str],
                        m: int,
                        name: str) -> List[int]:
    buckets = [0] * m
    for key in keys:
        idx = hash_func(key, m)
        buckets[idx] += 1

    print(f"\n{name} (m={m}) Distribution:")
    for i, count in enumerate(buckets):
        print(f"Bucket {i}: {count}")

    mean = statistics.mean(buckets)
    # population stdev is fine for distribution measurement
    stdev = statistics.pstdev(buckets)
    print(f"Max bucket size: {max(buckets)}, Empty buckets: {buckets.count(0)}")
    print(f"Mean: {mean:.3f}, StdDev: {stdev:.3f}")
    return buckets

def save_csv(buckets: List[int], filename: str):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["bucket", "count"])
        writer.writerows(enumerate(buckets))

# Optional plotting (requires matplotlib)
def plot_distribution(buckets: List[int], title: str, m: int):
    try:
        import matplotlib.pyplot as plt
    except Exception as e:
        print("matplotlib not available:", e)
        return
    plt.figure()
    plt.bar(range(len(buckets)), buckets)
    plt.xlabel("Bucket index")
    plt.ylabel("Count")
    plt.title(f"{title} (m={m})")
    plt.tight_layout()
    plt.show()

def main():
    table_sizes = [17, 29, 31]
    for m in table_sizes:
        # Sum ASCII
        buckets_sum = analyze_distribution(hash_sum_ascii, SAMPLE_KEYS, m, "Sum ASCII Hash")
        save_csv(buckets_sum, f"distribution_sum_m{m}.csv")
        # Polynomial hash (wrap to fit analyze_distribution signature)
        poly_func = lambda k, mm, base=31: hash_polynomial(k, mm, base)
        buckets_poly = analyze_distribution(poly_func, SAMPLE_KEYS, m, "Polynomial Hash (base=31)")
        save_csv(buckets_poly, f"distribution_poly_m{m}.csv")

        # Optional: show plots (uncomment if you want visual)
        # plot_distribution(buckets_sum, "Sum ASCII Hash", m)
        # plot_distribution(buckets_poly, "Polynomial Hash (base=31)", m)

if __name__ == "__main__":
    main()
