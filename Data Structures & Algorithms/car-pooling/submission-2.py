class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        points = []
        for passengers, start, end in trips:
            points.append((start, passengers))
            points.append((end, -passengers))
        
        points.sort()
        curr = 0
        for _, passengers in points:
            curr += passengers
            if curr > capacity:
                return False
        return True
