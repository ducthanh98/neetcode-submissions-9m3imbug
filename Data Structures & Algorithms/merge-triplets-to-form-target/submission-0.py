class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        filter_lists = []

        for triplet in triplets:
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                continue
            filter_lists.append(triplet)
        if len(filter_lists) == 0:
            return False
        res = filter_lists[0]
        for triplet in filter_lists:
            res = [max(triplet[0], res[0]), max(triplet[1], res[1]), max(triplet[2], res[2])]

        return res[0] == target[0] and res[1] == target[1] and res[2] == target[2] 