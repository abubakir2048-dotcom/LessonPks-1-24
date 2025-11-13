menu = {
    "Паста": {"цена": 400, "сложность": 3},
    "Стейк": {"цена": 900, "сложность": 5}
}
chefs = {
    "Айбек": {"уровень": 4},
    "Стейк": {"уровень": 5}
}
orders = [
    {"гость": "Канат", "блюда": ["паста", "Стейк"], "повар": "Марина"}
]

def restoran_kg(menu,chefs,orders):
    
    while True:
        total = 0 
        korzina = {}
        print("""0. показывать меню
            1. добавлять блюда (name, цена, сложность приготовления от 1 до 5)  
            2. регистрировать повара(имя, уровень мастерства от 1 до 5)
            3. создать заказы(гость закзазывает блюдо из меню)
            4. определять, может ли повар приготовить заказ(если его мастерство >= сложности блюда)
            5. считать общую сумму заказа и показывать итог""")     
        choice = input("выберите действие: ")
        if choice == '0':
            print(menu, chefs)
        if choice == '1':
            add = input("введите название блюда: ")
            price = int(input("введите цену блюда: "))
            hard = int(input("введите сложность блюда от 1 до 5: "))
            menu[add] = {'цена': price, 'сложность': hard}
            print(menu)
        if choice == '2':
            name = input("введите имя повара: ")
            master = int(input("уровень мастерства от 1 до 5: "))
            chefs[name] = {'уровень': master}
            print(chefs) 
        if choice == '3':
            print(menu)
            order = input("Что хотите заказать? ")
            if order in menu:
                korzina.append(order)
                print(korzina)
                    
restoran_kg(menu,chefs,orders)






