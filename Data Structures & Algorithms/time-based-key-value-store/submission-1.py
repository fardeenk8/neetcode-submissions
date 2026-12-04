class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.store.get(key, [])

        low = 0
        high = len(values) - 1

        while low <= high:
            mid = (low + high) // 2
            ts, val = values[mid]

            if ts <= timestamp:
                res = val
                low = mid + 1
            else:
                high = mid - 1
        return res

