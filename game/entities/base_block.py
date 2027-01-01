from __future__ import annotations

from typing import TYPE_CHECKING

from game.entities.game_object import GameObject

if TYPE_CHECKING:
    from game.entities.physics_object import PhysicsObject
    from game.stage.stage_context import StageContext


class Block(GameObject):
    """物体の移動を遮る地面やブロックの基底クラス。"""

    def on_hit_from_below(self, hitter: PhysicsObject, stage: StageContext) -> None:
        """下からぶつかったときに呼ばれる。反応が必要なブロックで再定義する。"""
