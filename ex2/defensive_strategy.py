from .battle_strategy import BattleStrategy
from ex1.heal_capability import HealCapability
from ex0.creature import Creature
from .invalid_strategy import InvalidStrategy


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> str:
        if not isinstance(creature, HealCapability):
            raise InvalidStrategy(
                f"Invalid Creature '{creature.name}' "
                f"for this defensive strategy")

        attacking = creature.attack()
        healing = creature.heal()

        return f"{attacking}\n{healing}"
