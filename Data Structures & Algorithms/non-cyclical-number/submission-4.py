class Solution:
    def isHappy(self, n: int) -> bool:
        seen_set = {n}
        new_n = n
        while True:
            new_n = self.process_number(new_n)
            if new_n == 1:
                return True

            if new_n in seen_set:
                return False

            seen_set.add(new_n)
            

    def process_number(self, n: int) -> int:
        result = 0
        temp = n
        for i in range(len(str(n))):
            result += (temp % 10) ** 2
            temp = temp // 10
        return result