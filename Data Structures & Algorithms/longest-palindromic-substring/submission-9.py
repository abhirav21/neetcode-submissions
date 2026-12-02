class Solution:
    def longestPalindrome(self, s: str) -> str:

        longest = 0
        longestString = ""


        #oddlength
        for idx, i in enumerate(s):
            l = idx
            r = idx
            
            while l >=0 and r <=len(s)-1:
                if s[l]!=s[r]:
                    break
                length = r-l+1
                if length > longest:
                    # print("in here")
                    # print("s[l:r+1]",s[l:r+1])
                    longestString=s[l:r+1]
                    #print(s[l:r+1])
                    longest = max(longest, length)

                l-=1
                r+=1
                
               

        #print("longestString",longestString)
        #even length
        for idx, i in enumerate(s):
            l = idx
            r = idx+1
            #count = 1
            while l >=0 and r <=len(s)-1:
                if s[l]!=s[r]:
                    break
                #count+=1
                #print("s---", s[l], s[r])
                length = r-l+1
                if length > longest:
                    # print("in here 2")
                    # print("s[l:r+1]", s[l:r+1])
                    longestString=s[l:r+1]
                    #print(s[l:r+1])
                    longest = max(longest, length)
                l-=1
                r+=1
        return longestString

        

            




                

        