from .battle_strategy import BattleStrategy
from ex1.transform_capability import TransformCapability
from ex0.creature import Creature
from .invalid_strategy import InvalidStrategy


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> str:
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategy(
                f"Invalid Creature '{creature.name}' "
                f"for this aggressive strategy")

        transforming = creature.transform()
        attacking = creature.attack()
        reverting = creature.revert()

        return f"{transforming}\n{attacking}\n{reverting}"
