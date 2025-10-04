# open_addressing.py

# --------------------------
# Hash Functions
# --------------------------

def hash_polynomial(key, m, base=31):
    """Polynomial rolling hash."""
    h = 0
    for c in str(key):  # make sure key is string
        h = (h * base + ord(c)) % m
    return h


# --------------------------
# Linear Probing Hash Table
# --------------------------

class LinearProbingHashTable:
    def __init__(self, m, hash_func=hash_polynomial):
        self.m = m
        self.hash_func = hash_func
        self.table = [None] * m
        self.count = 0
        self.collisions = 0
        self.total_probes = 0

    def insert(self, key, value):
        if self.count >= self.m:  # prevent infinite loop
            return False

        idx = self.hash_func(key, self.m)
        probes = 0

        while self.table[idx] is not None and self.table[idx][0] != key:
            self.collisions += 1
            probes += 1
            idx = (idx + 1) % self.m

        self.table[idx] = (key, value)
        self.count += 1
        self.total_probes += probes + 1
        return True

    def get(self, key):
        idx = self.hash_func(key, self.m)
        start = idx
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                return self.table[idx][1]
            idx = (idx + 1) % self.m
            if idx == start:
                break
        return None

    def delete(self, key):
        idx = self.hash_func(key, self.m)
        start = idx
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                self.table[idx] = ("<deleted>", None)
                self.count -= 1
                return True
            idx = (idx + 1) % self.m
            if idx == start:
                break
        return False

    def load_factor(self):
        return self.count / self.m if self.m > 0 else 0


# --------------------------
# Quadratic Probing Hash Table
# --------------------------

class QuadraticProbingHashTable:
    def __init__(self, m, hash_func=hash_polynomial):
        self.m = m
        self.hash_func = hash_func
        self.table = [None] * m
        self.count = 0
        self.collisions = 0
        self.total_probes = 0

    def insert(self, key, value):
        if self.count >= self.m:
            return False

        idx = self.hash_func(key, self.m)
        probes = 0
        i = 0

        while self.table[idx] is not None and self.table[idx][0] != key:
            self.collisions += 1
            probes += 1
            i += 1
            idx = (idx + i * i) % self.m

        self.table[idx] = (key, value)
        self.count += 1
        self.total_probes += probes + 1
        return True

    def get(self, key):
        idx = self.hash_func(key, self.m)
        i = 0
        start = idx
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                return self.table[idx][1]
            i += 1
            idx = (idx + i * i) % self.m
            if idx == start:
                break
        return None

    def delete(self, key):
        idx = self.hash_func(key, self.m)
        i = 0
        start = idx
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                self.table[idx] = ("<deleted>", None)
                self.count -= 1
                return True
            i += 1
            idx = (idx + i * i) % self.m
            if idx == start:
                break
        return False

    def load_factor(self):
        return self.count / self.m if self.m > 0 else 0


# --------------------------
# Experiment Function
# --------------------------

SAMPLE_KEYS = [
    'apple', 'banana', 'orange', 'grape', 'melon', 'kiwi', 'mango',
    'papaya', 'peach', 'plum', 'alice', 'bob', 'carol', 'dave', 'eve',
    'frank', 'grace', 'heidi', 'ivan', 'judy', 'key1', 'key2', 'key3',
    'key4', 'key5', 'key6', 'key7', 'key8', 'key9', 'key10'
]

def measure_probing_performance(table_class, table_size, num_keys):
    table = table_class(table_size)
    limit = min(num_keys, max(1, int(table_size * 0.7)))  # insert up to 70% capacity
    for key in SAMPLE_KEYS[:limit]:
        table.insert(key, key.upper())
    avg_probes = table.total_probes / table.count if table.count > 0 else 0
    return {
        "m": table_size,
        "num_keys": limit,
        "load": table.load_factor(),
        "collisions": table.collisions,
        "avg_probes": avg_probes,
        "high_load": table.load_factor() >= 0.75
    }


# --------------------------
# Main Demo
# --------------------------

if __name__ == "__main__":
    print("\n=== Part C: Open Addressing Performance ===")
    table_sizes = [17, 29, 31]
    insert_counts = [10, 20, 28]

    print("\nLinear Probing Results:")
    print("{:>6} {:>8} {:>10} {:>12} {:>15} {:>10}".format(
        "m", "keys", "load", "collisions", "avg_probes", "high_load"))
    for m in table_sizes:
        for k in insert_counts:
            res = measure_probing_performance(LinearProbingHashTable, m, k)
            print("{:>6} {:>8} {:>10.3f} {:>12} {:>15.3f} {:>10}".format(
                res["m"], res["num_keys"], res["load"], res["collisions"], res["avg_probes"], str(res["high_load"])
            ))

    print("\nQuadratic Probing Results:")
    print("{:>6} {:>8} {:>10} {:>12} {:>15} {:>10}".format(
        "m", "keys", "load", "collisions", "avg_probes", "high_load"))
    for m in table_sizes:
        for k in insert_counts:
            res = measure_probing_performance(QuadraticProbingHashTable, m, k)
            print("{:>6} {:>8} {:>10.3f} {:>12} {:>15.3f} {:>10}".format(
                res["m"], res["num_keys"], res["load"], res["collisions"], res["avg_probes"], str(res["high_load"])
            ))
