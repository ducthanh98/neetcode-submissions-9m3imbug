class Solution:
    def checkValidString(self, s: str) -> bool:
        left = []
        star = []

        for i in range(len(s)):
            c = s[i]
            if c == "(":
                left.append(i)
            if c == "*":
                star.append(i)
            if c == ")":
                if len(left) > 0:
                    left.pop()
                elif len(star) > 0:
                    star.pop()
                else:
                    print('False because no left no star')
                    return False

        if len(left) > len(star):
            print('False because no left no star')
            return False

        print(left)
        print(star)
        while left and star:
            if left[-1] < star[-1]:
                left.pop()
                star.pop()
            else:
                return False

        return len(left) == 0
        