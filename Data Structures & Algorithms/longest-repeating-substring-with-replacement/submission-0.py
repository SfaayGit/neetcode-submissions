class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        best = 0
        left = 0 
        count = {}
        for right, x in enumerate(s):
            count[x] = count.get(x,0)+1 
            while ((right - left + 1 )- max(count.values())) > k:
                y = s[left]
                count[y] -= 1 
                if count[y] == 0:
                    count.pop(y)
                left = left + 1 
            best = max(best, right-left+1)
        return best
