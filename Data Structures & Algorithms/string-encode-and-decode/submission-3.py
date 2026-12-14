class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string += str(len(word)) + "#" + word
        return encoded_string
        #"5#Hello5#World"

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        num_letters = ""
        index = 0
        while index < len(s):
            letter = s[index]
            if letter == "#":
                word_len = int(num_letters)
                num_letters = ""
                decoded_string.append(s[index+1:index+1+word_len])
                index += word_len + 1
            else:
                num_letters += letter
                index += 1
        return decoded_string

        
