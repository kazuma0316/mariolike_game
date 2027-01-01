from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.entities.game_object import GameObject

if TYPE_CHECKING:
    from game.stage.stage_context import StageContext


class PhysicsObject(GameObject):
    """速度と接地状態を持ち、重力や地形の影響を受ける物体。"""

    def __init__(self, pos: tuple[float, float], image: pygame.Surface) -> None:
        super().__init__(pos, image)
        self.vel = pygame.Vector2()
        self.on_ground = False

    def update(self, stage: StageContext) -> None:
        """そのフレームの物理移動を行う。"""
        self.move(stage)

    def move(self, stage: StageContext) -> None:
        """重力を適用し、ステージの地形と判定しながら移動する。"""
        # 重力と仮の床の処理は Issue #3 で実装する。
