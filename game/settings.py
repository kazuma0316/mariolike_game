"""画面・マス目・物理に使う共通の設定。"""

# 画面サイズと1マスの大きさの案（px）。
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 450
TILE_SIZE = 50

# ゲームループの目標フレームレート。
FPS = 60

# サンプルの秒単位の設定を、固定フレーム更新で使う単位に換算する。
GRAVITY = 1800.0 / FPS ** 2  # px/フレーム²（下向き）
PLAYER_MOVE_SPEED = 300.0 / FPS  # px/フレーム
PLAYER_JUMP_SPEED = 650.0 / FPS  # px/フレーム（上向きの初速の大きさ）
MAX_FALL_SPEED = 20.0  # px/フレーム（下向きの上限）
