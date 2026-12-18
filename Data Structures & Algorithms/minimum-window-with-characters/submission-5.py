class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""
        
        count_t = Counter(t)
        window = defaultdict(int)
        have, need = 0, len(count_t)
        best, best_len = (0, 0), float('inf')
        l = 0

        for r, c in enumerate(s):
            window[c] += 1
            if window[c] == count_t[c]:
                have += 1

            while have == need:
                if r - l + 1 < best_len:
                    best, best_len = (l, r), r - l + 1
                window[s[l]] -= 1
                if window[s[l]] < count_t[s[l]]:
                    have -= 1
                l += 1
        l, r = best
        return s[l: r+1] if best_len <= len(s) else ""