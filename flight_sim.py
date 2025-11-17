import pygame
import sys
import math
import random

# --- 基本設定 ---
WIDTH, HEIGHT = 1200, 700
FPS = 60

# 顏色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
LIGHT_GRAY = (100, 100, 100)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)


# --- 資料結構 ---

class Airport:
    def __init__(self, name, pos):
        """
        name: 機場名稱 (字串)
        pos: (x, y) tuple，畫面座標
        """
        self.name = name
        self.x, self.y = pos
        self.radius = 10

    def draw(self, surf, font):
        # 畫機場圓點
        pygame.draw.circle(surf, GREEN, (int(self.x), int(self.y)), self.radius)
        # 畫機場名稱
        label = font.render(self.name, True, WHITE)
        surf.blit(label, (self.x + 12, self.y - 12))


class Plane:
    def __init__(self, start_airport, dest_airport, speed=120):
        """
        start_airport: Airport 物件，起點
        dest_airport: Airport 物件，目的地
        speed: 飛行速度 (pixel / second)
        """
        self.current_airport = start_airport
        self.dest_airport = dest_airport
        self.x = start_airport.x
        self.y = start_airport.y
        self.speed = speed
        self.color = YELLOW

        # 用來畫機身方向
        self.angle = 0.0

    def set_new_route(self, airports):
        """當飛機抵達機場後，選一個新的目的地"""
        self.current_airport = self.dest_airport
        candidates = [a for a in airports if a != self.current_airport]
        self.dest_airport = random.choice(candidates)
        # 從目前機場中心重新出發
        self.x = self.current_airport.x
        self.y = self.current_airport.y

    def update(self, dt, airports):
        """
        dt: 每 frame 的時間 (秒)
        airports: 全部機場列表，用於選新目的地
        """
        dx = self.dest_airport.x - self.x
        dy = self.dest_airport.y - self.y
        dist = math.hypot(dx, dy)

        # 如果距離已經很近，當作抵達
        if dist < 5:
            self.set_new_route(airports)
            return

        # 正規化方向向量
        if dist > 0:
            vx = dx / dist
            vy = dy / dist
        else:
            vx, vy = 0, 0

        # 依速度與時間前進
        self.x += vx * self.speed * dt
        self.y += vy * self.speed * dt

        # 計算角度，用於旋轉飛機圖形（畫小三角形）
        self.angle = math.degrees(math.atan2(-vy, vx))  # y 軸反向，所以是 -vy

    def draw(self, surf):
        """
        畫一架小飛機（以三角形表示）
        """
        # 機身長度與寬度
        size = 12
        half_w = 6

        # 以 (0,0) 為基準設計飛機形狀，再旋轉再平移到 (self.x, self.y)
        # 飛機三個點：機頭、左翼、右翼
        points = [
            (size, 0),       # 機頭
            (-size, -half_w),  # 左後
            (-size, half_w),   # 右後
        ]

        # 角度轉為弧度以便計算
        rad = math.radians(self.angle)
        cos_a = math.cos(rad)
        sin_a = math.sin(rad)

        rotated_points = []
        for px, py in points:
            rx = px * cos_a - py * sin_a
            ry = px * sin_a + py * cos_a
            rotated_points.append((self.x + rx, self.y + ry))

        pygame.draw.polygon(surf, self.color, rotated_points)

        # 畫前往目的地的細線 (航線)
        pygame.draw.line(
            surf,
            LIGHT_GRAY,
            (int(self.x), int(self.y)),
            (int(self.dest_airport.x), int(self.dest_airport.y)),
            1,
        )


# --- 主程式 ---

def create_airports():
    """建立幾個固定位置的機場，你可以自己改座標 / 名稱"""
    airports = [
        Airport("A1", (150, 100)),
        Airport("A2", (400, 80)),
        Airport("A3", (800, 140)),
        Airport("A4", (1050, 120)),
        Airport("B1", (200, 400)),
        Airport("B2", (500, 320)),
        Airport("B3", (900, 360)),
        Airport("C1", (250, 600)),
        Airport("C2", (650, 620)),
        Airport("C3", (1050, 540)),
    ]
    return airports


def create_planes(airports, plane_count=15):
    """建立多架飛機，每架隨機起降機場與速度"""
    planes = []
    for _ in range(plane_count):
        start = random.choice(airports)
        dest_candidates = [a for a in airports if a != start]
        dest = random.choice(dest_candidates)
        speed = random.randint(80, 180)  # 不同飛機速度不同
        planes.append(Plane(start, dest, speed))
    return planes


def draw_background(surf):
    """畫簡單的地圖背景（網格 + 略微漸層）"""
    surf.fill((10, 20, 40))

    # 畫淡淡的網格，讓畫面有地圖感
    grid_spacing = 50
    for x in range(0, WIDTH, grid_spacing):
        pygame.draw.line(surf, (30, 40, 60), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, grid_spacing):
        pygame.draw.line(surf, (30, 40, 60), (0, y), (WIDTH, y))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pygame 飛機模擬器 (多機場、多飛機)")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 16)

    airports = create_airports()
    planes = create_planes(airports, plane_count=25)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0  # 轉成秒

        # --- 處理事件 ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # 按 ESC 離開
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # --- 更新狀態 ---
        for plane in planes:
            plane.update(dt, airports)

        # --- 繪圖 ---
        draw_background(screen)

        # 畫機場
        for ap in airports:
            ap.draw(screen, font)

        # 畫飛機
        for plane in planes:
            plane.draw(screen)

        # 畫 HUD 文字資訊
        info1 = font.render(f"Airports: {len(airports)}", True, WHITE)
        info2 = font.render(f"Planes: {len(planes)}", True, WHITE)
        info3 = font.render("ESC 離開", True, WHITE)
        screen.blit(info1, (10, 10))
        screen.blit(info2, (10, 30))
        screen.blit(info3, (10, 50))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
