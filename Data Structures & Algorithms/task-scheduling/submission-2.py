class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        max_heap = [-count for count in freq.values()]
        heapq.heapify(max_heap)

        cooldown = deque()
        time = 0

        while cooldown or max_heap:
            #Release tasks whose cooldown has finished
            if cooldown and cooldown[0][1] <= time: # cooldown[0] accesses the entire tuple in queue, cooldown[0][0] accesses the first element of the tuple, cooldown[0][1] accesses the second element of tuple
                count, ready_time = cooldown.popleft()
                heapq.heappush(max_heap, count)

            #Execute the most frequent available task
            if max_heap:
                count = heapq.heappop(max_heap)
                count += 1  #One occurence completed

                #If occurences remain, put the task into cooldown
                if count < 0:
                    cooldown.append((count, time + n + 1))
            
            time += 1
        return time


        
        
        # count = [0] * 26
        # for task in tasks:
        #     count[ord(task) - ord('A')] += 1

        # arr = []
        # for i in range(26):
        #     if count[i] > 0:
        #         arr.append([count[i], i])

        # time = 0
        # processed = []
        # while arr:
        #     maxi = -1
        #     for i in range(len(arr)):
        #         if all(processed[j] != arr[i][1] for j in range(max(0, time-n), time)):
        #             if maxi == -1 or arr[maxi][0] < arr[i][0]:
        #                 maxi = i

        #     time += 1
        #     cur = -1
        #     if maxi != -1:
        #         cur = arr[maxi][1]
        #         arr[maxi][0] -= 1

        #         if arr[maxi][0] == 0:
        #             arr.pop(maxi)
        #     processed.append(cur)

        # return time 
