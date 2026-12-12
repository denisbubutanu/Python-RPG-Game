from GameModel import *
from itertools import zip_longest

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
        allies: a dict mapping names (of type str) to Characters.
            Each entry represents an ally the player controls.
        enemies: a dict mapping names (of type str) to Characters.
            Each entry represents an enemy the player must fight.
    """

    def __init__(self, allies):
        """Construct a new game with the specified allies that are controllable by the user
        and enemies that are controlled by the computer

        The game has no enemies or allies initially. These must be added after construction
        using the add_enemy and add_allies method.

        Args:
            player: a Character object representing the player.
        """
        self.allies: dict[str, Character] = {}
        self.enemies: dict[str, Character] = {}

    def __repr__(self):
        """Generate a string showing all data about attributes in the game.

        The enemy dictionary will print one enemy at a time. Keys for
        the dictionary are not shown, since they are always equal to the
        name of the enemy. Similarly for allies.
        """
        double_sep = "\n" + ("=" * 40) + "\n"
        single_sep = "\n" + ("-" * 40) + "\n"
        return "Game Object:" + \
            double_sep + \
            "allies:" + \
            single_sep + \
            single_sep.join([str(e) for e in self.allies.values()]) + \
            str(self.allies) + \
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

    def add_allies(self, ally):
        """Add the specified Character to the dictionary of allies for the game.

        The ally will be inserted into the allies dictionary under a key taken
        from the attribute ally.name.

        Args:
            ally: a Character object representing the ally to add.
        """
        self.allies[ally.name] = ally


    def remaining_allies(self):
        """Return a list of ally Character objects with health > 0.

        The allies are returned in the same relative order they were added to the game
        using the add_allies method.

        Returns:
            A list of undefeated ally Characters.
        """
        remaining_allies_list = []
        for ally in self.allies.values():
            if ally.health > 0:
                remaining_allies_list.append(ally)
            if isinstance(ally, Assassin): #such that assassin characters go first
                try:
                    remaining_allies_list.insert(0, remaining_allies_list.pop(remaining_allies_list.index(ally)))
                except ValueError:
                    continue
        return remaining_allies_list

    def remaining_enemies(self):
        """Return a list of enemy Character objects with health > 0.

        The enemies are returned in the same relative order they were added to the game
        using the add_enemy method.

        Returns:
            A list of undefeated enemy Characters.
        """
        remaining_enemies_list = []
        for enemy in self.enemies.values():
            if enemy.health > 0:
                remaining_enemies_list.append(enemy)
            if isinstance(enemy, Assassin): #such that assassin characters go first
                try:
                    remaining_enemies_list.insert(0, remaining_enemies_list.pop(remaining_enemies_list.index(enemy)))
                except ValueError:
                    continue
        return remaining_enemies_list

    def visible_enemies(self):
        """Return a list of enemy Character objects such that all enemies in this list are visible i.e not invisible.
        This list also includes enemies whose health is 0.

        The enemies are returned in the same relative order they were added to the game
        using the add_enemy method.

        Returns:
            A list of undefeated enemy Characters that are also not invisible.
        """
        remaining_enemies_list = []
        for enemy in self.enemies.values():
            if enemy.isInvisible == False:
                remaining_enemies_list.append(enemy)
            if isinstance(enemy, Assassin): #such that assassin characters go first
                try:
                    remaining_enemies_list.insert(0, remaining_enemies_list.pop(remaining_enemies_list.index(enemy)))
                except ValueError:
                    continue
        return remaining_enemies_list

    def visible_allies(self):
        """Return a list of ally Character objects such that all allies in this list are visible i.e not invisible.
        This list also includes allies whose health is 0.

        The allies are returned in the same relative order they were added to the game
        using the add_allies method.

        Returns:
            A list of undefeated ally Characters that are also not invisible.
        """
        remaining_allies_list = []
        for ally in self.allies.values():
            if ally.isInvisible == False and ally not in remaining_allies_list:
                remaining_allies_list.append(ally)
            if isinstance(ally, Assassin): #such that assassin characters go first
                try:
                    remaining_allies_list.insert(0, remaining_allies_list.pop(remaining_allies_list.index(ally)))
                except ValueError:
                    continue
        return remaining_allies_list

    def print_summary(self):
        """Prints a summary of the current state of the game. It also gives information such as whether an 
        ally is invisible, and also reorders the characters such that assassin type chracters always have the first turn 
        to avoid situations where the assassin instantly dies before getting to have a turn. It also thematically fits their role. 

        This will print to the screen: each character's name and HP.
        """
        print("Allies:")
        assassin_first_list = []
        for ally in self.allies.values():
                assassin_first_list.append(ally)
                if isinstance(ally, Assassin): #such that assassin characters go first
                    try:
                        assassin_first_list.insert(0, assassin_first_list.pop(assassin_first_list.index(ally)))
                    except ValueError:
                        continue
        for e in assassin_first_list:
            if e.isInvisible:
                print(f"\t{e.name} ({type(e).__name__}) (Invisible): {e.health} HP")
            else:
                print(f"\t{e.name} ({type(e).__name__}): {e.health} HP")
        print("Enemies:")
        for e in self.visible_enemies():
            print(f"\t{e.name} ({type(e).__name__}): {e.health} HP")

    def ask_for_character(self, current_character):
        """Prompt for a name and return the corresponding Character object.

        If the player enters an ally's name, this returns the ally's
        Character object. If they enter an enemy name, it returns this enemy's
        Character object. It also keeps track of who the currect turn character is

        Returns:
            A Character object representing the character whose name was entered
            at the prompt.
        """
        while True:
            target_name = input("Enter character name: ")

            if target_name in self.allies:
                return self.allies[target_name]
            elif target_name in self.enemies:
                enemy = self.enemies[target_name]
                return enemy
            else:
                print(f"Invalid character name '{target_name}' entered!")

    def target_selection(self):
       """Helper function to identify the lowest health enemy, who will then get targetted the most for attacks
          This function is to be used by enemies.

        Returns:
            A Character object representing the character who has the lowest health among all allies
        """
       
       allies = self.visible_allies()
       if not allies:
        return None
       
       hp_list = []
       for e in allies:
           if e.health > 0 and e.isInvisible == False:
            hp_list.append(e.health)
        
       lowest_health = min(hp_list)
       for e in allies:
           if e.health == lowest_health:
               return e
           
    def game_turn(self, enemy):

        """Execute one turn for a given enemy character. Enemies can heal another enemy with 0 health,
        summon a fireball if they are a wizard or attack the player, in that order, as well as use items based on the game state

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

        for badguy in self.enemies.values(): #prioritises reviving an enemy if their health is 0
            if badguy.health == 0 and isinstance(enemy.pouch, HealingPotion) and enemy.isInvisible == False:
                print(f"{enemy.name} uses {enemy.pouch} on {badguy.name}")
                enemy.use_item(badguy)
                return
            
        if all(e.isInvisible == True for e in self.visible_allies()): #logic handling what the enemies do when all remaining ally units are invisible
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
                enemy.use_item(self.visible_allies())
                return
            elif isinstance(enemy.pouch, AttackUpPotion): #makes the character try to use an attack increase potion on itself
                    print(f"{enemy.name} uses {enemy.pouch} on {enemy.name}")
                    enemy.use_item(enemy)
                    return

        if isinstance(enemy, Wizard) and enemy.magic >= 3: #makes the wizard try to cast a fireball
            print(f"{enemy.name} summons fireball...")
            enemy.fireball(self.visible_allies())
        elif isinstance(enemy, Archer) and enemy.arrows > 0: #makes the archer try to shoot arrows
            print(f"{enemy.name} shoots an arrow at {self.target_selection().name} for 20 points of damage..")
            enemy.arrow_strike(self.target_selection())
        elif isinstance(enemy, Assassin) and enemy.isInvisible == False: #makes the assassin try to go invisible
            print(f"{enemy.name} goes invisible...")
            enemy.invisibility()
        else: #if all else fails, the characters will simply try attacking
            print(f"{enemy.name} attacks {self.target_selection().name} for {enemy.attack_power} points...")
            enemy.attack(self.target_selection())


    def user_turn(self, ally):
        """Execute one turn for the player-controlled character.

        On the turn, an information summary will be printed, then the user
        will be prompted for input, as described in prompt_user.
        """
        # Print a header with info about the game at the start of enemy turn:
        print_double_separator()
        if ally.isInvisible:
            print(f"User Turn: {ally.name} (Invisible to enemies)") #information for reminding the user which characters are invisible
        else:
            print(f"User Turn: {ally.name}")
        print_separator()
        self.print_summary()
        print_separator()

        # Prompt the user to carry out their turn
        self.prompt_user(ally)

    def prompt_user(self, ally):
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
                this character's status will then be shown (unless the enemy is invisible) and the user will be prompted
                to take another action.
            "pass": command used to pass on the player character's turn. Useful for testing and in edge cases involving assassins whereby the only 
            way to proceed would be to attack yourself.
            "quit" : to exit the game.

        If any other string is entered, the player will be prompted again to enter a valid
        string.
        """
        command = input("Enter Command: ")
        if command == "attack":  # Attack command
            # Ask the player for a target and then attack this Character
            target = self.ask_for_character(ally)
            if target.isInvisible: #logic for handling trying to attack an invisible enemy
                print("This enemy is invisible and cannot be targeted or hit by anything...")
                self.prompt_user(ally)
            else:
                print(f"{ally.name} attacks {target.name} for {ally.attack_power} points...")
                ally.attack(target)
        elif command == "fireball":# Use fireball command
            if isinstance(ally, Wizard) and ally.magic >= 3:
                print(f"{ally.name} summons fireball...")
                ally.fireball(self.visible_enemies())
            elif isinstance(ally, Wizard) and ally.magic < 3:
                print(f"{ally.name} does not have enough magic points!")
                self.prompt_user(ally)
            else:
                print(f"{ally.name} is not a wizard!")
                self.prompt_user(ally)
        elif command == "invisibility":# Use invisibiility command
            if not isinstance(ally, Assassin):
                print(f"{ally.name} is not an assassin!")
                self.prompt_user(ally)
            elif isinstance(ally, Assassin) and not ally.isInvisible:
                print(f"{ally.name} turns invisible...")
                ally.invisibility()
            elif isinstance(ally, Assassin) and ally.isInvisible:
                print(f"{ally.name} is already invisible...")
                self.prompt_user(ally)
        elif command == "arrow":# Use arrow command
            if not isinstance(ally, Archer):
                print(f"{ally.name} is not an archer!")
                self.prompt_user(ally)
            elif isinstance(ally, Archer) and ally.arrows > 0:
                target = self.ask_for_character(ally)
                if target.isInvisible:
                    print("This enemy is invisible and cannot be targeted or hit by anything...")
                    self.prompt_user(ally)
                else:
                    print(f"{ally.name} strikes {target.name} with an arrow for 20 points...")
                    ally.arrow_strike(target)
            elif isinstance(ally, Archer) and ally.arrows <= 0:
                print(f"{ally.name} does not have enough arrows!")
                self.prompt_user(ally)
        elif command == "use":  # Use item command
            if ally.pouch is None:
                print("No item in pouch!")
                self.prompt_user(ally)
            elif isinstance(ally.pouch, Grenade):
                if isinstance(ally, Assassin) and ally.isInvisible:
                    ally.isInvisible = False
                print(f"{ally.name} uses {ally.pouch} on the enemies...")
                ally.use_item(self.visible_enemies())
            else:
                target = self.ask_for_character(ally)
                if target.isInvisible:
                    print("This enemy is invisible and cannot be targeted or hit by anything...")
                    self.prompt_user(ally)
                else:
                    if isinstance(ally.pouch, MagicPotion) and not isinstance(target, Wizard):
                        print(f"{target.name} is not a wizard!")
                        self.prompt_user(ally)
                    else:
                        if isinstance(ally, Assassin) and ally.isInvisible:
                            ally.isInvisible = False
                        print(f"{ally.name} uses {ally.pouch} on {target.name}...")
                        ally.use_item(target)
        elif command == "status": # Print user status
            c = self.ask_for_character(ally)
            if c.isInvisible and c in self.remaining_enemies(): #handling the case where the user tries to see the status of an invisible enemy
                print(f"{c.name} seemed to have just disappeared into thin air and cannot be seen...")
            else:
                # Convert the character object to a string and print it:
                print(str(c))
                # Prompt for another action
            self.prompt_user(ally)
        elif command == "quit":
            raise QuitGameException
        elif command == "pass":
            """ This command is useful for testing and also in edge cases, particularly with assassins, where the player character 
            would be forced to attack itself in order to proceed
            """
            pass
        else:  # The command did not match any known command
            # Print a message then execute another user turn to get another input
            print(f"Unknown command '{command}'!")
            # Prompt for another action
            self.prompt_user(ally)

    def game_over(self):
        """Determine if the game has ended or not, which would happpen when either there are no more enemies or no more allies."""
        return len(self.remaining_enemies()) == 0 or len(self.remaining_allies()) == 0

    def run(self):
        """Run the game until it is over."""
        try:
            while not self.game_over():
                for ally, enemy in zip_longest(self.remaining_allies(), self.remaining_enemies()):
                    if self.game_over():
                        break
                    if ally is not None and ally in self.remaining_allies():
                        self.user_turn(ally)
                        input("Press Enter to continue...")
                    if self.game_over():
                        break
                    if enemy is not None and enemy in self.remaining_enemies():
                        self.game_turn(enemy)
                        input("Press Enter to continue...")
        except QuitGameException:
            print("Quitting game!")
            return

        if len(self.remaining_enemies()) == 0:
            self.print_summary()
            print("You have defeated all enemies!")
        elif len(self.remaining_allies()) == 0:
            self.print_summary()
            print("You were defeated!")
        print("Game Over")