from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class representing a character."""

    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor for Character.

        Args:
            first_name: First name of the character
            is_alive: Whether the character is alive, default True
        """
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Change the health state of the character to dead."""
        self.is_alive = False


class Stark(Character):
    """Class representing a Stark character."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor for Stark.

        Args:
            first_name: First name of the character
            is_alive: Whether the character is alive, default True
        """
        super().__init__(first_name, is_alive)


def main():
    """Main function for testing the classes."""
    try:
        Ned = Stark("Ned")
        print(Ned.__dict__)
        print(Ned.is_alive)
        Ned.die()
        print(Ned.is_alive)
        print(Ned.__doc__)
        print(Ned.__init__.__doc__)
        print(Ned.die.__doc__)
        print("---")
        Lyanna = Stark("Lyanna", False)
        print(Lyanna.__dict__)
        # hodor = Character("hodor")
    except TypeError as e:
        print(f"TypeError: {e}")


if __name__ == "__main__":
    main()
