class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += f"{len(s)}.{s}"
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_arr = []
        while '.' in s:
            len_idx = s.index('.')
            str_length = int(s[0:len_idx])
            s = s[len_idx + 1:]
            decoded_arr.append(s[:str_length])
            s = s[str_length:]
        return decoded_arr
        
