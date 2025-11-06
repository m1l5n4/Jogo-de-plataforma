import pygame
import sys
import random


pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mario Adventure - Fase 1")

# Cores
BLUE = (100, 149, 237)
PURPLE = (147, 112, 219)
DARK_BLUE = (65, 105, 225)
DARK_PURPLE = (75, 0, 130)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 128, 0)
BROWN = (139, 69, 19)
YELLOW = (255, 215, 0)


clock = pygame.time.Clock()
FPS = 60
GRAVITY = 0.8


class Mario:
    def __init__(self):
        self.width = 40
        self.height = 60
        self.x = 50
        self.y = HEIGHT - 150
        self.vel_y = 0
        self.jumping = False
        self.speed = 5
        self.direction = 1  
        self.on_ground = False
        self.lives = 3
        self.score = 0
        self.current_level = 1
        
    def jump(self):
        if self.on_ground:
            self.vel_y = -16
            self.jumping = True
            self.on_ground = False
            
    def move(self, platforms):
        keys = pygame.key.get_pressed()
        
       
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
            self.direction = -1
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
            self.direction = 1
            
       
        if self.x < 0:
            self.x = 0
        if self.x > WIDTH - self.width:
            self.x = WIDTH - self.width
            
       
        self.vel_y += GRAVITY
        self.y += self.vel_y
        
        
        self.on_ground = False
        for platform in platforms:
            if (self.y + self.height >= platform.y and 
                self.y + self.height <= platform.y + 10 and
                self.x + self.width > platform.x and 
                self.x < platform.x + platform.width and
                self.vel_y > 0):
                self.y = platform.y - self.height
                self.vel_y = 0
                self.on_ground = True
                self.jumping = False
        
      
        if self.y > HEIGHT:
            self.lives -= 1
            self.reset_position()
            
    def reset_position(self):
        self.x = 50
        self.y = HEIGHT - 150
        self.vel_y = 0
        self.jumping = False
        
    def draw(self):
       
        pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))
        
       
        pygame.draw.rect(screen, RED, (self.x - 5, self.y, self.width + 10, 15))
        
       
        pygame.draw.rect(screen, (255, 200, 150), (self.x + 5, self.y + 15, self.width - 10, self.height - 30))
        
       
        eye_x = self.x + 25 if self.direction == 1 else self.x + 10
        pygame.draw.rect(screen, WHITE, (eye_x, self.y + 25, 8, 8))
        pygame.draw.rect(screen, (0, 0, 0), (eye_x, self.y + 25, 4, 4))
        
       
        pygame.draw.rect(screen, (150, 75, 0), (self.x + 5, self.y + 40, self.width - 10, 5))
        
       
        pygame.draw.rect(screen, BLUE, (self.x, self.y + 45, self.width, self.height - 45))
        
       
        pygame.draw.circle(screen, YELLOW, (self.x + self.width//2, self.y + 55), 5)


class Platform:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        
    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))


class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 40
        self.speed = 2
        self.direction = 1
        
    def move(self, platforms):
        self.x += self.speed * self.direction
        
        
        if self.x <= 0 or self.x >= WIDTH - self.width:
            self.direction *= -1
            
       
        on_platform = False
        for platform in platforms:
            if (self.y + self.height >= platform.y and 
                self.y + self.height <= platform.y + 10 and
                self.x + self.width > platform.x and 
                self.x < platform.x + platform.width):
                on_platform = True
                break
                
        if not on_platform:
            self.direction *= -1
            
    def draw(self):
        
        pygame.draw.rect(screen, PURPLE, (self.x, self.y, self.width, self.height))
        
        
        pygame.draw.circle(screen, WHITE, (self.x + 10, self.y + 15), 5)
        pygame.draw.circle(screen, WHITE, (self.x + 30, self.y + 15), 5)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 10, self.y + 15), 2)
        pygame.draw.circle(screen, (0, 0, 0), (self.x + 30, self.y + 15), 2)
        
        
        pygame.draw.rect(screen, RED, (self.x + 10, self.y + 25, 20, 5))


class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 20
        self.height = 20
        self.collected = False
        
    def draw(self):
        if not self.collected:
            pygame.draw.circle(screen, YELLOW, (self.x + self.width//2, self.y + self.height//2), self.width//2)
            pygame.draw.circle(screen, (255, 200, 0), (self.x + self.width//2, self.y + self.height//2), self.width//2 - 3)


class Door:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 80
        
    def draw(self):
        pygame.draw.rect(screen, GREEN, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, DARK_BLUE, (self.x + 5, self.y + 5, self.width - 10, self.height - 10))
        pygame.draw.circle(screen, YELLOW, (self.x + self.width - 15, self.y + self.height//2), 5)


def create_platforms(level):
    platforms = []
    
    if level == 1:
        
        platforms.append(Platform(0, HEIGHT - 50, WIDTH, 50, DARK_BLUE))  
        platforms.append(Platform(100, HEIGHT - 150, 200, 20, PURPLE))
        platforms.append(Platform(400, HEIGHT - 250, 200, 20, DARK_PURPLE))
        platforms.append(Platform(200, HEIGHT - 350, 150, 20, BLUE))
        platforms.append(Platform(500, HEIGHT - 450, 200, 20, PURPLE))
        
    elif level == 2:
       
        platforms.append(Platform(0, HEIGHT - 50, WIDTH, 50, DARK_BLUE))  
        platforms.append(Platform(100, HEIGHT - 150, 150, 20, PURPLE))
        platforms.append(Platform(300, HEIGHT - 250, 150, 20, DARK_PURPLE))
        platforms.append(Platform(100, HEIGHT - 350, 150, 20, BLUE))
        platforms.append(Platform(400, HEIGHT - 450, 200, 20, PURPLE))
        platforms.append(Platform(200, HEIGHT - 550, 150, 20, DARK_PURPLE))
        
    elif level == 3:
        
        platforms.append(Platform(0, HEIGHT - 50, WIDTH, 50, DARK_BLUE)) 
        platforms.append(Platform(50, HEIGHT - 150, 100, 20, PURPLE))
        platforms.append(Platform(200, HEIGHT - 250, 100, 20, DARK_PURPLE))
        platforms.append(Platform(350, HEIGHT - 350, 100, 20, BLUE))
        platforms.append(Platform(500, HEIGHT - 450, 100, 20, PURPLE))
        platforms.append(Platform(650, HEIGHT - 550, 100, 20, DARK_PURPLE))
        platforms.append(Platform(300, HEIGHT - 200, 100, 20, BLUE))
        
    return platforms


def create_enemies(level):
    enemies = []
    
    if level == 1:
        enemies.append(Enemy(300, HEIGHT - 90))
        enemies.append(Enemy(500, HEIGHT - 290))
        
    elif level == 2:
        enemies.append(Enemy(200, HEIGHT - 90))
        enemies.append(Enemy(400, HEIGHT - 290))
        enemies.append(Enemy(300, HEIGHT - 490))
        
    elif level == 3:
        enemies.append(Enemy(150, HEIGHT - 90))
        enemies.append(Enemy(350, HEIGHT - 190))
        enemies.append(Enemy(550, HEIGHT - 390))
        enemies.append(Enemy(250, HEIGHT - 490))
        
    return enemies


def create_coins(level):
    coins = []
    
    if level == 1:
        for i in range(5):
            coins.append(Coin(random.randint(50, WIDTH - 50), random.randint(100, HEIGHT - 100)))
            
    elif level == 2:
        for i in range(8):
            coins.append(Coin(random.randint(50, WIDTH - 50), random.randint(100, HEIGHT - 100)))
            
    elif level == 3:
        for i in range(10):
            coins.append(Coin(random.randint(50, WIDTH - 50), random.randint(100, HEIGHT - 100)))
            
    return coins


def check_collision(obj1, obj2):
    return (obj1.x < obj2.x + obj2.width and
            obj1.x + obj1.width > obj2.x and
            obj1.y < obj2.y + obj2.height and
            obj1.y + obj1.height > obj2.y)


def main():
    mario = Mario()
    platforms = create_platforms(mario.current_level)
    enemies = create_enemies(mario.current_level)
    coins = create_coins(mario.current_level)
    door = Door(WIDTH - 100, HEIGHT - 130)
    
    font = pygame.font.SysFont(None, 36)
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    mario.jump()
        
       
        mario.move(platforms)
        
        for enemy in enemies:
            enemy.move(platforms)
            if check_collision(mario, enemy):
                mario.lives -= 1
                mario.reset_position()
                if mario.lives <= 0:
                    game_over_screen(mario.score)
                    return
        
        for coin in coins:
            if not coin.collected and check_collision(mario, coin):
                coin.collected = True
                mario.score += 100
        
        
        all_coins_collected = all(coin.collected for coin in coins)
        
       
        if all_coins_collected and check_collision(mario, door):
            mario.current_level += 1
            if mario.current_level > 3:
                victory_screen(mario.score)
                return
            else:
                platforms = create_platforms(mario.current_level)
                enemies = create_enemies(mario.current_level)
                coins = create_coins(mario.current_level)
                mario.reset_position()
                pygame.display.set_caption(f"Mario Adventure - Fase {mario.current_level}")
        
        
        for y in range(HEIGHT):
            color = (
                int(BLUE[0] * (1 - y/HEIGHT) + PURPLE[0] * (y/HEIGHT)),
                int(BLUE[1] * (1 - y/HEIGHT) + PURPLE[1] * (y/HEIGHT)),
                int(BLUE[2] * (1 - y/HEIGHT) + PURPLE[2] * (y/HEIGHT))
            )
            pygame.draw.line(screen, color, (0, y), (WIDTH, y))
        
        
        for i in range(5):
            cloud_x = (pygame.time.get_ticks() // 50 + i * 200) % (WIDTH + 200) - 100
            cloud_y = 50 + i * 40
            pygame.draw.ellipse(screen, WHITE, (cloud_x, cloud_y, 100, 40))
            pygame.draw.ellipse(screen, WHITE, (cloud_x + 20, cloud_y - 10, 80, 40))
            pygame.draw.ellipse(screen, WHITE, (cloud_x + 40, cloud_y + 10, 80, 40))
        
       
        for platform in platforms:
            platform.draw()
            
      
        for coin in coins:
            coin.draw()
            
       
        for enemy in enemies:
            enemy.draw()
            
       
        if all_coins_collected:
            door.draw()
            
       
        mario.draw()
        
      
        lives_text = font.render(f"Vidas: {mario.lives}", True, WHITE)
        score_text = font.render(f"Pontuação: {mario.score}", True, WHITE)
        level_text = font.render(f"Fase: {mario.current_level}/3", True, WHITE)
        
        screen.blit(lives_text, (10, 10))
        screen.blit(score_text, (10, 50))
        screen.blit(level_text, (WIDTH - 150, 10))
        
       
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

def game_over_screen(score):
    screen.fill((0, 0, 0))
    font_large = pygame.font.SysFont(None, 72)
    font_small = pygame.font.SysFont(None, 36)
    
    game_over_text = font_large.render("GAME OVER", True, RED)
    score_text = font_small.render(f"Pontuação Final: {score}", True, WHITE)
    restart_text = font_small.render("Pressione R para reiniciar ou Q para sair", True, WHITE)
    
    screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 50))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 20))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 70))
    
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    waiting = False
                    main()
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


def victory_screen(score):
    screen.fill((0, 100, 0))
    font_large = pygame.font.SysFont(None, 72)
    font_small = pygame.font.SysFont(None, 36)
    
    victory_text = font_large.render("VITÓRIA!", True, YELLOW)
    score_text = font_small.render(f"Pontuação Final: {score}", True, WHITE)
    restart_text = font_small.render("Pressione R para jogar novamente ou Q para sair", True, WHITE)
    
    screen.blit(victory_text, (WIDTH//2 - victory_text.get_width()//2, HEIGHT//2 - 50))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 + 20))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 70))
    
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    waiting = False
                    main()
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

if __name__ == "__main__":
    main()