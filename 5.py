def missing_products(all_products, stores):
    union_of_stores = set()
    for s in stores:
        union_of_stores |= s
    return all_products - union_of_stores
n = int(input("Введіть кількість усіх товарів: "))
all_products = set(input("Введіть усі товари через пробіл: ").split())
m = int(input("Введіть кількість магазинів: "))
stores = []
for i in range(m):
    store_items = set(input(f"Введіть товари магазину {i + 1} через пробіл: ").split())
    stores.append(store_items)
if not all_products:
    result = []
else:
    result = missing_products(all_products, stores)
print("Множина всіх товарів:", all_products)
print("Товари у магазинах:", stores)
print("Продукти, яких немає в жодному магазині:", set(result))
