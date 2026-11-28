class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        max_pos = {}
        res = []

        for i in range(len(s)):
            max_pos[s[i]] = i
        last_idx = -1
        cur_max = 0
        for i in range(len(s)):
            tmp = max_pos[s[i]]
            if tmp > cur_max:
                cur_max = tmp
            if cur_max == i:
                res.append(cur_max-last_idx)
                last_idx = i

        return res