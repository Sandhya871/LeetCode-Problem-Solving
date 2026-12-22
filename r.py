'''
def find_largest(*numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest
numbers = list(map(int,input("Enter numbers :").split()))
print(find_largest(*numbers))


def second_lar():
    numbers = list(map(int,input("Enter numbers :").split()))
    largest = numbers[0]
    second_lar = None
    for num in numbers:
        if num > largest :
            second_lar = largest
            largest = num
        elif num < largest and (second_lar is None or num > second_lar):
            second_lar = num
    return second_lar
print(second_lar())
'''
def second_lar():
    numbers = list(map(int,input("Enter numbers :").split()))
    if len(numbers)==0:
        return None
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
'''
def two_sum(numbers, target):
    for i in range(len(numbers)):
        for j in range(, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [i, j]

    return []
print(two_sum([12,23,4,5,6],9))

'''

