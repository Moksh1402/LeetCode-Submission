class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        left=0
        nl=len(needle)-1
        flag=True
        while(left != len(haystack)):
            if needle in haystack:
                if(haystack[left]==needle[0]):
                    right=0
                    while(right != nl):
                        right+=1
                        if(haystack[right+left] == needle[right]):
                            flag=True
                        else:
                            flag=False
                            break
                    if (flag):
                        return left
                    else:
                        left+=1
                else:
                    left+=1
            else:
                return -1

        