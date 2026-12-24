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
│   ├── game_object.py   … 基底クラス（A・Bで最初に作る）
│   ├── player.py        … プレイヤー（B）
│   ├── enemy.py         … 敵の基底クラス＋各種の敵（C）
│   ├── block.py         … ブロック各種（D）
│   └── item.py          … アイテム各種（D）
├── stage/
│   ├── stage.py         … マップを読み込んでオブジェクトを並べる（B）
│   └── stage1.txt       … ステージのデータ（D）
└── assets/              … 画像、音（D中心、全員）
```