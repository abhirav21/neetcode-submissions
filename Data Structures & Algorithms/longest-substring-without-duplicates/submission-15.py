class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        l = 0
        longest = 0
        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            longest = max(longest, r - l + 1)
        return longest
      

        # countMap = {}
        # longest = 0
        # l = 0
        # duplicates = 0

        # for r in range(len(s)):
        #     countMap[s[r]] = countMap.get(s[r], 0) + 1
        #     if countMap[s[r]] == 2:
        #         duplicates += 1              # this letter is now repeated

        #     while duplicates > 0:
        #         if countMap[s[l]] == 2:
        #             duplicates -= 1          # removing it fixes the repeat
        #         countMap[s[l]] -= 1
        #         l += 1

        #     longest = max(longest, r - l + 1)

        # return longest
            


            
                
            
            

        





            
        