class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        START, DELTAS = "0000", (1, -1)
        if START in deadends:
            return -1

        q, visited = deque([START]), set(deadends + [START])
        turns = 0
        while q:
            for _ in range(len(q)):
                combination = q.popleft()
                if combination == target:
                    return turns
                
                for i in range(4): # 4 chars in combination
                    for delta in DELTAS:
                        next_digit = str((int(combination[i]) + delta) % 10)
                        new_combination = combination[:i] + next_digit + combination[i + 1:]
                        if new_combination in visited:
                            continue
                        visited.add(new_combination)
                        q.append(new_combination)

            turns += 1
        return -1