import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random 15-character lowercase string as an ID."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student dataclass with name, surname, active status, login and id."""
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self):
        """Initialize login from name and surname after init."""
        self.login = self.name[0].upper() + self.surname.lower()


def main():
    """Main function to test the Student dataclass."""
    try:
        student_good = Student(name="Edward", surname="agle")
        print(student_good)
    except Exception as e:
        print(f"Unexpected error: {e}")

    print("\n--- Testing id init blocking ---")
    try:
        student_bad = Student(name="Edward", surname="agle", id="toto")
        print(student_bad)
    except TypeError as e:
        print(f"TypeError correctly caught: {e}")


if __name__ == "__main__":
    main()
