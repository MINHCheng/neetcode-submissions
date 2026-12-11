class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        for d in range(len(digits)-1, -1, -1):
            if digits[d] + 1 < 10:
                carry = 0
                digits[d]+=1
                break
            else:
                digits[d] = 0
        if carry == 1:
            digits = [1] + digits
        return digits