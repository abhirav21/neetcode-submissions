class Solution:
    def countSubstrings(self, s: str) -> int:


        # def isPalindrome(s):
        #     l = 0
        #     r = len(s)-1
        #     while l<=r:
        #         if s[l]!=s[r]:
        #             return False
        #     return True


        count = 0 
        for idx, i in enumerate(s):
            l = idx 
            r = idx

            while l >= 0 and r <= len(s)-1:
                if s[l]!= s[r]:
                    break
                count += 1
                l-=1
                r+=1
            

        for idx, i in enumerate(s):
            l = idx 
            r = idx+1

            while l >= 0 and r <= len(s)-1:
                if s[l]!= s[r]:
                    break
                count += 1
                l-=1
                r+=1
            
        return count
            





        
        
        