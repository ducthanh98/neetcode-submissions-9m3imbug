class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        res = [0, 0, 0]

        for a, b, c in triplets:
            # Lọc bỏ triplet vượt ngưỡng
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            
            # Gộp trực tiếp vào res
            res[0] = max(res[0], a)
            res[1] = max(res[1], b)
            res[2] = max(res[2], c)

            # Đủ target rồi thì dừng luôn, khỏi duyệt tiếp
            if res == target:
                return True

        return False