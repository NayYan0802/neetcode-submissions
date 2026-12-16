class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        need = [0] * 26
        window = [0] * 26
        for i in range(n1):                    # 先装满第一个窗口
            need[ord(s1[i]) - ord('a')] += 1
            window[ord(s2[i]) - ord('a')] += 1

        if need == window:
            return True

        for r in range(n1, n2):                # 窗口往右滑
            window[ord(s2[r]) - ord('a')] += 1        # 右边进一个
            window[ord(s2[r - n1]) - ord('a')] -= 1   # 左边出一个
            if need == window:
                return True
        return False