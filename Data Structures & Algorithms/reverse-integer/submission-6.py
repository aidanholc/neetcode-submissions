class Solution:
    def reverse(self, x: int) -> int:
        if x < 10 and x > -10:
            return x
        result = 0
        is_negative = False
        intermediary_num = x
        if x < 0:
            is_negative =  True
            intermediary_num = -1 * x
        max_int = (2**30) + ((2**30) - 1)
        
        # Handle easy cases with no overflow
        while intermediary_num >= 10:
            temp = intermediary_num % 10
            result = (result * 10) + temp
            intermediary_num = intermediary_num // 10
        if result != 0 and max_int / result < 10:
            return 0
        #     print(max_int / result > 10, max_int % result, max_int)

        
        # # On the last number to add, check if overflow will occur
        # print(max_int / result)
        
        temp = intermediary_num % 10
        result = (result * 10) + temp
        return -1 * result if is_negative else result