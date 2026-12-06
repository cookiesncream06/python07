from .creature import Creature
import abc


class CreatureFactory(abc.ABC):

    @abc.abstractmethod
    def create_base(self) -> Creature:
        pass

    @abc.abstractmethod
    def create_evolved(self) -> Creature:
        pass
