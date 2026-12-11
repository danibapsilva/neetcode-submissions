class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        if n == 0:
            return True
        m, placed = len(flowerbed), 0
        for i in range(m):
            if flowerbed[i]:
                continue
            left_empty = i == 0 or flowerbed[i - 1] == 0
            right_empty = i == m - 1 or flowerbed[i + 1] == 0
            if left_empty and right_empty:
                flowerbed[i] = 1
                placed += 1
                if placed == n:
                    return True
        return False