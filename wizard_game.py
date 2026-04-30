#!/usr/bin/env python3
"""
Игра: Волшебник в государстве Рас
Текстовая ролевая игра с выбором точки появления на карте.
"""

import random
import time

class WizardGame:
    def __init__(self):
        self.player_name = ""
        self.player_location = None
        self.player_health = 100
        self.player_mana = 100
        self.spells_known = ["Огненный шар", "Лечение", "Щит"]
        self.inventory = []
        
        # Точки спавна на карте
        self.spawn_points = {
            "1": {"name": "Северная башня", "description": "Древняя башня на заснеженных вершинах, полная тайн"},
            "2": {"name": "Тёмный лес", "description": "Загадочный лес, где деревья шепчут древние заклинания"},
            "3": {"name": "Пустошь магии", "description": "Место, где магическая энергия бьёт ключом из земли"},
            "4": {"name": "Прибрежный остров", "description": "Уединённый остров в океане, скрытый туманом"}
        }
        
        # Столица государства Рас
        self.capital = {
            "name": "Рас-град",
            "description": "Величественная столица государства Рас, центр магической культуры",
            "npcs": ["Старейшина", "Торговец зельями", "Стражник"],
            "buildings": ["Библиотека заклинаний", "Рынок артефактов", "Совет магов"]
        }
    
    def display_welcome(self):
        """Показать приветственное сообщение"""
        print("\n" + "="*60)
        print("🧙‍♂️  ДОБРО ПОЖАЛОВАТЬ В МИР ГОСУДАРСТВА РАС!  🧙‍♂️")
        print("="*60)
        print("\nВы - молодой волшебник, начинающий своё приключение.")
        print("Вас ждёт путь полный магии, опасностей и открытий!\n")
    
    def get_player_name(self):
        """Получить имя игрока"""
        while True:
            name = input("Введите имя вашего волшебника: ").strip()
            if name:
                self.player_name = name
                print(f"\nПриветствую тебя, {self.player_name}!")
                break
            print("Имя не может быть пустым. Попробуйте снова.")
    
    def choose_spawn_point(self):
        """Выбор точки появления на карте"""
        print("\n" + "-"*60)
        print("📍 ВЫБЕРИТЕ ТОЧКУ ПОЯВЛЕНИЯ НА КАРТЕ:")
        print("-"*60)
        
        for key, value in self.spawn_points.items():
            print(f"\n[{key}] {value['name']}")
            print(f"    {value['description']}")
        
        print(f"\n[5] {self.capital['name']} (Столица)")
        print(f"    {self.capital['description']}")
        
        while True:
            choice = input("\nВаш выбор (1-5): ").strip()
            
            if choice == "5":
                self.player_location = self.capital["name"]
                print(f"\n✨ Вы появились в столице: {self.player_location}!")
                break
            elif choice in self.spawn_points:
                self.player_location = self.spawn_points[choice]["name"]
                print(f"\n✨ Вы появились в локации: {self.player_location}!")
                break
            else:
                print("Неверный выбор. Пожалуйста, выберите от 1 до 5.")
    
    def display_status(self):
        """Показать текущий статус игрока"""
        print("\n" + "-"*40)
        print(f"📊 СТАТУС: {self.player_name}")
        print("-"*40)
        print(f"📍 Локация: {self.player_location}")
        print(f"❤️  Здоровье: {self.player_health}/100")
        print(f"💎 Мана: {self.player_mana}/100")
        print(f"📚 Заклинания: {', '.join(self.spells_known)}")
        print(f"🎒 Инвентарь: {', '.join(self.inventory) if self.inventory else 'Пусто'}")
        print("-"*40)
    
    def explore_location(self):
        """Исследование текущей локации"""
        print(f"\n🔍 Вы исследуете: {self.player_location}")
        time.sleep(1)
        
        events = [
            "Вы нашли древний свиток с новым заклинанием!",
            "Встретили странствующего мага, который поделился советом.",
            "Обнаружили скрытую пещеру с магическими кристаллами.",
            "Ничего особенного не произошло, но вы почувствовали поток магии.",
            "Наткнулись на заброшенный алтарь и помолились древним богам."
        ]
        
        event = random.choice(events)
        print(f"\n🎲 {event}")
        
        # Шанс найти предмет
        if random.random() < 0.3:
            items = ["Зелье маны", "Зелье здоровья", "Магический кристалл", "Древний артефакт"]
            item = random.choice(items)
            self.inventory.append(item)
            print(f"🎁 Вы нашли: {item}!")
        
        # Восстановление маны
        mana_restore = random.randint(5, 15)
        self.player_mana = min(100, self.player_mana + mana_restore)
        print(f"✨ Ваша мана восстановлена на {mana_restore} единиц.")
    
    def travel_to_capital(self):
        """Путешествие в столицу"""
        if self.player_location == self.capital["name"]:
            print("\nВы уже находитесь в столице!")
            return
        
        print(f"\n🚶 Вы отправляетесь в путешествие в {self.capital['name']}...")
        time.sleep(2)
        
        # Случайное событие в пути
        if random.random() < 0.4:
            print("\n⚠️  В пути на вас напали разбойники!")
            print("Вы использовали защитное заклинание и успешно отбились.")
            self.player_health -= random.randint(10, 20)
            if self.player_health <= 0:
                print("\n💀 Вы погибли в бою... Игра окончена.")
                return False
        
        self.player_location = self.capital["name"]
        print(f"\n✅ Вы успешно прибыли в {self.capital['name']}!")
        return True
    
    def visit_capital(self):
        """Посещение зданий в столице"""
        if self.player_location != self.capital["name"]:
            print("\nСначала нужно добраться до столицы!")
            return
        
        print(f"\n🏰 Добро пожаловать в {self.capital['name']}!")
        print("\nЧто вы хотите посетить?")
        
        for i, building in enumerate(self.capital["buildings"], 1):
            print(f"[{i}] {building}")
        print("[4] Поговорить с жителями")
        print("[5] Вернуться")
        
        choice = input("\nВаш выбор: ").strip()
        
        if choice == "1":
            print("\n📚 В Библиотеке заклинаний вы изучаете древние тексты...")
            new_spell = "Метеорит"
            if new_spell not in self.spells_known:
                self.spells_known.append(new_spell)
                print(f"✨ Вы выучили новое заклинание: {new_spell}!")
        elif choice == "2":
            print("\n🛒 На рынке артефактов много интересных товаров...")
            if len(self.inventory) < 5:
                self.inventory.append("Свиток телепортации")
                print("🎁 Вы приобрели: Свиток телепортации!")
            else:
                print("У вас слишком много вещей в инвентаре.")
        elif choice == "3":
            print("\n🏛️ В Совете магов вам дали важное задание...")
            print("Квест: Найдите 3 магических кристалла в разных локациях!")
        elif choice == "4":
            npc = random.choice(self.capital["npcs"])
            print(f"\n💬 Вы поговорили с: {npc}")
            print(npc_random_message())
    
    def rest(self):
        """Отдых для восстановления"""
        print("\n😴 Вы решили отдохнуть...")
        time.sleep(1)
        self.player_health = min(100, self.player_health + 20)
        self.player_mana = min(100, self.player_mana + 30)
        print("✅ Здоровье и мана восстановлены!")
    
    def play(self):
        """Основной игровой цикл"""
        self.display_welcome()
        self.get_player_name()
        self.choose_spawn_point()
        
        game_running = True
        
        while game_running and self.player_health > 0:
            self.display_status()
            
            print("\n🎮 ЧТО ВЫ ХОТИТЕ СДЕЛАТЬ?")
            print("[1] Исследовать локацию")
            print("[2] Отправиться в столицу")
            if self.player_location == self.capital["name"]:
                print("[3] Посетить здания в столице")
            print("[4] Отдохнуть")
            print("[5] Завершить игру")
            
            choice = input("\nВаш выбор: ").strip()
            
            if choice == "1":
                self.explore_location()
            elif choice == "2":
                game_running = self.travel_to_capital()
            elif choice == "3" and self.player_location == self.capital["name"]:
                self.visit_capital()
            elif choice == "4":
                self.rest()
            elif choice == "5":
                print(f"\n👋 Спасибо за игру, {self.player_name}!")
                game_running = False
            else:
                print("\n❌ Неверный выбор. Попробуйте снова.")
            
            # Проверка на смерть
            if self.player_health <= 0:
                print("\n💀 Ваше здоровье упало до 0... Игра окончена.")
                game_running = False
        
        print("\n" + "="*60)
        print("🏁 КОНЕЦ ИГРЫ")
        print("="*60)


def npc_random_message():
    """Случайные фразы от NPC"""
    messages = [
        "Говорят, в Пустоши магии нашли редкий артефакт...",
        "Будь осторожен в Тёмном лесу после заката!",
        "Совет магов ищет талантливых волшебников.",
        "Я слышал, Северная башня хранит древние секреты.",
        "Прибрежный остров иногда исчезает в тумане..."
    ]
    return random.choice(messages)


if __name__ == "__main__":
    try:
        game = WizardGame()
        game.play()
    except KeyboardInterrupt:
        print("\n\n👋 Игра прервана. До свидания!")
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
