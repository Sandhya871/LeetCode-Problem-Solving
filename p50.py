# Swap 2 Variables

a = int(input("Enter a number :"))
b = int(input("Enter a number :"))
temp = a
a = b
b = temp
print(a,b)


a = int(input("Enter a number :"))
b = int(input("Enter a number :"))
a,b = b,a
print(a,b)

def swap(a,b):
    temp = a
    a = b
    b = temp
    return a,b
a = int(input("Enter a number :"))
b = int(input("Enter a number :"))
print(swap(a,b))


def swap(a,b):
    a,b = b,a
    return a,b
a = int(input("Enter a number :"))
b = int(input("Enter a number :"))
print(swap(a,b))


number = list(map(int,input("Enter 3 number :").split()))
lar = number[0]
for num in number:
    if num > lar:
        lar = num
        num += 1
print(lar)


def lar_num(a,b,c):
    lar = a
    for num in [b,c]:
        if num > lar:
            lar = num
            num += 1
    return lar
a,b,c = list(map(int,input("Enter a number :").split()))
print(lar_num(a,b,c))


number = list(map(int,input("Enter numbers :").split()))
lar = number[0]
second_lar = None
for num in number:
    if num > lar:
        second_lar = lar
        lar = num 
    elif num < lar and (second_lar is None or num > second_lar):
        second_lar = num
print(second_lar)



def second_lar():
    numbers = list(map(int,input("Enter numbers :").split()))
    lar = numbers[0]
    second_lar = None
    for num in numbers:
        if num > lar:
            second_lar = lar
            lar = num
        elif num < lar and (second_lar is None or num > second_lar):
            second_lar = num
    return second_lar
print(second_lar())


def palindrome(word):
    return word == word[::-1]
print(palindrome("madam"))


def co_vowels(text):
    count = 0
    vowels = "aeiou"
    for vowel in text:
        if vowel in vowels:
            count += 1
    return count
print(co_vowels("Rukmani"))


def freq_count(*numbers):
    freq = {}
    for num in numbers:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    return freq
numbers = list(map(int,input("Enter numbers :").split()))
print(freq_count(*numbers))


def tosu(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total
numbers = list(map(int,input("Enter a numbers :").split()))
print(tosu(*numbers))


def to_insert(numbers,index,value):
    if index < 0 or index > len(numbers):
        return numbers
    numbers.append(None)
    for i in range(len(numbers) - 1,index,-1):
        numbers[i] = numbers[i-1]
    numbers[index] = value
    return numbers
print(to_insert([10,20,30,40],2,50))

def to_del(numbers,index):
    if index < 0 or index >= len(numbers):
        return numbers
   
    for i in range(index,len(numbers)-1):
        numbers[i] = numbers[i + 1]
    numbers.pop()
    return numbers
print(to_del([10,20,60,30,40,50],2))


def linear_search(numbers,target):
    for i , num in enumerate(numbers):
        if num == target:
            return i
    return -1
print(linear_search([10,20,30,40,50],30))

def linear_search(numbers,target):
    for i , num in enumerate(numbers):
        if num == target:
            return i
    return -1
print(linear_search([10,20,30,50,60,70],6))


def binary_search(numbers,target):
    left = 0
    right = len(numbers) - 1
    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
print(binary_search([10,20,30,40,50],50))


def remove_duplicates(numbers):
    lst1 = []
    for num in numbers:
        if num not in lst1:
            lst1.append(num)
    return lst1
numbers = list(map(int,input("Enter numbers :").split()))
print(remove_duplicates(numbers))


def remove_duplicates(numbers):
    lst1 = set(numbers)
    return list(lst1)
numbers = list(map(int,input("Enter numbers :").split()))
print(remove_duplicates(numbers))

def are_anagrams(s1,s2):
    if sorted(s1.lower()) ==  sorted(s2.lower()):
        return True
    else:
        return False
s1 = input("Enter text: ")
s2 = input("Enter text: ")
print(are_anagrams(s1,s2))


def are_anagrams(s1,s2):
    dic1 = {}
    dic2 = {}
    for text in s1.lower():
        if text in dic1:
            dic1[text] += 1
        else:
            dic1[text] = 1
    for text in s2.lower():
        if text in dic2:
            dic2[text] += 1
        else:
            dic2[text] = 1

    if dic1 == dic2:
        return True
    else:
        return False
        
s1 = input("Enter text: ")
s2 = input("Enter text: ")
print(are_anagrams(s1,s2))

def reverse_array(numbers):
    left = 0
    right = len (numbers) - 1
    while left < right:
            numbers[left],numbers[right] = (numbers[right],numbers[left])
            left += 1
            right -= 1
    return numbers
print(reverse_array([25,35,4,5,56,6,7,8]))


def first_unique_char(s):
    dic = {}
    if len(s) == 0:
        return None
    for text in s:
        if text in dic:
            dic[text] += 1
        else:
            dic[text] = 1
    for word in s:
        if dic[word] == 1:
            return word
    return None
print(first_unique_char("swiss"))\




def is_palindrome(s):
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
print(is_palindrome("hello"))

def freq_count(numbers):
    freq = {}
    for num in numbers:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    return freq
print(freq_count([12,13,2,4,4,5,5,76]))


def is_duplicate(numbers):
    dupl = set()
    for num in numbers:
        if num in dupli:
            
            return True
        return False
print(is_duplicate([12,13,14,15,15,16]))


def max_sum_subarray(nums, k):
    left = 0
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k,len(nums)):
        window_sum = window_sum - nums[i-k] + nums[i]
        max_sum = max(max_sum,window_sum)
    return max_sum

print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
# Expected: 9

print(max_sum_subarray([2, 3, 4, 1, 5], 2))
# Expected: 7







