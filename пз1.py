import random

total = 0

for i in range(3):
    num = random.randint(5, 20)
    print(f"Число {i + 1}: {num}")
    total += num

print("Сума трьох чисел:", total)
