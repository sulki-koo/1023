def array_cut(numbers, num1, num2):
    return numbers[num1:num2+1]

# print(array_cut([1, 2, 3, 4, 5], 1, 3))

def age_change_display(age):
    age_map = [chr(ord('a') + i) for i in range(10)]
    result = ''
    for num in str(age):
        result += age_map[int(num)]
    return result
    
# print(age_change_display(23))
# print(age_change_display(51))
# print(age_change_display(100))

def largest_numbers(emergency):
    sorted_arr = sorted(emergency, reverse=True)
    rank_map = {num: i+1 for i, num in enumerate(sorted_arr)}
    return [rank_map[num] for num in emergency]

def largest_numbers2(emergency):
    return [sorted(emergency, reverse=True).index(num) + 1 for num in emergency]

# print(largest_numbers([3, 76, 24]))
# print(largest_numbers([1, 2, 3, 4, 5, 6, 7]))
# print(largest_numbers2([30, 10, 23, 6, 100]))

def factor_pairs(n):
    pairs = []
    for i in range(1, n + 1):
        if n % i == 0:
            pairs.append((i, n//i))
    return len(pairs)

print(factor_pairs(20))
print(factor_pairs(100))