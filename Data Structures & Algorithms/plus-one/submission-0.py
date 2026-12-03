class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        ptr = len(digits) - 1
        while ptr >= 0:
            temp_digit = digits[ptr] + carry
            if temp_digit >= 10:
                carry = 1
                temp_digit %= 10
            else:
                carry = 0
            digits[ptr] = temp_digit
            ptr -= 1
        if carry == 1:
            new_list = [1]
            new_list.extend(digits)
            return new_list
        return digits