import pygame
import random


FPS = 60 
WIDTH = 500
HEIGHT = 600


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

# 遊戲初始化 and 創建視窗
pygame.init()
pygame.display.set_caption("第一個遊戲")
screen = pygame.display.set_mode(size=(WIDTH, HEIGHT))
clock = pygame.time.Clock() # 創建Clock物件


class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((50, 40)) # pygame的平面, 寬50, 高40
        self.image.fill(GREEN) # 填滿綠色
        self.rect = self.image.get_rect() # 把它框起來定位
        # self.rect.center = (WIDTH/2, HEIGHT/2) # 顯示在畫面中間
        self.rect.centerx = WIDTH/2
        self.rect.bottom = HEIGHT - 10

        self.speedx = 8
    
    def update(self):
        key_pressed = pygame.key.get_pressed() # 回傳所有鍵盤被按的布林值
        if key_pressed[pygame.K_RIGHT]:
            self.rect.x += 8
        if key_pressed[pygame.K_LEFT]:
            self.rect.x -= 8

        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.left < 0:
            self.rect.left = 0
    
    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites.add(bullet)
        bullets.add(bullet)


class Rock(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((30, 40)) # pygame的平面, 寬50, 高40
        self.image.fill(RED) # 填滿紅色
        self.rect = self.image.get_rect() # 把它框起來定位
        self.rect.x = random.randrange(0, WIDTH - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.speedy = random.randrange(2, 10)
        self.speedx = random.randrange(-2, 3)
    
    def update(self):
        self.rect.y += self.speedy
        self.rect.x += self.speedx
        # 超出底部, 右邊, 左邊 重置
        if self.rect.top > HEIGHT or self.rect.left > WIDTH or self.rect.right < 0:
            self.rect.x = random.randrange(0, WIDTH - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.speedy = random.randrange(2, 10)
            self.speedx = random.randrange(-2, 3)


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((10, 20))
        self.image.fill(YELLOW) # 填滿黃色
        self.rect = self.image.get_rect() # 把它框起來定位
        self.rect.centerx = x
        self.rect.bottom = y
        self.speedy = -10
        
    def update(self):
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill() # 刪除Sprite物件


all_sprites = pygame.sprite.Group() # 創建sprite群組
player = Player() # 創建player
all_sprites.add(player) # 加入群組

rocks = pygame.sprite.Group() # 創建石頭群組
bullets = pygame.sprite.Group() # 創建子彈群組

for i in range(8):
    rock = Rock()
    all_sprites.add(rock)
    rocks.add(rock)

running = True

# 遊戲迴圈
while running:
    clock.tick(FPS) # 1秒鐘內最多只能執行10次
    # 取得輸入
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False  
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot() # 射擊
    
    # 更新遊戲
    all_sprites.update() # 對all_sprites群組裡面每一個物件update函式
    hits = pygame.sprite.groupcollide(rocks, bullets, True, True) # 後面兩個布林值表示碰撞後是否刪除, 回傳值為字典
    for hit in hits:
        rock = Rock() # 新增石頭
        # 加入群組
        all_sprites.add(rock) 
        rocks.add(rock)

    # 畫面顯示
    screen.fill(color=BLACK) # RGB color
    all_sprites.draw(screen) # 將所有sprite畫到screen上
    pygame.display.update() # 畫面更新
 
    
pygame.quit()