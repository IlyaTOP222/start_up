import time
import random

class Game:
    def __init__(self):
        self.score = 0
        self.lives = 3
        self.current_level = 1
        self.max_levels = 3

    def display_status(self):
        """Отображение текущего статуса игрока"""
        print(f"\n{'='*40}")
        print(f"УРОВЕНЬ: {self.current_level}/{self.max_levels}")
        print(f"ОЧКИ: {self.score}")
        print(f"ЖИЗНИ: {self.lives}")
        print(f"{'='*40}\n")

    def level_1(self):
        """Уровень 1: Загадка"""
        print("🧩 УРОВЕНЬ 1: ЗАГАДКА")
        print("Я могу летать без крыльев, плакать без глаз. Что я?")

        attempts = 2
        while attempts > 0:
            answer = input("\nВаш ответ: ").lower().strip()

            if answer in ['облако', 'cloud']:
                print("✅ Правильно! Вы получаете 10 очков.")
                self.score += 10
                return True
            else:
                attempts -= 1
                if attempts > 0:
                    print(f"❌ Неверно! Осталось попыток: {attempts}")
                else:
                    print("❌ Все попытки исчерпаны. Правильный ответ: облако.")

        return False

    def level_2(self):
        """Уровень 2: Математическая задача"""
        print("🔢 УРОВЕНЬ 2: МАТЕМАТИЧЕСКАЯ ЗАДАЧА")

        # Генерация случайных чисел
        a = random.randint(10, 50)
        b = random.randint(5, 25)
        operation = random.choice(['+', '-', '*'])

        if operation == '+':
            correct_answer = a + b
            question = f"Сколько будет {a} + {b}?"
        elif operation == '-':
            correct_answer = a - b
            question = f"Сколько будет {a} - {b}?"
        else:
            correct_answer = a * b
            question = f"Сколько будет {a} × {b}?"

        print(question)

        try:
            user_answer = int(input("\nВаш ответ: "))
            if user_answer == correct_answer:
                print("✅ Правильно! Вы получаете 20 очков.")
                self.score += 20
                return True
            else:
                print(f"❌ Неверно! Правильный ответ: {correct_answer}")
                return False
        except ValueError:
            print("❌ Введите число!")
            return False

    def level_3(self):
        """Уровень 3: Выбор пути"""
        print("🗺️ УРОВЕНЬ 3: ВЫБОР ПУТИ")
        print("Вы стоите перед тремя дверями. Выберите одну (1, 2 или 3):")

        correct_door = random.randint(1, 3)
        user_choice = input("\nВаша дверь: ")

        try:
            user_choice = int(user_choice)
            if 1 <= user_choice <= 3:
                if user_choice == correct_door:
                    print("🎉 Вы нашли сокровище! +30 очков!")
                    self.score += 30
                    return True
                else:
                    print(f"💀 За дверью был монстр! Вы теряете жизнь.")
                    self.lives -= 1
                    return False
            else:
                print("❌ Неверный выбор! Вы теряете жизнь.")
                self.lives -= 1
                return False
        except ValueError:
            print("❌ Введите номер двери (1, 2 или 3)!")
            self.lives -= 1
            return False

    def play_level(self, level_func):
        """Универсальная функция для прохождения уровня"""
        result = level_func()
        if result:
            print("✅ Уровень пройден!")
            time.sleep(1)
        else:
            print("💀 Уровень не пройден!")
            self.lives -= 1
            time.sleep(1)

        return result

    def check_game_over(self):
        """Проверка окончания игры"""
        if self.lives <= 0:
            print("\n💀 ИГРА ОКОНЧЕНА! У вас закончились жизни.")
            return True
        return False

    def check_victory(self):
        """Проверка победы"""
        if self.current_level > self.max_levels:
            print(f"\n🎉 ПОЗДРАВЛЯЕМ! ВЫ ПРОШЛИ ВСЕ УРОВНИ!")
            print(f"Итоговый счёт: {self.score} очков")
            return True
        return False

    def start_game(self):
        """Запуск игры"""
        print("🚀 ДОБРО ПОЖАЛОВАТЬ В МНОГОУРОВНЕВУЮ ИГРУ!")
        print("Пройдите все уровни, набирая очки и сохраняя жизни.\n")

        while self.current_level <= self.max_levels:
            self.display_status()

            # Выбор уровня в зависимости от current_level
            if self.current_level == 1:
                level_result = self.play_level(self.level_1)
            elif self.current_level == 2:
                level_result = self.play_level(self.level_2)
            elif self.current_level == 3:
                level_result = self.play_level(self.level_3)

            # Проверка окончания игры после каждого уровня
            if self.check_game_over():
                break

            # Переход на следующий уровень только при успехе
            if level_result:
                self.current_level += 1

        # Финальная проверка победы
        if not self.check_game_over():
            self.check_victory()

# Запуск игры
if __name__ == "__main__":
    game = Game()
    game.start_game()