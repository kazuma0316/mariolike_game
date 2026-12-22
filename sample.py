import pygame

pygame.init()

WIDTH = 800
HEIGHT = 450

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Action")
clock = pygame.time.Clock()

# プレイヤーの位置と大きさ
x = 100.0
y = 340.0
player = pygame.Rect(int(x), int(y), 40, 60)

# 地面
ground = pygame.Rect(0, 400, WIDTH, 50)

# 移動に使う値
MOVE_SPEED = 300   # 横の移動速度：ピクセル/秒
JUMP_SPEED = 650   # ジャンプの初速
GRAVITY = 1800    # 重力による加速度

velocity_y = 0.0
on_ground = True
running = True

while running:
    # 前フレームからの経過時間を秒に変換
    dt = min(clock.tick(60) / 1000.0, 0.05)

    # ① イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and on_ground:
                velocity_y = -JUMP_SPEED
                on_ground = False

    if not running:
        break

    # ② 左右移動
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= MOVE_SPEED * dt
    if keys[pygame.K_RIGHT]:
        x += MOVE_SPEED * dt

    # 画面の左右から出ないようにする
    x = max(0.0, min(x, WIDTH - player.width))

    # ③ 重力と縦移動
    velocity_y += GRAVITY * dt
    y += velocity_y * dt

    # 画面の横幅全体にある地面への着地だけを処理
    if y + player.height >= ground.top and velocity_y >= 0:
        y = ground.top - player.height
        velocity_y = 0.0
        on_ground = True

    # 計算した位置を描画用のRectに反映
    player.topleft = (round(x), round(y))

    # ④ 描画
    screen.fill((135, 206, 235))
    pygame.draw.rect(screen, (100, 180, 80), ground)
    pygame.draw.rect(screen, (220, 60, 60), player)

    pygame.display.flip()

pygame.quit()