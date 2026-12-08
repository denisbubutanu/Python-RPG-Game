from GameModel import *

class QuitGameException(Exception):
    """Exception that signals that the player wants to quit.

    Raises:
        QuitGameException: if the player wants to quit.
    """
    pass

def print_separator(width=80):
    """Print a string of "-" characters.

    Args:
        width: (default: 45) the number of characters to print.
    """
    print("-" * width)


def print_double_separator(width=80):
    """Print a string of "=" equal characters.

    Args:
        width: (default: 45) the number of characters to print.
    """
    print("=" * width)


class Game(object):
    """A class representing the state of our game.

    Attributes:
        player: a Character object representing the player.
        enemies: a dict mapping names (of type str) to Characters.
            Each entry represents an enemy the player must fight.
    """

    def __init__(self, player):
        """Construct a new game with the specified Character as the player.

        The game has no enemies initially. These must be added after construction
        using the add_enemy method.

        Args:
            player: a Character object representing the player.
        """
        self.player: Character = player
        self.enemies: dict[str, Character] = {}

    def __repr__(self):
        """Generate a string showing all data about attributes in the game.

        The enemy dictionary will print one enemy at a time. Keys for
        the dictionary are not shown, since they are always equal to the
        name of the enemy.
        """
        double_sep = "\n" + ("=" * 40) + "\n"
        single_sep = "\n" + ("-" * 40) + "\n"
        return "Game Object:" + \
            double_sep + \
            "player:" + \
            single_sep + \
            str(self.player) + \
            single_sep + \
            "enemies:" + \
            single_sep + \
            single_sep.join([str(e) for e in self.enemies.values()]) + \
            double_sep

    def add_enemy(self, enemy):
        """Add the specified Character to the dictionary of enemies for the game.

        The enemy will be inserted into the enemies dictionary under a key taken
        from the attribute enemy.name.

        Args:
            enemy: a Character object representing the enemy to add.
        """
        self.enemies[enemy.name] = enemy

    def remaining_enemies(self):
        """Return a list of enemy Character objects with health > 0.

        The enemies are returned in the same relative order they were added to the game
        using the add_enemy method.

        Returns:
            A list of undefeated enemy Characters.
        """
        return [enemy for enemy in self.enemies.values() if enemy.health > 0]

    def visible_enemies(self):
        """Return a list of enemy Character objects with health > 0 and such that they are not invisible.

        The enemies are returned in the same relative order they were added to the game
        using the add_enemy method.

        Returns:
            A list of undefeated enemy Characters that are also not invisible. The invisible enemies disappear from this list and are no longer 
            targettable
        """
        return [enemy for enemy in self.enemies.values() if enemy.health > 0 and enemy.isInvisible == False]

    def print_summary(self):
        """Prints a summary of the current state of the game.

        This will print to the screen: each character's name and HP.
        """
        print("Player Character:")
        print(f"\t{self.player.name}: {self.player.health} HP")
        print("Enemies:")
        for e in self.visible_enemies():
            print(f"\t{e.name}: {e.health} HP")

    def ask_for_character(self):
        """Prompt for a name and return the corresponding Character object.

        If the player enters their own name, this return the player's own
        Character object. If they enter an enemy name, it returns this enemy's
        Character object.

        Returns:
            A Character object representing the character whose name was entered
            at the prompt.
        """
        while True:
            # Prompt the user to enter a character name
            target_name = input("Enter character name: ")
            if target_name == "back": #The block above is used to go back on an option you picked if you change your mind
                self.prompt_user()
        
            # If they enter their own name, return the user's Character
            try:
                if target_name == self.player.name:
                    return self.player
                # Otherwise, look up the name in the enemies dictionary
                else:
                    if self.enemies[target_name] and self.enemies[target_name].isInvisible == True:
                        print(f"{target_name} seemed to have just disappeared into thin air and cannot be seen...")
                        self.prompt_user()
                    else:
                        return self.enemies[target_name]
            except KeyError:
                print(f"Invalid character name '{target_name}' entered!")

    def game_turn(self, enemy):

        """Execute one turn for a given enemy character. Enemies can heal another enemy with 0 health,
        summon a fireball if they are a wizard or attack the player, in that order

        Args:
            enemy: a Character object representing the enemy who will take
            this turn.
        """
        # Print a header with info about the game at the start of user turn:
        print_double_separator()
        print(f"Game Turn: {enemy.name}")
        print_separator()
        self.print_summary()
        print_separator()

        # The enemy attacks the current player character:
        for badguy in self.enemies.values(): #prioritises reviving an enemy if their health is 0
            if badguy.health == 0 and isinstance(enemy.pouch, HealingPotion) and enemy.isInvisible == False:
                print(f"{enemy.name} uses {enemy.pouch} on {badguy.name}")
                enemy.use_item(badguy)
                return
            
        if isinstance(self.player, Assassin) and self.player.isInvisible: #logic handling what the enemies do when all player units are invisible
            print(f"{enemy.name} can't see anyone...")
            if isinstance(enemy, Assassin) and enemy.isInvisible == False: #makes the assassin try to go invisible
                print(f"{enemy.name} goes invisible...")
                enemy.invisibility()
            if isinstance(enemy.pouch, HealingPotion): #firstly they try to heal eachother if it is "worth it", i.e if they get full value from the potion
                for badguy in self.visible_enemies():
                    if badguy.health <= badguy.max_health - 30:
                        print(f"{enemy.name} uses {enemy.pouch} on {badguy.name}")
                        enemy.use_item(badguy)
                        return
            elif isinstance(enemy.pouch, MagicPotion): #if not they try to give magic to their wizard if there is one
                for badguy in self.visible_enemies():
                    if isinstance(badguy, Wizard) and badguy.magic < 3:
                        print(f"{enemy.name} uses {enemy.pouch} on {badguy.name}")
                        enemy.use_item(badguy)
                        return
            elif isinstance(enemy.pouch, AttackUpPotion): #if not they try to increase their attack power via the potion
                print(f"{enemy.name} uses {enemy.pouch} on {enemy.name}")
                enemy.use_item(enemy)
                return
            return

        """The below is logic for dealing with the cases where wizards do not have enough magic to cast a fireball or 
        archers do not have enough arrows to shoot or the character is a warrior. They try to heal eachother, if not they try to give magic 
        to their wizard, if not they try to throw a grenade, if not they try to buff their attack power, and lastly they simply attack. 

        Notice, the assassin is not included here as it is an inherently more "greedy" class that is best used solely for offense. They will still 
        use healing potions when their allies have 0 health.
        """
        if (isinstance(enemy, Wizard) and enemy.magic < 3) or (isinstance(enemy, Archer) and enemy.arrows <= 0) or (isinstance(enemy, Warrior)):
            if isinstance(enemy.pouch, HealingPotion): #makes the character try to heal a target
                for badguy in self.visible_enemies():
                    if badguy.health <= badguy.max_health - 30:
                        print(f"{enemy.name} uses {enemy.pouch} on {badguy.name}")
                        enemy.use_item(badguy)
                        return
            elif isinstance(enemy.pouch, MagicPotion):#makes the character try to use a magic potion to restore magic
                for badguy in self.visible_enemies():
                    if isinstance(badguy, Wizard) and badguy.magic < 3:
                        print(f"{enemy.name} uses {enemy.pouch} on {badguy.name}")
                        enemy.use_item(badguy)
                        return
            elif isinstance(enemy.pouch, Grenade): #makes the character try to throw a grenade at enemies
                print(f"{enemy.name} uses {enemy.pouch} on the enemies...")
                enemy.use_item(self.player)
                return
            elif isinstance(enemy.pouch, AttackUpPotion): #makes the character try to use an attack increase potion on itself
                    print(f"{enemy.name} uses {enemy.pouch} on {enemy.name}")
                    enemy.use_item(enemy)
                    return

        if isinstance(enemy, Wizard) and enemy.magic >= 3: #makes the wizard try to cast a fireball
            print(f"{enemy.name} summons fireball...")
            enemy.fireball([self.player])
        elif isinstance(enemy, Archer) and enemy.arrows > 0: #makes the archer try to shoot arrows
            print(f"{enemy.name} shoots an arrow for 20 points of damage..")
            enemy.arrow_strike(self.player)
        elif isinstance(enemy, Assassin) and enemy.isInvisible == False: #makes the assassin try to go invisible
            print(f"{enemy.name} goes invisible...")
            enemy.invisibility()
        else:
            print(f"{enemy.name} attacks {self.player.name} for {enemy.attack_power} points...") #if all else fails, the characters will simply try attacking
            enemy.attack(self.player)

    def user_turn(self):
        """Execute one turn for the player-controlled character.

        On the turn, an information summary will be printed, then the user
        will be prompted for input, as described in prompt_user.
        """

        # Print a header with info about the game at the start of enemy turn:
        print_double_separator()
        print(f"User Turn: {self.player.name}")
        print_separator()
        self.print_summary()
        print_separator()

        # Prompt the user to carry out their turn
        self.prompt_user()

    def prompt_user(self):
        """Prompt the user and execute an action on their character's turn.

        In this turn, the player can enter an action. The player can enter either:
            "attack" : to be prompted for a character name. The player will then attack the
                specified character.
            "fireball": if the player is a wizard, they can summon a fireball to hit all enemies
            "invisibility": if the player is an assassin, they can become invisible to not be targetable by enemies and gain a more powerful
            first attack.
            "arrow": if the player is an archer, they can shoot with a limited resource called arrows that are more powerful than 
            regular attacks and have a chance to critically strike
            "use" : to be prompted for a target name. The specified
                item from the player's inventory will then be used on the specified target.
            "status" : to be prompted for a character name. Detailed information about
                this character's status will then be shown and the user will be prompted
                to take another action.
            "pass": command used to pass on the player character's turn. Useful for testing and in edge cases involving assassins whereby the only 
            way to proceed would be to attack yourself.
            "back": command used to go back from selecting a charactrer to inputting a command if you change your mind about the chosen action
            "quit" : to exit the game.

        If any other string is entered, the player will be prompted again to enter a valid
        string.
        """
        command = input("Enter Command: ")
        # ...then determine which command it is:
        if command == "attack":  # Attack command
            # Ask the player for a target and then attack this Character
            target = self.ask_for_character()
            print(f"{self.player.name} attacks {target.name} for {self.player.attack_power} points...")
            self.player.attack(target)
        elif command == "fireball":# Use fireball command
            if isinstance(self.player, Wizard) and self.player.magic >= 3:
                print(f"{self.player.name} summons fireball...")
                self.player.fireball(self.visible_enemies())
            elif isinstance(self.player, Wizard) and self.player.magic < 3:
                print(f"{self.player.name} does not have enough magic points!")
                self.prompt_user()
            else:
                print(f"{self.player.name} is not a wizard!")
                self.prompt_user()
        elif command == "invisibility":# Use invisibiility command
            if not isinstance(self.player, Assassin):
                print(f"{self.player.name} is not an assassin!")
                self.prompt_user()
            elif isinstance(self.player, Assassin) and not self.player.isInvisible:
                print(f"{self.player.name} turns invisible...")
                self.player.invisibility()
            elif isinstance(self.player, Assassin) and self.player.isInvisible:
                print(f"{self.player.name} is already invisible...")
                self.prompt_user()
        elif command == "arrow":# Use arrow command
            if not isinstance(self.player, Archer):
                print(f"{self.player.name} is not an archer!")
                self.prompt_user()
            elif isinstance(self.player, Archer) and self.player.arrows > 0:
                target = self.ask_for_character()
                print(f"{self.player.name} strikes {target.name} with an arrow for 20 points...")
                self.player.arrow_strike(target)
            elif isinstance(self.player, Archer) and self.player.arrows <= 0:
                print(f"{self.player.name} does not have enough arrows!")
                self.prompt_user()
        elif command == "use":  # Use item command
            if self.player.pouch is None:
                print("No item in pouch!")
                self.prompt_user()
            elif isinstance(self.player.pouch, Grenade):
                if isinstance(self.player, Assassin) and self.player.isInvisible:
                    self.player.isInvisible = False
                print(f"{self.player.name} uses {self.player.pouch} on the enemies...")
                self.player.use_item(self.visible_enemies())
            else:
                target = self.ask_for_character()
                if isinstance(self.player.pouch, MagicPotion) and not isinstance(target, Wizard):
                    print(f"{target.name} is not a wizard!")
                    self.prompt_user()
                else:
                    if isinstance(self.player, Assassin) and self.player.isInvisible:
                        self.player.isInvisible = False
                    print(f"{self.player.name} uses {self.player.pouch} on {target.name}...")
                    self.player.use_item(target)
        elif command == "status": # Print user status
            c = self.ask_for_character()
            # Convert the character object to a string and print it:
            print(str(c))
            # Prompt for another action
            self.prompt_user()
        elif command == "quit":
            raise QuitGameException
        elif command == "pass":
            """ This command is useful for testing and also in edge cases where the player character would be forced to attack 
            itself in order to proceed
            """
            pass
        else:  # The command did not match any known command
            # Print a message then execute another user turn to get another input
            print(f"Unknown command '{command}'!")
            # Prompt for another action
            self.prompt_user()

    def game_over(self):
        """Determine if the game has ended or not.

        The game ends if either the player health is 0 or every enemy's health is zero.

        Returns:
            A bool that is True if the game is now over.
        """

        # If there are no remaining enemies, the player has won and the game is over.
        if len(self.remaining_enemies()) == 0:
            print("You have defeated all enemies!")
            return True
        # Otherwise, see if the player has been defeated. If so, the game is over.
        elif self.player.health == 0:
            print("You were defeated!")
            return True
        return False

    def run(self):
        """Run the game until it is over.
        """
        # Continue to alternate player and enemy turns until the game is overv
        try:
            while not self.game_over():
                # The active player character takes a turn:
                # Execute the user turn:
                self.user_turn()

                # Pause until player presses Enter:
                input("Press Enter to continue...")

                # Each undefeated enemy takes a turn:
                for e in self.remaining_enemies():
                    # Execute the enemy's turn:
                    self.game_turn(e)

                    # Pause until player presses Enter:
                    input("Press Enter to continue...")
        except QuitGameException:
            print("Quitting game!")
            return

        # At this point, the while loop has exited so the game is over.
        # Print a final message and then exit the function.
        print("Game Over")
