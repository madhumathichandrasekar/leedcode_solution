class Solution(object):
    def kthDistinct(self, arr, k):
        res = []

        for i in range(len(arr)):
            count = 0

            for j in range(len(arr)):
                if arr[i] == arr[j]:
                    count += 1

            if count == 1:
                res.append(arr[i])

        if len(res) >= k:
            return res[k-1]

        return ""