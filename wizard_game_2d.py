import pygame
import sys
import random

# Инициализация Pygame
pygame.init()

# Константы
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TILE_SIZE = 40

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
BLUE = (70, 130, 180)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
RED = (220, 20, 60)
PURPLE = (148, 0, 211)
GOLD = (255, 215, 0)
LIGHT_BLUE = (173, 216, 230)

# Точки спавна
SPAWN_POINTS = {
    "north_tower": {"x": 100, "y": 100, "name": "Северная башня", "color": GRAY},
    "dark_forest": {"x": 600, "y": 150, "name": "Тёмный лес", "color": DARK_GREEN},
    "magic_wasteland": {"x": 150, "y": 500, "name": "Пустошь магии", "color": PURPLE},
    "coastal_island": {"x": 650, "y": 500, "name": "Прибрежный остров", "color": BLUE},
    "ras_grad": {"x": 400, "y": 300, "name": "Рас-град (Столица)", "color": GOLD}
}

class Wizard:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.health = 100
        self.mana = 100
        self.inventory = []
        self.level = 1
        self.experience = 0
        
    def draw(self, screen):
        # Рисуем волшебника (синий круг с шляпой)
        pygame.draw.circle(screen, BLUE, (self.x, self.y), 15)
        # Шляпа
        pygame.draw.polygon(screen, PURPLE, [
            (self.x - 15, self.y - 5),
            (self.x + 15, self.y - 5),
            (self.x, self.y - 25)
        ])
        # Глаза
        pygame.draw.circle(screen, WHITE, (self.x - 5, self.y - 5), 3)
        pygame.draw.circle(screen, WHITE, (self.x + 5, self.y - 5), 3)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Волшебник в государстве Рас")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.state = "START"  # START, PLAYING
        self.wizard = None
        self.selected_spawn = None
        self.message = ""
        self.message_timer = 0
        
    def draw_map(self):
        # Рисуем фон (трава)
        self.screen.fill(GREEN)
        
        # Рисуем реку
        pygame.draw.rect(self.screen, LIGHT_BLUE, (300, 0, 100, SCREEN_HEIGHT))
        
        # Рисуем дороги к столице
        pygame.draw.line(self.screen, BROWN, (100, 100), (400, 300), 3)
        pygame.draw.line(self.screen, BROWN, (600, 150), (400, 300), 3)
        pygame.draw.line(self.screen, BROWN, (150, 500), (400, 300), 3)
        pygame.draw.line(self.screen, BROWN, (650, 500), (400, 300), 3)
        
        # Рисуем точки спавна
        for key, point in SPAWN_POINTS.items():
            color = point["color"]
            if key == self.selected_spawn:
                # Подсветка выбранной точки
                pygame.draw.circle(self.screen, WHITE, (point["x"], point["y"]), 25)
            pygame.draw.circle(self.screen, color, (point["x"], point["y"]), 20)
            
            # Подпись
            text = self.small_font.render(point["name"], True, BLACK)
            text_rect = text.get_rect(center=(point["x"], point["y"] - 30))
            self.screen.blit(text, text_rect)
    
    def draw_ui(self):
        # Панель информации
        pygame.draw.rect(self.screen, BLACK, (0, 0, SCREEN_WIDTH, 60))
        
        if self.wizard:
            health_text = self.small_font.render(f"Здоровье: {self.wizard.health}/100", True, RED)
            mana_text = self.small_font.render(f"Мана: {self.wizard.mana}/100", True, BLUE)
            level_text = self.small_font.render(f"Уровень: {self.wizard.level}", True, GOLD)
            name_text = self.small_font.render(f"Волшебник: {self.wizard.name}", True, WHITE)
            
            self.screen.blit(health_text, (10, 10))
            self.screen.blit(mana_text, (200, 10))
            self.screen.blit(level_text, (400, 10))
            self.screen.blit(name_text, (550, 10))
        
        # Сообщения
        if self.message and self.message_timer > 0:
            msg_text = self.font.render(self.message, True, WHITE)
            msg_rect = msg_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
            pygame.draw.rect(self.screen, BLACK, msg_rect.inflate(20, 10))
            self.screen.blit(msg_text, msg_rect)
            self.message_timer -= 1
    
    def show_start_screen(self):
        self.screen.fill(BLACK)
        
        title = self.font.render("Выберите точку появления:", True, WHITE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 50))
        self.screen.blit(title, title_rect)
        
        self.draw_map()
        
        instructions = self.small_font.render("Используйте стрелки для выбора, ENTER для подтверждения", True, WHITE)
        inst_rect = instructions.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        self.screen.blit(instructions, inst_rect)
        
        # Подсветка текущей выбранной точки
        if self.selected_spawn:
            point = SPAWN_POINTS[self.selected_spawn]
            select_text = self.font.render(f"Выбрано: {point['name']}", True, GOLD)
            select_rect = select_text.get_rect(center=(SCREEN_WIDTH // 2, 550))
            self.screen.blit(select_text, select_rect)
    
    def spawn_wizard(self, spawn_key):
        point = SPAWN_POINTS[spawn_key]
        self.wizard = Wizard("Маг", point["x"], point["y"])
        self.state = "PLAYING"
        self.show_message(f"Вы появились в локации: {point['name']}")
    
    def show_message(self, msg):
        self.message = msg
        self.message_timer = 120  # 2 секунды при 60 FPS
    
    def handle_movement(self, keys):
        if not self.wizard:
            return
        
        speed = 5
        if keys[pygame.K_LEFT]:
            self.wizard.x = max(20, self.wizard.x - speed)
        if keys[pygame.K_RIGHT]:
            self.wizard.x = min(SCREEN_WIDTH - 20, self.wizard.x + speed)
        if keys[pygame.K_UP]:
            self.wizard.y = max(80, self.wizard.y - speed)  # 80 чтобы не заходить за UI
        if keys[pygame.K_DOWN]:
            self.wizard.y = min(SCREEN_HEIGHT - 20, self.wizard.y + speed)
        
        # Проверка достижения точек
        for key, point in SPAWN_POINTS.items():
            dist = ((self.wizard.x - point["x"]) ** 2 + (self.wizard.y - point["y"]) ** 2) ** 0.5
            if dist < 30:
                self.show_message(f"Вы достигли: {point['name']}")
    
    def run(self):
        running = True
        spawn_keys = list(SPAWN_POINTS.keys())
        spawn_index = 0
        self.selected_spawn = spawn_keys[0]
        
        while running:
            self.clock.tick(FPS)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if self.state == "START":
                        if event.key == pygame.K_LEFT:
                            spawn_index = (spawn_index - 1) % len(spawn_keys)
                            self.selected_spawn = spawn_keys[spawn_index]
                        elif event.key == pygame.K_RIGHT:
                            spawn_index = (spawn_index + 1) % len(spawn_keys)
                            self.selected_spawn = spawn_keys[spawn_index]
                        elif event.key == pygame.K_RETURN:
                            self.spawn_wizard(self.selected_spawn)
                    
                    elif self.state == "PLAYING":
                        if event.key == pygame.K_ESCAPE:
                            running = False
            
            if self.state == "START":
                self.show_start_screen()
            elif self.state == "PLAYING":
                keys = pygame.key.get_pressed()
                self.handle_movement(keys)
                
                self.draw_map()
                self.wizard.draw(self.screen)
            
            self.draw_ui()
            pygame.display.flip()
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
