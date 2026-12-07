class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # create graph with adj list
        prereqMap = {i:[] for i in range(numCourses)}
        for course, prereq in prerequisites:
            prereqMap[prereq].append(course)
        
        visited = set()

        def dfs(course):
            if course in visited:
                return False
            if prereqMap[course] == []: # its not a prereq to others, at end
                return True
            visited.add(course)

            for prereqs in prereqMap[course]:
                explore = dfs(prereqs)
                if not explore:
                    return False
            visited.remove(course) # free from path
            prereqMap[course] = [] # set as fully explored
            return True
        for course in range(numCourses):
            explore = dfs(course)
            if explore ==False:
                return False

        return True

        