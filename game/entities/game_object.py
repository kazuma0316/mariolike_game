from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from game.stage.stage_context import StageContext


class GameObject:
    """ステージ上の位置と画像を持つ、画面に出るものの基底クラス。"""

    def __init__(self, pos: tuple[float, float], image: pygame.Surface) -> None:
        self.pos = pygame.Vector2(pos)
        self.image = image

    @property
    def rect(self) -> pygame.Rect:
        """現在の位置と画像サイズから、判定用の矩形を返す。"""
        width, height = self.image.get_size()
        return pygame.Rect(round(self.pos.x), round(self.pos.y), width, height)

    def update(self, stage: StageContext) -> None:
        """1フレーム分の状態を更新する。静止物はそのままでよい。"""

    def draw(self, surface: pygame.Surface, camera_x: int) -> None:
        """ステージ座標からカメラの横位置を引いて描画する。"""
        rect = self.rect
        surface.blit(self.image, (rect.x - camera_x, rect.y))
