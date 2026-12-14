class Solution:
    def isPalindrome(self, s: str) -> bool:
        #"Was it a car or a cat I saw?"
        left_index_pointer, right_index_pointer = 0, len(s) - 1
        
        while left_index_pointer <= right_index_pointer:
            left_p, right_p = s[left_index_pointer], s[right_index_pointer]

            if self.check(left_p):
                if self.check(right_p):
                    if left_p.lower() == right_p.lower():
                        left_index_pointer += 1
                        right_index_pointer -= 1
                    else:
                        return False
                else:
                    right_index_pointer -= 1
            else:
                left_index_pointer += 1
        return True

        
    def check(self, i):
        return (ord('A') <= ord(i) <= ord('Z') or 
                ord('a') <= ord(i) <= ord('z') or 
                ord('0') <= ord(i) <= ord('9'))
