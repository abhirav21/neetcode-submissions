class Solution:
    def longestPalindrome(self, s: str) -> str:

        longest = 0
        longestString = ""

        
        even = False
        if len(s) %2 == 0:
            even = True

        #oddlength
        for idx, i in enumerate(s):
            l = idx
            r = idx
            count = 0
            while l >=0 and r <=len(s)-1:
                if s[l]!=s[r]:
                    break
                count+=1
                if count > longest:
                    # print("in here")
                    # print("s[l:r+1]",s[l:r+1])
                    longestString=s[l:r+1]
                    #print(s[l:r+1])
                    longest = max(longest, count)

                l-=1
                r+=1
                
               

        #print("longestString",longestString)
        #even length
        for idx, i in enumerate(s):
            l = idx
            r = idx+1
            count = 1
            while l >=0 and r <=len(s)-1:
                if s[l]!=s[r]:
                    break
                count+=1
                #print("s---", s[l], s[r])
                if count > longest:
                    # print("in here 2")
                    # print("s[l:r+1]", s[l:r+1])
                    longestString=s[l:r+1]
                    #print(s[l:r+1])
                    longest = max(longest, count)
                l-=1
                r+=1
        return longestString

        

            




                

        