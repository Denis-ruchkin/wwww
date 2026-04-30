import os
import random
import time

# Константы карты
WIDTH = 40
HEIGHT = 20
PLAYER_CHAR = '@'
WALL_CHAR = '#'
FLOOR_CHAR = '.'
ENEMY_CHAR = 'E'
POTION_CHAR = 'P'
MAGIC_CHAR = 'M'
CASTLE_CHAR = 'C'

# Точки спавна
SPAWN_POINTS = [
    {'name': 'Северная башня', 'x': 5, 'y': 5},
    {'name': 'Тёмный лес', 'x': 30, 'y': 5},
    {'name': 'Пустошь магии', 'x': 5, 'y': 15},
    {'name': 'Прибрежный остров', 'x': 30, 'y': 15},
    {'name': 'Рас-град (Столица)', 'x': 20, 'y': 10} # Центр
]

class Game:
    def __init__(self):
        self.player = {
            'name': '',
            'x': 0,
            'y': 0,
            'hp': 100,
            'max_hp': 100,
            'mana': 50,
            'max_mana': 50,
            'level': 1,
            'exp': 0
        }
        self.map = []
        self.enemies = []
        self.items = []
        self.running = True
        self.message = "Добро пожаловать в мир волшебников!"

    def generate_map(self):
        # Создаем пустую карту
        self.map = [[FLOOR_CHAR for _ in range(WIDTH)] for _ in range(HEIGHT)]
        
        # Добавляем границы
        for y in range(HEIGHT):
            self.map[y][0] = WALL_CHAR
            self.map[y][WIDTH-1] = WALL_CHAR
        for x in range(WIDTH):
            self.map[0][x] = WALL_CHAR
            self.map[HEIGHT-1][x] = WALL_CHAR

        # Добавляем случайные препятствия (деревья/стены)
        for _ in range(30):
            x = random.randint(2, WIDTH-3)
            y = random.randint(2, HEIGHT-3)
            # Не ставим стены на точках спавна
            is_spawn = False
            for sp in SPAWN_POINTS:
                if abs(sp['x'] - x) < 2 and abs(sp['y'] - y) < 2:
                    is_spawn = True
                    break
            if not is_spawn:
                self.map[y][x] = WALL_CHAR

        # Спавним врагов
        for _ in range(5):
            x = random.randint(2, WIDTH-3)
            y = random.randint(2, HEIGHT-3)
            if self.map[y][x] == FLOOR_CHAR:
                self.enemies.append({'x': x, 'y': y, 'hp': 20})
                self.map[y][x] = ENEMY_CHAR

        # Спавним зелья
        for _ in range(3):
            x = random.randint(2, WIDTH-3)
            y = random.randint(2, HEIGHT-3)
            if self.map[y][x] == FLOOR_CHAR:
                self.items.append({'type': 'potion', 'x': x, 'y': y})
                self.map[y][x] = POTION_CHAR

        # Спавним кристаллы маны
        for _ in range(3):
            x = random.randint(2, WIDTH-3)
            y = random.randint(2, HEIGHT-3)
            if self.map[y][x] == FLOOR_CHAR:
                self.items.append({'type': 'mana', 'x': x, 'y': y})
                self.map[y][x] = MAGIC_CHAR

    def draw(self):
        # Очистка экрана
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print(f"=== ВОЛШЕБНИК: {self.player['name']} | УРОВЕНЬ: {self.player['level']} ===")
        print(f"HP: {self.player['hp']}/{self.player['max_hp']} | MANA: {self.player['mana']}/{self.player['max_mana']}")
        print("-" * WIDTH)
        
        # Отрисовка карты
        for y in range(HEIGHT):
            row = ""
            for x in range(WIDTH):
                if x == self.player['x'] and y == self.player['y']:
                    row += PLAYER_CHAR
                else:
                    row += self.map[y][x]
            print(row)
            
        print("-" * WIDTH)
        print(self.message)
        print("Управление: W (Вверх), S (Вниз), A (Влево), D (Вправо), Q (Выход)")
        print("Цель: Исследуй Рас-град (C), бей врагов (E), собирай зелья (P) и ману (M)!")

    def move_player(self, dx, dy):
        new_x = self.player['x'] + dx
        new_y = self.player['y'] + dy
        
        # Проверка границ и стен
        if self.map[new_y][new_x] == WALL_CHAR:
            self.message = "Там стена! Нельзя пройти."
            return

        # Проверка врагов
        enemy_hit = None
        for i, enemy in enumerate(self.enemies):
            if enemy['x'] == new_x and enemy['y'] == new_y:
                enemy_hit = i
                break
        
        if enemy_hit is not None:
            # Атака
            damage = random.randint(5, 15)
            self.enemies[enemy_hit]['hp'] -= damage
            self.message = f"Вы ударили врага молнией на {damage} урона!"
            if self.enemies[enemy_hit]['hp'] <= 0:
                self.message += " Враг повержен!"
                self.enemies.pop(enemy_hit)
                self.map[new_y][new_x] = FLOOR_CHAR
                self.player['exp'] += 20
                self.check_level_up()
            else:
                # Ответный удар
                enemy_dmg = random.randint(2, 8)
                self.player['hp'] -= enemy_dmg
                self.message += f" Враг нанес вам {enemy_dmg} урона!"
            return

        # Движение
        self.player['x'] = new_x
        self.player['y'] = new_y
        
        # Проверка предметов
        item_hit = None
        for i, item in enumerate(self.items):
            if item['x'] == new_x and item['y'] == new_y:
                item_hit = i
                break
        
        if item_hit is not None:
            item = self.items[item_hit]
            if item['type'] == 'potion':
                heal = 20
                self.player['hp'] = min(self.player['max_hp'], self.player['hp'] + heal)
                self.message = f"Вы выпили зелье и восстановили {heal} HP!"
            elif item['type'] == 'mana':
                restore = 15
                self.player['mana'] = min(self.player['max_mana'], self.player['mana'] + restore)
                self.message = f"Вы впитали кристалл и восстановили {restore} маны!"
            
            self.map[new_y][new_x] = FLOOR_CHAR
            self.items.pop(item_hit)

        # Проверка локации
        for sp in SPAWN_POINTS:
            if sp['x'] == new_x and sp['y'] == new_y:
                if "Столица" in sp['name']:
                    self.message = f"Вы в столице Рас-град! Здесь безопасно."
                    # Лечение в столице
                    self.player['hp'] = min(self.player['max_hp'], self.player['hp'] + 5)
                    self.player['mana'] = min(self.player['max_mana'], self.player['mana'] + 5)
                else:
                    self.message = f"Вы находитесь в локации: {sp['name']}"

    def check_level_up(self):
        if self.player['exp'] >= self.player['level'] * 50:
            self.player['level'] += 1
            self.player['max_hp'] += 20
            self.player['hp'] = self.player['max_hp']
            self.player['max_mana'] += 10
            self.player['mana'] = self.player['max_mana']
            self.message = f"НОВЫЙ УРОВЕНЬ! Теперь вы {self.player['level']} уровня!"

    def start(self):
        print("=== ДОБРО ПОЖАЛОВАТЬ В МИР ВОЛШЕБНИКА ===")
        self.player['name'] = input("Введите имя вашего волшебника: ")
        
        print("\nВыберите точку появления:")
        for i, point in enumerate(SPAWN_POINTS):
            print(f"{i+1}. {point['name']}")
        
        while True:
            try:
                choice = int(input("Введите номер (1-5): "))
                if 1 <= choice <= 5:
                    spawn = SPAWN_POINTS[choice-1]
                    self.player['x'] = spawn['x']
                    self.player['y'] = spawn['y']
                    break
                else:
                    print("Неверный выбор, попробуйте снова.")
            except ValueError:
                print("Введите число!")

        self.generate_map()
        
        # Помечаем столицу на карте символом C, если там нет игрока
        for sp in SPAWN_POINTS:
            if "Столица" in sp['name']:
                if not (self.player['x'] == sp['x'] and self.player['y'] == sp['y']):
                    self.map[sp['y']][sp['x']] = CASTLE_CHAR
                break

        while self.running and self.player['hp'] > 0:
            self.draw()
            action = input("Ход: ").lower()
            
            if action == 'q':
                self.running = False
            elif action == 'w':
                self.move_player(0, -1)
            elif action == 's':
                self.move_player(0, 1)
            elif action == 'a':
                self.move_player(-1, 0)
            elif action == 'd':
                self.move_player(1, 0)
            else:
                self.message = "Неверная команда! Используйте W, A, S, D."

        if self.player['hp'] <= 0:
            print("\n💀 ВЫ ПОГИБЛИ! Игра окончена.")
        else:
            print("\nСпасибо за игру!")

if __name__ == "__main__":
    game = Game()
    game.start()
