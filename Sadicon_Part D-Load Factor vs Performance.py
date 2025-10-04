import matplotlib.pyplot as plt

# -----------------------------
# Dataset (Given)
# -----------------------------
SAMPLE_KEYS = [
    'apple','banana','orange','grape','melon','kiwi','mango','papaya','peach','plum',
    'alice','bob','carol','dave','eve','frank','grace','heidi','ivan','judy',
    'key1','key2','key3','key4','key5','key6','key7','key8','key9','key10'
]

# -----------------------------
# Hash Function Helper
# -----------------------------
def string_hash(s):
    """Simple hash function for strings."""
    return sum(ord(c) for c in s)


# -----------------------------
# Linear Probing Hash Table
# -----------------------------
class LinearProbingHashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.count = 0
        self.collisions = 0
        self.total_probes = 0

    def insert(self, key):
        index = string_hash(key) % self.size
        probes = 1
        while self.table[index] is not None:
            self.collisions += 1
            index = (index + 1) % self.size
            probes += 1
        self.table[index] = key
        self.count += 1
        self.total_probes += probes

    def load_factor(self):
        return self.count / self.size

    def avg_probes(self):
        return self.total_probes / self.count if self.count > 0 else 0


# -----------------------------
# Quadratic Probing Hash Table
# -----------------------------
class QuadraticProbingHashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
        self.count = 0
        self.collisions = 0
        self.total_probes = 0

    def insert(self, key):
        base_index = string_hash(key) % self.size
        i = 0
        probes = 1
        while self.table[(base_index + i * i) % self.size] is not None:
            self.collisions += 1
            i += 1
            probes += 1
        self.table[(base_index + i * i) % self.size] = key
        self.count += 1
        self.total_probes += probes

    def load_factor(self):
        return self.count / self.size

    def avg_probes(self):
        return self.total_probes / self.count if self.count > 0 else 0


# -----------------------------
# Simulation
# -----------------------------
def simulate(table_class, table_size, insert_counts):
    results = []
    for n in insert_counts:
        ht = table_class(table_size)
        for key in SAMPLE_KEYS[:n]:
            ht.insert(key)
        results.append({
            'inserted': n,
            'load_factor': round(ht.load_factor(), 2),
            'collisions': ht.collisions,
            'avg_probes': round(ht.avg_probes(), 2)
        })
    return results


# -----------------------------
# Main Program
# -----------------------------
table_size = 31  # small prime table size for visible collisions
insert_counts = [10, 20, 28]  # gradual increase

linear_results = simulate(LinearProbingHashTable, table_size, insert_counts)
quadratic_results = simulate(QuadraticProbingHashTable, table_size, insert_counts)

# -----------------------------
# Print Results
# -----------------------------
print("\n--- Linear Probing Results ---")
print("Inserts | Load Factor | Collisions | Avg Probes")
for r in linear_results:
    print(f"{r['inserted']:>7} | {r['load_factor']:>11} | {r['collisions']:>10} | {r['avg_probes']:>10}")

print("\n--- Quadratic Probing Results ---")
print("Inserts | Load Factor | Collisions | Avg Probes")
for r in quadratic_results:
    print(f"{r['inserted']:>7} | {r['load_factor']:>11} | {r['collisions']:>10} | {r['avg_probes']:>10}")

# -----------------------------
# Plot Graph
# -----------------------------
plt.figure(figsize=(8, 5))
plt.plot([r['load_factor'] for r in linear_results],
         [r['avg_probes'] for r in linear_results],
         marker='o', label='Linear Probing')
plt.plot([r['load_factor'] for r in quadratic_results],
         [r['avg_probes'] for r in quadratic_results],
         marker='s', label='Quadratic Probing')

plt.xlabel("Load Factor")
plt.ylabel("Average Number of Probes")
plt.title("Load Factor vs Performance")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# Discussion Output
# -----------------------------
print("\nQuestions:")
print("1. Performance begins to degrade noticeably around load factor ≈ 0.7.")
print("   At this point, collisions and probe counts increase significantly.")
print("2. It's recommended to resize the hash table when load factor exceeds 0.7")
print("   to maintain O(1) average performance and prevent clustering.")
