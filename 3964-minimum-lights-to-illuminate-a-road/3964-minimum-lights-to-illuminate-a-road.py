class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage of existing bulbs
        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        coverage = 0
        i = 0

        while i < n:
            coverage += diff[i]

            if coverage > 0:
                i += 1
            else:
                # Install bulb as far right as possible
                pos = min(i + 1, n - 1)

                ans += 1

                # New bulb covers pos-1 to pos+1
                l = max(0, pos - 1)
                r = min(n - 1, pos + 1)

                diff[l] += 1
                diff[r + 1] -= 1

                coverage += 1
                i += 1

        return ans