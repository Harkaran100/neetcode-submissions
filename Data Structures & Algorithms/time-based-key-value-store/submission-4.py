class TimeMap:

    def __init__(self):
        self.hashMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        pair = tuple((timestamp,value))
        if key not in self.hashMap:
            self.hashMap[key] = []
        self.hashMap[key].append(pair)

    def get(self, key: str, timestamp: int) -> str:
        
        # check if key doesnt exist
        if key not in self.hashMap:
            return ""
        # since key exists and values are sorted find highest val <= timestamp
        left = 0
        right = len(self.hashMap[key]) -1
        maxFound = ""

        while right >= left:
            mid = (left + right) // 2
            if self.hashMap[key][mid][0] > timestamp:
                right = mid -1
            else:
                maxFound = self.hashMap[key][mid][1]
                left = mid + 1
        return maxFound
            



    
    
    
    #im thinking hashmap in a value of a hashMap

    # for get we have 2 options either a key exists with timestamp less then whats asked
    # in which case return the highest timestamp val

    #else return ""
        
