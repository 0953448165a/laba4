N = int(input("Введіть довжину масиву N: "))
if N <= 0:
    print("Довжина масиву має бути додатною!")
else:
    arr = []
    print("Введіть елементи масиву (цілі числа):")
    for i in range(N):
        num = int(input(f"Елемент {i + 1}: "))
        arr.append(num)
    product = 1
    found = False

    for x in arr:
        if x != 0 and x % 2 != 0: 
            product *= x
            found = True
    if found:
        print(f"Добуток ненульових непарних елементів: {product}")
    else:
        print("У масиві немає ненульових непарних елементів.")
