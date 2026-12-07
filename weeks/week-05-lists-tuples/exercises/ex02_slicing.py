"""Exercise 02: slicing, mutability, alias and copy."""

numbers = [1, 2, 3, 4, 5, 6]

first_three: list[int] = numbers[:3]
last_three: list[int] = numbers[-3:]

alias: list[int] = numbers
copied: list[int] = numbers.copy()

# Vì alias và numbers trỏ cùng một list nên cả hai cùng thấy phần tử mới,
# còn copied là bản sao nông độc lập nên giữ nguyên [1..6].
alias.append(7)
print(first_three, last_three, alias, copied)
