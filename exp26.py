from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            print("❌ Key not found!")
            return -1
        self.cache.move_to_end(key)
        print(f"✅ Accessed: {key} -> {self.cache[key]}")
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            removed = self.cache.popitem(last=False)
            print(f"⚠️ Removed Least Recently Used: {removed}")

    def display(self):
        print("\n📦 Current Cache State:")
        for k, v in self.cache.items():
            print(f"{k} -> {v}")
        print("-" * 30)

def main():
    capacity = int(input("Enter Cache Capacity: "))
    cache = LRUCache(capacity)

    while True:
        print("\n1. Put (Add/Update)")
        print("2. Get (Access)")
        print("3. Display Cache")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == '1':
            key = input("Enter Key: ")
            value = input("Enter Value: ")
            cache.put(key, value)

        elif choice == '2':
            key = input("Enter Key to Access: ")
            cache.get(key)

        elif choice == '3':
            cache.display()

        elif choice == '4':
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    main()