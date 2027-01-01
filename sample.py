import pygame

from game import settings

pygame.init()

screen = pygame.display.set_mode(
    (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
)
pygame.display.set_caption("2D Action")
clock = pygame.time.Clock()

# 地面
ground = pygame.Rect(
    0,
    settings.SCREEN_HEIGHT - settings.TILE_SIZE,
    settings.SCREEN_WIDTH,
    settings.TILE_SIZE,
)

# プレイヤーの初期位置を床の高さに合わせる。
player = pygame.Rect(0, 0, 40, 60)
player.bottomleft = (100, ground.top)
x, y = map(float, player.topleft)

# サンプルは経過時間を秒で扱うので、速度と加速度を秒単位に換算する。
MOVE_SPEED = settings.PLAYER_MOVE_SPEED * settings.FPS
JUMP_SPEED = settings.PLAYER_JUMP_SPEED * settings.FPS
GRAVITY = settings.GRAVITY * settings.FPS ** 2
MAX_FALL_SPEED = settings.MAX_FALL_SPEED * settings.FPS

velocity_y = 0.0
on_ground = True
running = True

while running:
    # 前フレームからの経過時間を秒に変換
    dt = min(clock.tick(settings.FPS) / 1000.0, 0.05)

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
    x = max(0.0, min(x, settings.SCREEN_WIDTH - player.width))

    # ③ 重力と縦移動
    velocity_y = min(velocity_y + GRAVITY * dt, MAX_FALL_SPEED)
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
