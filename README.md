# mariolike_game

## 必要なもの

- Python 3
- pygame

## インストールと実行

### Linux / macOS

```
python3 -m pip install pygame
python3 sample.py
```

### Windows

PowerShell またはコマンドプロンプトで実行．

```
python -m pip install pygame
python sample.py
```

`python` で動かない場合は`py`に置き換える（`py -m pip install pygame` / `py sample.py`）．

それでも動かない場合は，Python を [python.org](https://www.python.org/downloads/) からインストールし，インストーラーで "Add python.exe to PATH" にチェックを入れる．

## ディレクトリ構成
```
game/
├── main.py              … 起動するだけ（A）
├── settings.py          … 画面サイズ、重力、速度などの定数（A）
├── core/
│   ├── game.py          … ゲームループ、画面の切り替え（A）
│   ├── camera.py        … スクロール（A）
│   └── physics.py       … 重力、ブロックとの当たり判定（A）
├── entities/
│   ├── game_object.py   … 画面に出るものの基底クラス（A・B）
│   ├── physics_object.py … 重力や地形の影響を受ける物体の基底クラス（A・B）
│   ├── base_enemy.py    … 敵の基底クラス（A・B）
│   ├── base_block.py    … ブロックの基底クラス（A・B）
│   ├── base_item.py     … アイテムの基底クラス（A・B）
│   ├── player.py        … プレイヤー（B）
│   ├── enemy.py         … 敵の基底クラスを継承した各種の敵（C）
│   ├── block.py         … ブロック各種（D）
│   └── item.py          … アイテム各種（D）
├── stage/
│   ├── stage.py         … マップを読み込んでオブジェクトを並べる（B）
│   ├── stage_context.py … オブジェクト向けのステージの共通インターフェース（A・B）
│   └── stage1.txt       … ステージのデータ（D）
└── assets/              … 画像、音（D中心、全員）
```

## 基底クラスとステージの取り決め（Issue #1 の案）

`GameObject` を `PhysicsObject`、`Block`、`Item` が継承する。プレイヤーと `Enemy` は `PhysicsObject` を継承する。5つの基底クラスのコンストラクターは共通で、左上の座標 `pos` と画像 `image` を受け取る。`Enemy` のサブクラスは `decide_move`、`Item` のサブクラスは `on_collect` を実装する。

| 属性 | 意味 |
| --- | --- |
| `pos: pygame.Vector2` | ステージ内での物体の左上の位置。小数を保持する |
| `image: pygame.Surface` | 描画に使う画像。画像の幅と高さが判定範囲の大きさになる |
| `rect: pygame.Rect` | `pos` を整数に丸めて得る判定用の矩形。位置を変えるときは `pos` を更新する |
| `vel: pygame.Vector2` | 1フレームあたりの速度。`PhysicsObject` で使う |
| `on_ground: bool` | 接地しているかどうか。`PhysicsObject` で使う |

ステージの左上を原点とし、右が `+x`、下が `+y`。位置は px、速度は px/フレーム、加速度は px/フレーム²。1回の `update` は1フレーム分で、ゲームループは60 FPSを想定する。描画時は `camera_x` を引いて画面上の位置を求める。

| メソッド | 呼び出し時の役割 |
| --- | --- |
| `update(stage)` | 1フレーム分の状態を更新する。プレイヤーは入力に応じて速度を設定してから `super().update(stage)` を呼べる |
| `draw(surface, camera_x)` | 描画先 `surface` に、カメラの横位置 `camera_x`（整数の px）を差し引いて画像を描く |
| `PhysicsObject.move(stage)` | 重力を適用し、`stage.solids` との当たり判定を含む移動を行う。`PhysicsObject.update` が呼び出す |
| `Enemy.decide_move(stage)` | 移動方針を決めて速度を設定する。`Enemy.update` が物理移動の前に呼び出す |
| `Block.on_hit_from_below(hitter, stage)` | ブロックに物体 `hitter` が下からぶつかったときに呼ばれる |
| `Enemy.on_stomped(player, stage)` / `Enemy.on_touch_player(player, stage)` | プレイヤーに上から踏まれたとき／横から触れたときに呼ばれる |
| `Item.on_collect(player, stage)` | プレイヤーがアイテムに触れたときに呼ばれる |

`StageContext` は、ステージが各オブジェクトに公開する次の属性とメソッドを定める。

| 属性・メソッド | 用途 |
| --- | --- |
| `player` | ステージのプレイヤーを参照する |
| `solids` / `enemies` / `items` | 地形・敵・アイテムの一覧。接触処理で消えるオブジェクトは対応する一覧から取り除ける |
| `score` | ステージのスコアを読み書きする |
| `spawn(obj)` | ブロック・敵・アイテムを対応する一覧へ追加する |
| `clear()` | ステージクリアを通知し、クリア画面への切り替えを要求する |
