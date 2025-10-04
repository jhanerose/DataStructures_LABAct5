# Part E – Hashing Applications
# Chained Hash Table Implementation

SAMPLE_KEYS = [
    'apple','banana','orange','grape','melon','kiwi','mango','papaya','peach','plum',
    'alice','bob','carol','dave','eve','frank','grace','heidi','ivan','judy',
    'key1','key2','key3','key4','key5','key6','key7','key8','key9','key10'
]

# -------------------------------
# Hash Table using Separate Chaining
# -------------------------------
class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]
        self.count = 0
        self.collisions = 0

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]

        # Check if key already exists (update)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        # New insert
        if len(bucket) > 0:
            self.collisions += 1  # collision if bucket already has an item
        bucket.append((key, value))
        self.count += 1

    def get(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        for k, v in bucket:
            if k == key:
                return v
        return None  # Key not found

    def load_factor(self):
        return self.count / self.size

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"Bucket {i}: {bucket}")


# -------------------------------
# Build a Mini English → Filipino Dictionary
# -------------------------------
mini_dict = HashTable(size=10)

# Insert key-value pairs
pairs = {
    'apple': 'mansanas',
    'banana': 'saging',
    'orange': 'kahel',
    'grape': 'ubas',
    'mango': 'mangga',
    'melon': 'melon',
    'peach': 'melokoton',
    'plum': 'seresa',
    'kiwi': 'kiwi',
    'papaya': 'papaya'
}

for k, v in pairs.items():
    mini_dict.insert(k, v)

# Display hash table
print("=== Custom Hash Table (Chaining) ===")
mini_dict.display()
print(f"\nLoad Factor: {mini_dict.load_factor():.2f}")
print(f"Collisions: {mini_dict.collisions}\n")

# -------------------------------
# Test lookups
# -------------------------------
print("Successful Lookup:")
print("apple →", mini_dict.get('apple'))
print("mango →", mini_dict.get('mango'))

print("\nUnsuccessful Lookup:")
print("dragonfruit →", mini_dict.get('dragonfruit'))

# -------------------------------
# Update values
# -------------------------------
print("\nUpdating 'mango' to 'hinog na mangga'...")
mini_dict.insert('mango', 'hinog na mangga')
print("Updated mango →", mini_dict.get('mango'))

# -------------------------------
# Comparison with Python dict
# -------------------------------
print("\n=== Python Built-in dict Comparison ===")
builtin_dict = dict(pairs)

print("Successful Lookup:", builtin_dict.get('apple'))
print("Unsuccessful Lookup:", builtin_dict.get('dragonfruit'))
builtin_dict['mango'] = 'hinog na mangga'
print("Updated mango →", builtin_dict['mango'])

print("\nComparison Summary:")
print("- Python dict automatically resizes when load factor is high.")
print("- Python dict is highly optimized in C and uses open addressing internally.")
print("- Custom hash table lacks automatic resizing and advanced collision handling.")
print("- Our version helps understand how hashing works under the hood.")
