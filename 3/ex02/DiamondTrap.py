from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Class representing King Joffrey Baratheon,
    inheriting from both Baratheon and Lannister."""

    def __init__(self, first_name: str, is_alive: bool = True):
        """Constructor for King.

        Args:
            first_name: First name of the character
            is_alive: Whether the character is alive, default True
        """
        super().__init__(first_name, is_alive)

    def set_eyes(self, color: str):
        """Set the eyes color.

        Args:
            color: New eye color
        """

        self.__dict__['eyes'] = color

    def get_eyes(self):
        """Get the eyes color."""
        return self.__dict__['eyes']

    eyes = property(get_eyes, set_eyes, doc="Property for eyes")

    def set_hairs(self, color: str):
        """Set the hairs color.

        Args:
            color: New hair color
        """
        self.__dict__['hairs'] = color

    def get_hairs(self):
        """Get the hairs color."""
        return self.__dict__['hairs']

    hairs = property(get_hairs, set_hairs, doc="Property for hairs")


def main():
    """Main function for testing the King class."""
    Joffrey = King("Joffrey")
    print(Joffrey.__dict__)
    Joffrey.set_eyes("blue")
    Joffrey.set_hairs("light")
    print(Joffrey.get_eyes())
    print(Joffrey.get_hairs())
    print(Joffrey.__dict__)

    print("\n--- Extra Visual Tests ---")

    print("[1] Testing Properties directly:")
    Joffrey.eyes = "green"
    Joffrey.hairs = "blonde"
    print(f"Direct access -> eyes: {Joffrey.eyes}, hairs: {Joffrey.hairs}")
    print(Joffrey.__dict__)
    print("\n[2] Testing Method Resolution Order (C3 Linearization):")
    mro_names = [cls.__name__ for cls in King.mro()]
    print(f"King's MRO: {' -> '.join(mro_names)}")
    print("\n[3] Testing inherited magic methods (__str__ and __repr__):")
    print(f"str(Joffrey) : {Joffrey}")
    print(f"repr(Joffrey): {repr(Joffrey)}")


if __name__ == "__main__":
    main()
