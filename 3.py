def split_list(lst, index):
    if index < 0 or index > len(lst):
        print("Помилка! Індекс виходить за межі списку.")
        return [], []
    else:
        first_part = lst[:index]
        second_part = lst[index:]
        return first_part, second_part
print("=== Розбиття списку на два підсписки ===")
user_input = input("Введіть елементи списку через пробіл: ")
lst = user_input.split()
index = int(input("Введіть порядковий номер елемента для розбиття: "))
index -= 1
list1, list2 = split_list(lst, index)
print("\nПочатковий список:", lst)
print("Перша частина:", list1)
print("Друга частина:", list2)
