class Solution:
    def appealSum(self, s):
        last = {}
        ans = 0
        n = len(s)

        for i in range(n):
            prev = last.get(s[i], -1)

            ans += (i - prev) * (n - i)

            last[s[i]] = i

        return ans