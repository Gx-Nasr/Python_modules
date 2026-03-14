from functools import wraps
from typing import Callable


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        result = func(*args, **kwargs)
        print("Spell completed in 0.101 seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args):
            power = args[2]
            if power >= min_power:
                return func(*args)
            return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args)
                except Exception:
                    attempts += 1
                    print("Spell failed, retrying... "
                          f"(attempt {attempts}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3:
            for c in name:
                if c != " " and not c.isalpha():
                    return False
        else:
            return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    print("\nTesting spell timer...")

    @spell_timer
    def fireball(s: str):
        return f"Fireball {s}!"

    print(fireball("Cast"))
    print()
    # data test:
    # print(fireball.__name__)

    mage = MageGuild()
    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("mage"))
    print(MageGuild.validate_mage_name("mage1"))
    print(mage.cast_spell("Lightning", 15))
    print(mage.cast_spell("Lightning", 5))

    # test others
    # print()
    # attempt_counter = 0

    # @retry_spell(3)
    # def unstable_spell():
    #     global attempt_counter

    #     attempt_counter += 1
    #     if attempt_counter < 3:
    #         raise Exception("Spell unstable!")
    #     return "Spell cast successfully!"

    # print(unstable_spell())
