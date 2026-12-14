from Character import Character


# create the three adventuers and keep refernces to them in one team list.
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)
characters = [nova, ember, ash]


def choose_character(prompt, show_list=True):
    # valdiate the player's numbered character seletion before indexing the list.
    if show_list:
        for number, character in enumerate(characters, start=1):
            print(f"{number}. {character.name}")

    selection = input(prompt).strip()
    valid_selections = {str(number) for number in range(1, len(characters) + 1)}
    if selection not in valid_selections:
        print("Invalid character selection.")
        return None

    # list indeces start at 0, so subtract 1 from the valid 1-based selection.
    return characters[int(selection) - 1]


def edit_character(character):
    # handle porfile edits; the character methods preserve health and potions.
    print("\nEDIT CHARACTER PROFILE")
    print("1. Change name")
    print("2. Change role")
    print("3. Change attack power")
    print("4. Return to main menu")
    option = input("Choose an option: ").strip()

    if option == "1":
        new_name = input("Enter the new name: ")
        if character.change_name(new_name):
            character.show_info()
    elif option == "2":
        new_role = input("Enter the new role: ")
        if character.change_role(new_role):
            character.show_info()
    elif option == "3":
        new_power_text = input("Enter the new attack power: ").strip()
        if isinstance(new_power_text, str) and new_power_text.isdecimal():
            new_power = int(new_power_text)
            if character.change_attack_power(new_power):
                character.show_info()
        else:
            print("Attack power must be a whole number between 1 and 50.")
    elif option != "4":
        print("Invalid profile menu choice.")


def main():
    # run the repeatin main menu until the player chooses to exit.
    while True:
        print("\nADVENTURE ARENA")
        print("1. View all characters")
        print("2. Attack another character")
        print("3. Use a potion")
        print("4. Train a character")
        print("5. Rest a character")
        print("6. Edit a character's profile")
        print("7. Exit")
        option = input("Choose an option: ").strip()

        if option == "1":
            for character in characters:
                character.show_info()
        elif option == "2":
            attacker = choose_character("Choose an attacker: ")
            if attacker is None:
                continue
            target = choose_character("Choose a target: ", show_list=False)
            if target is None:
                continue
            if attacker is target:
                print("A character cannot attack themselves.")
                continue
            attacker.attack(target)
        elif option in {"3", "4", "5"}:
            character = choose_character("Choose a character: ")
            if character is None:
                continue
            if option == "3":
                character.use_potion()
            elif option == "4":
                character.train()
            else:
                character.rest()
        elif option == "6":
            character = choose_character("Choose a character: ")
            if character is None:
                continue
            edit_character(character)
        elif option == "7":
            print("Thanks for playing Adventure Arena. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please choose 1 through 7.")


if __name__ == "__main__":
    main()


# reflection answers:
# the class is Character. nova, ember, and ash are variables that refer to its objects.
# in nova.attack(ember), nova is self and ember is target.
# ash's health stays the same when nova attacks ember because only the target's health changes.
# if a character with 10 health takes 25 damage, their health is set to 0 and they are knocked out.
# the menu reads nova.name from the object, so it displays the updated name after the object changes.
