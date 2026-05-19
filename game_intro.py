"""
============================================================
 Pygame 入门示例：方向键控制蓝色小球移动
============================================================
 运行方式：
     在终端中输入：python game_intro.py
     或直接在 VS Code 中右键该文件 → "在终端中运行 Python 文件"

 操作说明：
     方向键 ↑↓←→  控制小球移动
     ESC 键        退出游戏
     关闭窗口      退出游戏

 学习要点：
     1. pygame.init()              初始化 Pygame 所有模块
     2. screen = display.set_mode() 创建游戏窗口
     3. 游戏循环（while running）   让窗口保持打开，持续刷新
     4. 事件处理（pygame.event）    监听键盘、鼠标、关闭等操作
     5. screen.fill()              每帧清屏，否则会有拖影
     6. pygame.draw.circle()       绘制圆形（小球）
     7. display.update()           将绘制的内容显示到屏幕上
     8. Clock.tick(60)             控制帧率为 60 FPS
============================================================
"""

import pygame
import sys
from pygame.locals import *

# ===================== 1. 初始化 Pygame =====================
pygame.init()

# ===================== 2. 游戏窗口设置 =====================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("我的第一个游戏 - 移动小球")

# ===================== 3. 颜色定义（RGB 格式） =====================
BLACK = (0, 0, 0)
BALL_COLOR = (65, 105, 225)  # 皇家蓝
WHITE = (255, 255, 255)

# ===================== 4. 小球属性 =====================
ball_radius = 30
ball_x = SCREEN_WIDTH // 2
ball_y = SCREEN_HEIGHT // 2
ball_speed = 5

# ===================== 5. 字体设置 =====================
font = pygame.font.SysFont("microsoftyahei", 24)

# ===================== 6. 帧率控制 =====================
clock = pygame.time.Clock()
FPS = 60

# ===================== 7. 游戏主循环 =====================
running = True

while running:
    # --- 7a. 事件处理 ---
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False

    # --- 7b. 持续按键检测 ---
    keys = pygame.key.get_pressed()
    if keys[K_LEFT] or keys[K_a]:
        ball_x -= ball_speed
    if keys[K_RIGHT] or keys[K_d]:
        ball_x += ball_speed
    if keys[K_UP] or keys[K_w]:
        ball_y -= ball_speed
    if keys[K_DOWN] or keys[K_s]:
        ball_y += ball_speed

    # --- 7c. 边界限制 ---
    if ball_x - ball_radius < 0:
        ball_x = ball_radius
    if ball_x + ball_radius > SCREEN_WIDTH:
        ball_x = SCREEN_WIDTH - ball_radius
    if ball_y - ball_radius < 0:
        ball_y = ball_radius
    if ball_y + ball_radius > SCREEN_HEIGHT:
        ball_y = SCREEN_HEIGHT - ball_radius

    # --- 7d. 绘制画面 ---
    screen.fill(BLACK)

    pygame.draw.circle(screen, BALL_COLOR, (ball_x, ball_y), ball_radius)

    hint_text = font.render("方向键/WASD 移动 | ESC 退出", True, WHITE)
    screen.blit(hint_text, (20, 20))

    coord_text = font.render(f"小球位置: X={ball_x}  Y={ball_y}", True, WHITE)
    screen.blit(coord_text, (20, 55))

    # --- 7e. 刷新显示 ---
    pygame.display.update()

    # --- 7f. 控制帧率 ---
    clock.tick(FPS)

# ===================== 8. 退出游戏 =====================
pygame.quit()
sys.exit()
