class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        preqMap = defaultdict(list)
        for preq, crse in prerequisites:
            preqMap[crse].append(preq)
        
        def dfs(crse: int, target: int) -> bool:
            if crse == target:
                return True
            if crse in visited:
                return False
            
            visited.add(crse)
            res = False
            for preq in preqMap[crse]:
                res = res or dfs(preq, target)
                
            return res

        res = []
        for preq, crse in queries:
            visited = set()
            res.append(dfs(crse, preq))
        return res