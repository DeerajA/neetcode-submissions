class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')': '(',
                    ']': '[',
                    '}': '{'}
        check = []

        if len(s) % 2 == 1:
            return False
        for letter in s:
            if letter in brackets.values():
                check.append(letter)
            elif check and check[-1] == brackets[letter]:
                    check.pop()
            else:
                return False
        if not check:
            return True
        else:
            return False