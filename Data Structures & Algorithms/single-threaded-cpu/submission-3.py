from collections import deque
import heapq
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        waiting = []
        tasks = [(e, p, idx) for idx, (e, p) in enumerate(tasks)]
        tasks = sorted(tasks, key = lambda x: x[0])
        queue = []
        i, n = 0, len(tasks)
        time = tasks[0][0]
        res = []
        while queue or i < n:
            while i < n and tasks[i][0] <= time:
                heapq.heappush(queue, (tasks[i][1], tasks[i][2]))
                i += 1

            if queue:
                process, idx = heapq.heappop(queue)
                res.append(idx)
                time += process
            else:
                time = tasks[i][0]

        return res

        

