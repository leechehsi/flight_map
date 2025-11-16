import pygame

# 遊戲初始化 and 創建視窗
pygame.init()
pygame.display.set_caption('琦琦的小遊戲')
pygame.display.set_mode(size=(500, 600))
clock =pygame.time.Clock() #創建clock物件

FPS = 30

running = True

# 遊戲迴圈
while running:
    # 取得輸入
    clock.tick(FPS) # 1秒鐘只能執行30次

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("關閉視窗遊戲結束")
            running = False
              
    # 更新遊戲

    # 畫面顯示

    
pygame.quit()