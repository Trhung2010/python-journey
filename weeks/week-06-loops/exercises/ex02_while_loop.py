"""Exercise 02: while, break and continue."""

remaining = 5

while remaining >= 1:
    print(remaining)
    remaining -= 1

for number in range(1, 11):
    if number % 3 == 0:
        continue
    if number > 8:
        break
    print(number)

print(remaining)
