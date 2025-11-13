def fitnes_center(plans, services):
    aboniment = []
    name = input("Ваше имя: ")
    print(plans)
    different = input("Выберите абонимент: ")
    for key, val in plans.items():
            print(key,val["цена"],val["места"],val["уровень"],val["начальный"],val["тренировок"])
        different = input("Выберите тур: ").capitalize().strip()
    
    
    



plans = {
    "Месячный": {"цена": 10000, "места": 10, "уровень": "начальный","тренировок": 12},
    "Полугодовой": {"цена": 45000, "места": 5, "уровень": "средний","тренировок": 72},
    "Годвой": {"цена": 80000, "места": 3, "уровень": "продвинутый","тренировок": 150}
}

services = {
    "Тренер": 5000,
    "Питание": 3000,
    "Бассейн": 4000
}

fitnes_center(plans, services)