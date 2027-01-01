from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from game.entities.game_object import GameObject

if TYPE_CHECKING:
    from game.entities.physics_object import PhysicsObject
    from game.stage.stage_context import StageContext


class Item(GameObject, ABC):
    """プレイヤーが触れると効果を発生させるものの抽象クラス。"""

    @abstractmethod
    def on_collect(self, player: PhysicsObject, stage: StageContext) -> None:
        """プレイヤーが触れたときの効果を実行する。"""
