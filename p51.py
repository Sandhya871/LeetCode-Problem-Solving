
# Day 1
def second_lar(numbers):
    largest = numbers[0]
    second_lar = None
    for num in numbers:
        if num > largest:
            second_lar = largest
            largest = num
        elif num < largest and (second_lar is None or num > second_lar):
            second_lar = num
    return second_lar
print(second_lar([22,33,4,45,5,544,65,5]))


# Day 2
def first_unique_char(s):
    dic = {}
    if len(s) == 0:
        return None
    for text in s:
        if text in dic:
            dic[text] += 1
        else:
            dic[text] = 1
    for word in dic:
        if dic[word] == 1:
            return word
    return None
print(first_unique_char("aAbA"))

def find_duplicates(numbers):
    dupli = []
    seen = set()
    for num in numbers:
        if num in seen and num not in dupli:
            dupli.append(num)
        else:
            seen.add(num)
    return dupli
print(find_duplicates([12,12,13,14,14,14,15,15]))



def first_unique_num(numbers):
    dic = {}
    if len(numbers) == 0:
        return None
    for num in numbers:
        if num in dic:
            dic[num] += 1
        else:
            dic[num] = 1
    for num in numbers:
        if dic[num] == 1:
            return num
    return None
print(first_unique_num([12,13,14,12,14,13,31,12,15,16,17,18,16]))

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        dic = {}
        if len(nums) == 0:
            return None
        for num in nums:
            if num in dic:
                dic[num] += 1
            else:
                dic[num] = 1
        for num in nums:
            if dic[num] == 1:
                return num
        return None
sol = Solution()
print(sol.singleNumber([2,2,1]))

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        s = str(x)
        left = 0
        right = len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return False
            else:
                left += 1
                right -= 1
        return True
sol = Solution()
print(sol.isPalindrome((-121)))

class Solution:
    def reverse(self, x: int) -> int:

        is_negative = x < 0
        s = list(str(abs(x)))
        left = 0
        right = len(s) - 1

        while left < right:
            s[left],s[right] = s[right],s[left]
            left += 1
            right -= 1

        result = int("".join(s))

        if is_negative:
            result = -result

        if result < -2 ** 31 or result > 2 ** 31 - 1:
            return 0

        return result
sol = Solution()

print(sol.reverse(123))

class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        result = []
        for i in range(1,n + 1):
            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")
            elif i % 3 == 0:
                result.append("Fizz")
            elif i % 5 == 0:
                result.append("Buzz")
            else:
                result.append(str(i))
        return result
sol = Solution()
print(sol.fizzBuzz(20))

class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 2:
            return None
        count = 0
        for i in range(2,n):
            if n % i == 0:
                return None
            else:
                count += 1
            i += 1
        return count
sol = Solution()
print(sol.countPrimes(10))