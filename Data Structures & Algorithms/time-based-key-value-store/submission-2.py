class TimeMap:

    def __init__(self):
        self.hash = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hash:
            self.hash[key] = []
        self.hash[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res=""
        val = self.hash.get(key,[])
        l,r = 0, len(val)-1

        while l <= r:
            mid = (r+l)//2
            v,t = val[mid]
            if t <= timestamp:
                res = v
                l = mid + 1
            else:
                r = mid - 1
        return res

