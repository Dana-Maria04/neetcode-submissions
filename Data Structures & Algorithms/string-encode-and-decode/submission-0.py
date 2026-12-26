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
        