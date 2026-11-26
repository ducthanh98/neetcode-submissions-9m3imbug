class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        c = Counter(hand)
        min_heap = list(c.keys())
        heapq.heapify(min_heap)

        while min_heap:
            start_number = min_heap[0]
            required_count = c.get(start_number,0)
            if required_count == 0:
                heapq.heappop(min_heap)
                continue
            c[start_number] = 0 

            for i in range(1,groupSize):
                start_number += 1
                remain = c.get(start_number,0) - required_count
                c[start_number] = remain
                print('start 2 ','cur' ,c.get(start_number,0), start_number, 'required',required_count, 'remain',remain )

                if remain < 0:
                    return False



        return True