class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        if not n:
            return True
        m, placed = len(flowerbed), 0
        for i in range(m):
            if flowerbed[i]:
                continue
            left_empty = not i or not flowerbed[i - 1]
            right_empty = i == m - 1 or not flowerbed[i + 1]
            if left_empty and right_empty:
                flowerbed[i], placed = 1, placed + 1
                if placed == n:
                    return True
        return False