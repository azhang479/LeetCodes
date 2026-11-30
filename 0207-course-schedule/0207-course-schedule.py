class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        #Connect all the points in a graph
        #If there are any cycles, then it cannot be completed

        #Stick all pre requisites into dictionaries (course: pre-reqs) for fast lookup
        #For each course, check all the prereqs and prereqs of those using DFS and a visited set
        #O(n) time to construct the original dict, O(n) time to go through all courses, O(n) time for each one so O(n^2) total, and O(n) space
        #We can also prune branches we've already searched
        if numCourses == 1:
            return True
        if prerequisites == []:
            return True
        preReqs = {}
        checked = set()
        def DFS(currVisited, current):
            #For each course in the preReqs
            #If course was already visited in this loop, then impossible
            for course in preReqs.get(current, []):
                if course in checked:
                    continue
                if course in currVisited:
                    return False
                currVisited.add(course)
                if DFS(currVisited, course) == False:
                    return False
                currVisited.remove(course)
            #all preReqs of this course have been checked
            checked.add(current)
            return True

        for course in prerequisites: 
            preReqs[course[0]] = preReqs.get(course[0], []) + [course[1]]
        
        print(preReqs)
        #For every course with prereqs, search up the preReqs
        for course in preReqs:
            if DFS(set([course]), course) == False:
                return False

        return True

