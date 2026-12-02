class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adj = defaultdict(list)
        for u,v in prerequisites:
            adj[u].append(v)
        BLACK, WHITE, GREY = 0, 1, 2
        courses = [WHITE] * numCourses
        def dfs(course):
            if courses[course] == GREY: 
                return True
            elif courses[course] == BLACK:
                return False

            courses[course] = GREY

            for c in adj[course]:
                if dfs(c):
                    return True
            courses[course] = BLACK
            return False

        for course in range(numCourses):
            if dfs(course):
                return False
        return True
