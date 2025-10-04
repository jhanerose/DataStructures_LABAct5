
def hash_sum_ascii(key, m):
    """Hash by summing ASCII values."""
    return sum(ord(c) for c in key) % m

def hash_polynomial(key, m, base=31):
    """Polynomial rolling hash."""
    h = 0
    for c in key:
        h = (h * base + ord(c)) % m
    return h


# --------------------------
# Chained Hash Table
# --------------------------

class ChainedHashTable:
    def __init__(self, m, hash_func):
        self.m = m                          # table size
        self.hash_func = hash_func          # hash function to use
        self.table = [[] for _ in range(m)] # list of buckets
        self.num_items = 0
        self.collisions = 0

    def insert(self, key, value):
        """Insert key-value pair into hash table."""
        idx = self.hash_func(key, self.m)
        bucket = self.table[idx]

        if len(bucket) > 0:
            self.collisions += 1  # collision if bucket not empty

        # If key already exists, update
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        # Otherwise, insert new key-value pair
        bucket.append((key, value))
        self.num_items += 1

    def get(self, key):
        """Retrieve value by key. Return None if not found."""
        idx = self.hash_func(key, self.m)
        bucket = self.table[idx]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key):
        """Delete key-value pair. Return True if deleted, False otherwise."""
        idx = self.hash_func(key, self.m)
        bucket = self.table[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.num_items -= 1
                return True
        return False

    def load_factor(self):
        """Load factor = items / table size."""
        return self.num_items / self.m

    def bucket_stats(self):
        """Return max bucket size and number of empty buckets."""
        sizes = [len(bucket) for bucket in self.table]
        return max(sizes), sizes.count(0)

    def __str__(self):
        return str(self.table)


# --------------------------
# Demo / Testing
# --------------------------

if __name__ == "__main__":
    SAMPLE_KEYS = [
        'apple', 'banana', 'orange', 'grape', 'melon', 'kiwi', 'mango', 'papaya', 'peach', 'plum',
        'alice', 'bob', 'carol', 'dave', 'eve', 'frank', 'grace', 'heidi', 'ivan', 'judy',
        'key1', 'key2', 'key3', 'key4', 'key5', 'key6', 'key7', 'key8', 'key9', 'key10'
    ]

    # Test with different table sizes
    for m in [17, 29, 10]:
        print(f"\n=== Hash Table (m={m}) using Sum ASCII ===")
        ht1 = ChainedHashTable(m, hash_sum_ascii)
        for key in SAMPLE_KEYS:
            ht1.insert(key, f"value_of_{key}")
        max_bucket, empty_buckets = ht1.bucket_stats()
        print("Load factor:", round(ht1.load_factor(), 2))
        print("Collisions:", ht1.collisions)
        print("Max bucket size:", max_bucket, "Empty buckets:", empty_buckets)

        print(f"\n=== Hash Table (m={m}) using Polynomial Hash ===")
        ht2 = ChainedHashTable(m, hash_polynomial)
        for key in SAMPLE_KEYS:
            ht2.insert(key, f"value_of_{key}")
        max_bucket, empty_buckets = ht2.bucket_stats()
        print("Load factor:", round(ht2.load_factor(), 2))
        print("Collisions:", ht2.collisions)
        print("Max bucket size:", max_bucket, "Empty buckets:", empty_buckets)