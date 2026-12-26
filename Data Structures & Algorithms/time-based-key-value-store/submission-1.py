class TimeMap:

    def __init__(self):
        self.hash={}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hash:
            self.hash[key] = []
        self.hash[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res=""
        val = self.hash.get(key,[])

        l,r = 0, len(val)-1

        while l<=r:
            m = (r+l)//2
            v,t = val[m]
            if val[m][1] <= timestamp:
                res = v
                l = m +1
            else:
                r = m-1
        return res
