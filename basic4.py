def remove_ch(my_string, letter):
    result = ''
    for ch in my_string:
        if(ch != letter):
            result += ch
    return result

# print(remove_ch("abcdef", "f"))
# print(remove_ch("BCBdbe", "B"))

def angle_class(angle):
    if 0 < angle < 90:
        return 1
    elif angle == 90:
        return 2
    elif 90 < angle < 180:
        return 3
    elif angle == 180:
        return 4

# print(angle_class(70))
# print(angle_class(91))
# print(angle_class(180))

def payment(n, k):
    return (n * 12_000) + (k * 2_000) - (n // 10 * 2_000)

# print(payment(10, 3))

def even_sum(n):
    result = 0
    for num in range(1, n + 1):
        if num % 2 == 0:
            result += num
    return result

def even_sum2(n):
    return sum(num for num in range(2, n + 1, 2))

print(even_sum(10))
print(even_sum2(4))