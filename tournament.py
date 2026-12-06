from ex0.create_factory import CreatureFactory
from ex1.healing_factory import HealingCreatureFactory
from ex1.transform_factory import TransformCreatureFactory
from ex2.battle_strategy import BattleStrategy
from ex2.normal_strategy import NormalStrategy
from ex2.aggressive_strategy import AggressiveStrategy
from ex2.defensive_strategy import DefensiveStrategy
from ex2.invalid_strategy import InvalidStrategy
from ex0.flame_factory import FlameFactory
from ex0.aqua_factory import AquaFactory


def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]]
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    fighters = []

    for factory, strategy in opponents:
        creature = factory.create_base()
        fighters.append((creature, strategy))

    for i in range(len(fighters)):
        for j in range(i + 1, len(fighters)):
            creature1, strategy1 = fighters[i]
            creature2, strategy2 = fighters[j]

            print("\n* Battle *")
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")

            try:
                print(strategy1.act(creature1))
                print(strategy2.act(creature2))
            except InvalidStrategy as e:
                print(f"Battle error, aborting tournament: {e}")
                return


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    battle([
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ])

    print("\nTournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle([
        (FlameFactory(), AggressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ])

    print("\nTournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), "
          "(Transform+Aggressive) ]")
    battle([
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ])
