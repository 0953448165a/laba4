def longest_word(words):
    if not words:
        return None
    return max(words, key=len)
words = input("Введіть слова через пробіл: ").split()
longest = longest_word(words)
print("Список слів:", words)
if longest:
    print("Найдовше слово:", longest)
else:
    print("Список порожній.")
