class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = 0
        e = len(s) -1
        while st < e:
            while st<e and not self.alphan(s[st]):
                st +=1
            while e>st and not self.alphan(s[e]):
                e -= 1
            if s[st].lower() != s[e].lower():
                return False
            st +=1
            e -=1 
        return True
    def alphan(self, c):
        return (ord('A')<= ord(c) <= ord('Z') or
                ord('a')<= ord(c) <= ord('z') or
                ord('0')<= ord(c) <= ord('9'))