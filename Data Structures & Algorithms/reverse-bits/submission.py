class Solution:
    def reverseBits(self, n: int) -> int:
        bit_str_unpadded = format(n, 'b')[::-1]
        bit_str_padded = bit_str_unpadded + ('0' * (32 - len(bit_str_unpadded)))
        return int(bit_str_padded, 2)
