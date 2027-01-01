import bisect
class TimeMap:

    def __init__(self):
        self.cache = defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.cache[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if not self.cache or not self.cache[key]:
            return ""
        kv = sorted(self.cache[key])
        ind = bisect.bisect_left(kv, timestamp)
        if ind < len(kv) and kv[ind] == timestamp:   # exact match
            return self.cache[key][kv[ind]]
        if ind == 0:                                 # nothing smaller
            return ""
        return self.cache[key][kv[ind-1]] 



