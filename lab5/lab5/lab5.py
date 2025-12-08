class Sneakers:
    def __init__(self, brand, size, color, price, quantity, material, number_of_sales):
        self.__brand = brand
        self.__size = size
        self.__color = color
        self.__price = price
        self.__quantity = quantity
        self.__material = material
        self.__number_of_sales = number_of_sales
        
        print(f"Об'єкт створено: {self.__brand}")

    def __del__(self):
        print(f"Об'єкт видалено: {self.__brand}")

    def get_brand(self):
        return self.__brand

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def get_number_of_sales(self):
        return self.__number_of_sales

    def __str__(self):
        return f"Бренд: {self.__brand}, Розмір: {self.__size}, Ціна: {self.__price} грн, Кількість: {self.__quantity}, Продано: {self.__number_of_sales}"


class SportShoesStore:

    def __init__(self):
        self.sneakers_list = []  

    def add_sneakers(self, sneakers):
        self.sneakers_list.append(sneakers)

    def show_assortment(self):
        print("\n Асортимент магазину")
        for sneaker in self.sneakers_list:
            print(sneaker)

    def sort_by_price(self):
        self.sneakers_list.sort(key=lambda x: x.get_price())
        print("\nАсортимент відсортовано за ціною")

    def sort_by_quantity(self):
        self.sneakers_list.sort(key=lambda x: x.get_quantity())
        print("\nАсортимент відсортовано за кількістю")

    def show_top_popular(self):
        sorted_list = sorted(self.sneakers_list, key=lambda x: x.get_number_of_sales(), reverse=True)
        
        print("\n ТОП популярних кросівок")
        for i in range(len(sorted_list)):
            if i < 3:  
                print(sorted_list[i])
    def find_by_brand(self, brand):
        found = False
        print(f"Результати пошуку для '{brand}':") # Додав для краси
        for sneaker in self.sneakers_list:
            # ЗМІНА ТУТ: використовуємо 'in' замість '=='
            # Перевіряємо, чи пошуковий запит є ЧАСТИНОЮ назви бренду
            if brand.lower() in sneaker.get_brand().lower():
                print(sneaker)
                found = True
        
        if not found:
            print(f"Кросівки бренду '{brand}' не знайдено.")



if __name__ == "__main__":
    store = SportShoesStore()

    s1 = Sneakers("Nike Air", 42, "White", 3500, 10, "Leather", 150)
    s2 = Sneakers("Adidas Ultra", 43, "Black", 4200, 5, "Synthetic", 300)
    s3 = Sneakers("Puma RS", 41, "Blue", 2800, 20, "Suede", 80)
    s4 = Sneakers("New Balance", 44, "Grey", 3900, 8, "Suede", 500)
    s5 = Sneakers("Reebok Classic", 40, "White", 2500, 15, "Leather", 120)

    store.add_sneakers(s1)
    store.add_sneakers(s2)
    store.add_sneakers(s3)
    store.add_sneakers(s4)
    store.add_sneakers(s5)

    store.show_assortment()

    store.sort_by_price()
    store.show_assortment()

    store.sort_by_quantity()
    store.show_assortment()

    store.show_top_popular()
    # ... попередній код (додавання кросівок) ...

    print("\n--- Пошук кросівок ---")
    
    # 1. Шукаємо існуючий бренд (з маленької літери, щоб перевірити .lower())
    print("Шукаємо 'nike':")
    store.find_by_brand("nike") 

    # 2. Шукаємо бренд, якого немає
    print("\nШукаємо 'Gucci':")
    store.find_by_brand("Gucci")

    print("\nРобота програми завершена")
