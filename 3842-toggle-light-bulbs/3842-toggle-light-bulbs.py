class Solution(object):
    def toggleLightBulbs(self, bulbs):
        ans=[]
        for i in range(len(bulbs)):
            if bulbs[i] not in ans:
                ans.append(bulbs[i])
            else:
                ans.remove(bulbs[i])
        return sorted(ans)

        