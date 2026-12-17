class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        count = {} 
        best = 0 
        left = 0 
        for right, x in enumerate(fruits):
            count[x] = count.get(x,0)+1 
            while len(count) > 2:
                y = fruits[left]
                count[y] -= 1
                if count[y] == 0: 
                    count.pop(y) 
                left = left + 1 
            best = max(best, right - left + 1) 
        return best