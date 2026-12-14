class Solution:
    def isPalindrome(self, s: str) -> bool:
        #"Was it a car or a cat I saw?"
        left_index_pointer, right_index_pointer = 0, len(s) - 1
        
        while left_index_pointer < right_index_pointer:

            while (not self.check(s[left_index_pointer])) and left_index_pointer < right_index_pointer:
                left_index_pointer += 1
            while (not self.check(s[right_index_pointer])) and left_index_pointer < right_index_pointer:
                right_index_pointer -= 1
            
  
            if s[left_index_pointer].lower() == s[right_index_pointer].lower():
                left_index_pointer += 1
                right_index_pointer -= 1
            else:
                return False
        return True

        
    def check(self, i):
        return (ord('A') <= ord(i) <= ord('Z') or 
                ord('a') <= ord(i) <= ord('z') or 
                ord('0') <= ord(i) <= ord('9'))
