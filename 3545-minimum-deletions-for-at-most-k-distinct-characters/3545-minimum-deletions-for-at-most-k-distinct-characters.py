class Solution(object):
    def minDeletion(self, s, k):
        from collections import Counter

        freq = sorted(Counter(s).values())

        if len(freq)<=k:
            return 0

        return sum(freq[:len(freq)-k])