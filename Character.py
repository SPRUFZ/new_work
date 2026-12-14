class Character:
    # initilize this character's profle and starting resources.
    def __init__(self, name, role, attack_power):
        if isinstance(attack_power, bool) or not isinstance(attack_power, int):
            raise ValueError("Attack power must be a whole number between 1 and 50.")
        if not 1 <= attack_power <= 50:
            raise ValueError("Attack power must be a whole number between 1 and 50.")

        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    # disply this character's name, role, health, attack power, and potions.
    def show_info(self):
        print(
            f"{self.name} | {self.role.title()} | Health {self.health}/100 "
            f"| Attack {self.attack_power} | Potions {self.potions}"
        )

    # attack anohter charcter by reducing the taget object's health.
    def attack(self, target):
        if self.health == 0:
            print(f"{self.name} is knocked out and cannot attack.")
            return
        if target.health == 0:
            print(f"{target.name} is knocked out and cannot be attacked.")
            return

        target.health = max(0, target.health - self.attack_power)
        print(f"{self.name} attacks {target.name} for {self.attack_power} damage.")
        print(f"{target.name} has {target.health}/100 health remaining.")
        if target.health == 0:
            print(f"{target.name} was knocked out!")

    # spend a potoin to restor up to 25 health when possible.
    def use_potion(self):
        if self.health == 0:
            print(f"{self.name} is knocked out and cannot use a potion.")
            return
        if self.health == 100:
            print(f"{self.name} already has full health.")
            return
        if self.potions == 0:
            print(f"{self.name} has no potions left.")
            return

        self.potions -= 1
        self.health = min(100, self.health + 25)
        print(f"{self.name} now has {self.health}/100 health and {self.potions} potions.")

    # increase attack power by 5 without exceeding the maximum of 50.
    def train(self):
        if self.health == 0:
            print(f"{self.name} needs to rest before training.")
            return

        self.attack_power = min(50, self.attack_power + 5)
        print(f"{self.name}'s attack power is now {self.attack_power}.")

    # recover up to 30 health, including from a knocked-out state.
    def rest(self):
        self.health = min(100, self.health + 30)
        print(f"{self.name} now has {self.health}/100 health.")

    # replace the character's name after trimming surrounding whitespace.
    def change_name(self, new_name):
        cleaned_name = new_name.strip()
        if not cleaned_name:
            print("Name cannot be blank.")
            return False

        self.name = cleaned_name
        print(f"Name changed to {self.name}.")
        return True

    # set a supported role after trimming and making the input lowercase.
    def change_role(self, new_role):
        cleaned_role = new_role.strip().lower()
        if cleaned_role not in {"warrior", "mage", "archer"}:
            print("Role must be warrior, mage, or archer.")
            return False

        self.role = cleaned_role
        print(f"{self.name}'s role changed to {self.role.title()}.")
        return True

    # set attack power only when it is a whole number from 1 through 50.
    def change_attack_power(self, new_power):
        if isinstance(new_power, bool) or not isinstance(new_power, int) or not 1 <= new_power <= 50:
            print("Attack power must be a whole number between 1 and 50.")
            return False

        self.attack_power = new_power
        print(f"{self.name}'s attack power is now {self.attack_power}.")
        return True
