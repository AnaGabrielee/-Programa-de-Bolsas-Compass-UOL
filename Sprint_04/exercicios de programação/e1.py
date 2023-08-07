def is_even(x): return x % 2 == 0


with open('number.txt', 'r') as file:
    numbers = list(map(int, file.readlines()))

even_numbers = filter(is_even, numbers)
sorted_even_numbers = sorted(even_numbers, reverse=True)
top_5_even_numbers = sorted_even_numbers[:5]
sum_of_top_5_even_numbers = sum(top_5_even_numbers)

print(top_5_even_numbers)
print(sum_of_top_5_even_numbers)
