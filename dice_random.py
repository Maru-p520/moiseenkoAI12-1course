import random

total_damage = 0
print("Добро пожаловать в игру! Бросаем два кубика d20.")
while True:
    dice1 = random.randint(1, 20)
    dice2 = random.randint(1, 20)
    print(f"Выпало: {dice1} и {dice2}")
    if dice1 == dice2:
        if dice1 == 20:
            print("Критический успех! Дракон повержен!")
            damage = 0
        elif dice1 == 1:
            print("Критический провал! Вы падаете в ловушку!")
            damage = 0
        damage = (dice1 + dice2) * 2
        print(f"Обычный ход. Урон: {damage}")
    else:
        total_sum = dice1 + dice2
        if total_sum == 40 or total_sum == 3:
            print("Легендарный бросок!")
            damage = 0
        else:
            damage = total_sum * 2
            print(f"Обычный ход. Урон: {damage}")
    total_damage += damage
    print(f"Общий урон за игру: {total_damage}")
    answer = input("Бросить ещё? (да/нет): ").strip().lower()
    if answer != "да":
        print(f"Игра окончена. Ваш итоговый урон: {total_damage}")
        break