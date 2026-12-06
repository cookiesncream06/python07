from ex0.flame_factory import FlameFactory
from ex0.aqua_factory import AquaFactory
from ex0.create_factory import CreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    print(base.describe())
    print(base.attack())

    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def test_battle(
    flame_factory: CreatureFactory,
    aqua_factory: CreatureFactory
) -> None:
    flame = flame_factory.create_base()
    aqua = aqua_factory.create_base()

    print(flame.describe())
    print("vs.")
    print(aqua.describe())
    print("fight!")
    print(flame.attack())
    print(aqua.attack())


if __name__ == "__main__":

    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()

    print("Testing factory")
    test_factory(flame_factory)

    print("\nTesting factory")
    test_factory(aqua_factory)

    print("\nTesting battle")
    test_battle(flame_factory, aqua_factory)
