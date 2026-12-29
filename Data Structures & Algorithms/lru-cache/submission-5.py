class LRUCache:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.queue = []

    def get(self, key: int) -> int:
        if key in self.cache:
            self.queue.remove(key)
            self.queue.append(key)
            return self.cache[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.queue.remove(key)
            self.queue.append(key)
            self.cache[key] = value
        else:
            if len(self.cache) == self.capacity:
                remove_key = self.queue.pop(0)
                self.cache.pop(remove_key)
                self.queue.append(key)
                self.cache[key] = value
            else:
                self.queue.append(key)
                self.cache[key] = value