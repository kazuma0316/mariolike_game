from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from game.entities.physics_object import PhysicsObject

if TYPE_CHECKING:
    from game.stage.stage_context import StageContext


class Enemy(PhysicsObject, ABC):
    """移動方針を決めてから物理移動する敵の抽象クラス。"""

    def update(self, stage: StageContext) -> None:
        """移動方針を先に決め、同じフレームで物理移動する。"""
        self.decide_move(stage)
        super().update(stage)

    @abstractmethod
    def decide_move(self, stage: StageContext) -> None:
        """このフレームにどう動くかを決め、必要に応じて速度を設定する。"""

    def on_stomped(self, player: PhysicsObject, stage: StageContext) -> None:
        """プレイヤーに上から踏まれたときに呼ばれる。"""

    def on_touch_player(self, player: PhysicsObject, stage: StageContext) -> None:
        """プレイヤーに横から触れたときに呼ばれる。"""
