from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from game.entities.base_block import Block
    from game.entities.base_enemy import Enemy
    from game.entities.base_item import Item
    from game.entities.physics_object import PhysicsObject


class StageContext(Protocol):
    """各オブジェクトに公開する、ステージの属性と操作。"""

    score: int

    @property
    def player(self) -> PhysicsObject:
        """ステージで操作するプレイヤー。"""
        ...

    @property
    def solids(self) -> list[Block]:
        """当たり判定の対象になる地面とブロック。"""
        ...

    @property
    def enemies(self) -> list[Enemy]:
        """現在ステージにいる敵。"""
        ...

    @property
    def items(self) -> list[Item]:
        """現在ステージにあるアイテムやゴール。"""
        ...

    def spawn(self, obj: Block | Enemy | Item) -> None:
        """オブジェクトを種類に対応する一覧へ追加する。"""
        ...

    def clear(self) -> None:
        """ステージクリアを通知し、クリア画面への切り替えを要求する。"""
        ...
