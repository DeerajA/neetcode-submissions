class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')': '(',
                    ']': '[',
                    '}': '{'}
        check = []

        for letter in s:
            if letter in brackets.values():
                check.append(letter)
            elif check and check[-1] == brackets[letter]:
                    check.pop()
            else:
                return False
                
        return True if not check else False