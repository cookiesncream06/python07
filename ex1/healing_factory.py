from ex0.create_factory import CreatureFactory
from .sproutling import Sproutling
from .bloomelle import Bloomelle


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        return Bloomelle()
