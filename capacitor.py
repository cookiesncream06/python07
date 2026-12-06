from ex1.transform_factory import TransformCreatureFactory
from ex1.healing_factory import HealingCreatureFactory


def test_healing(factory: HealingCreatureFactory) -> None:
    base = factory.create_base()
    print("base:")
    print(base.describe())
    attacking = base.attack()
    print(attacking)
    healing = base.heal()
    print(healing)

    evolved = factory.create_evolved()
    print("evolved:")
    print(evolved.describe())
    attacking = evolved.attack()
    print(attacking)
    healing = evolved.heal()
    print(healing)


def test_transform(factory: TransformCreatureFactory) -> None:
    base = factory.create_base()
    print("base:")
    print(base.describe())
    attacking = base.attack()
    print(attacking)
    transforming = base.transform()
    print(transforming)
    attacking = base.attack()
    print(attacking)
    reverting = base.revert()
    print(reverting)

    evolved = factory.create_evolved()
    print("evolved:")
    print(evolved.describe())
    attacking = evolved.attack()
    print(attacking)
    transforming = evolved.transform()
    print(transforming)
    attacking = evolved.attack()
    print(attacking)
    reverting = evolved.revert()
    print(reverting)


if __name__ == "__main__":

    healing_creatures = HealingCreatureFactory()
    transform_creatures = TransformCreatureFactory()

    print("Testing Creature with healing capability")
    test_healing(healing_creatures)

    print("\nTesting Creature with transform capability")
    test_transform(transform_creatures)
