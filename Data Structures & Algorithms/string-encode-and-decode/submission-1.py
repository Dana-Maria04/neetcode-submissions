class Solution:

    # use length of the string and # as a delimiter
    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s)) + '#' + s # 'neet' -> '4#neet'
        return encoded_str

    def decode(self, encoded_str: str) -> List[str]:
        # now our input is encoded_string
        decoded_str = []
        i = 0
        
        while i < len(encoded_str):
            end = i # get a pointer to determine the end of the current string - search until it is equal to #
            while encoded_str[end] != "#":
                end += 1
            length = int(encoded_str[i:end])
            decoded_str.append(encoded_str[end + 1 : end + 1 + length])
            new_start = end + 1 + length
            i = new_start
        return decoded_str
    
# Dry run example: encoded_str = "2#hi5#world" (len = 11)
# index: 0 1 2 3 4 5 6 7 8 9 10
# char:  2 # h i 5 # w o r l d
#
# Iter 1 (i = 0):
#   end moves 0 -> 1 ('#')
#   length = int(encoded_str[0:1]) -> 2
#   slice: encoded_str[2:4] -> "hi"
#   i = end + 1 + length = 1 + 1 + 2 -> 4 (points to '5')
#
# Iter 2 (i = 4):
#   end moves 4 -> 5 ('#')
#   length = int(encoded_str[4:5]) -> 5
#   slice: encoded_str[6:11] -> "world"
#   i = end + 1 + length = 5 + 1 + 5 -> 11 (loop ends)
#
# Result: ["hi", "world"]
