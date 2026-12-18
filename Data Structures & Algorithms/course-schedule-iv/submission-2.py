class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = defaultdict(list)
        for preq, crse in prerequisites:
            adj[crse].append(preq)
        
        def dfs(crse: int) -> set[int]:
            if crse not in preqMap:
                preqMap[crse] = set()
                for preq in adj[crse]:
                    preqMap[crse] |= dfs(preq)
                preqMap[crse].add(crse)
            return preqMap[crse]
        
        preqMap = {}
        for crse in range(numCourses):
            dfs(crse)

        res = []
        for u, v in queries:
            res.append(u in preqMap[v])
        return res