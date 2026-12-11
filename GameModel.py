from abc import ABC, abstractmethod
import random

class NotEnoughMagicException(Exception):
    """Exception that signals that the player does not have enough magic to cast
    a spell while playing as a wizard character.

    Raises:
        NotEnoughMagicException: if the player does not have enough magic to cast a spell
        while playing as a wizard character.

    """

class CharacterClassException(Exception):
    """Exception that signals that the player wants to use a magic potion as any
    character other than a wizard.

    Raises:
        CharacterClassException: if the player wants to use a magic potion as any
    character other than a wizard.
    """
    pass

class NotEnoughArrowsException(Exception):
    """Exception that signals that the player does not have enough arrows to cast
    this ability as an archer character

    Raises:
        NotEnoughArrowsException: if the player does not have enough arrows to to cast an 
        ability while playing as the archer character

    """
    pass

class Character:
    """ Class for creating characters.

    Attributes:
        name: define the name of your character as a string
        max_health: define the max health of your character
        attack_power: define the damage per attack your character will inflict on enemies
    """
    def __init__(self, name, max_health, attack_power, isInvisible = False):
        """ Method for creating a new character. Aside from the three attributes, we also define self._health
        which is a protected attribute and self.pouch in which we will later add items.

        Args:
            name: define the name of your character as a string
            max_health: define the max health of your character
            attack_power: define the damage per attack your character will inflict on enemies
            isInvisible: boolean that checks whether this character is invisible
        """
        self.name = name
        self.max_health = max_health
        self.attack_power = attack_power
        self.isInvisible = isInvisible
        self._health = max_health
        self.original_attack_power = attack_power
        self.pouch = None

    @property
    def health(self):

        """ "Getter" method used to make it so that health has a universal property that it can't be
         less than 0 or greater than max_health parameter.

         Returns:
              self._health: protected attribute referring to the current health of a character

        """
        return self._health

    @health.setter
    def health(self, new_health):

        """ "Setter" method used to set health without letting the user directly access the health attribute such that
        it has a universal property that it can't be less than 0 or greater than max_health parameter.

        Args:
            new_health: this is the value that gets changed and compared to 0 or max_health and is then set as the
            current health of the character

        """
        if new_health < 0:
            self._health = 0
        elif new_health >= self.max_health:
            self._health = self.max_health
        else:
            self._health = new_health


    def __str__(self):
        """Method for returning a string representation of
        your character's parameters (name, max health, etc.).

        Returns:
            string representation of
            your character's parameters (name, max health, etc.)
        """
        return f"\n{self.name}\nHP: {self.health}\nAP: {self.attack_power}\nPouch: {self.pouch}\n"

    def __repr__(self):
        """Method for returning a string representation of
        your character's parameters (name, max health, etc.). This is mostly for the
        programmer.

        Returns:
            string representation of
            your character's parameters (name, max health, etc.)
        """
        return f"\nName:{self.name}\nHP:{self.health}\nAP:{self.attack_power}\nPouch:{self.pouch}\n"

    def attack(self, target):
        """Method for "attacking" a target character. This is done by
        subtracting the attack power of the ally that is currently attacking from the target's current health. If the attack came from an Assassin 
        character, we remove their invisibility and revert their attack. If the attack came from a Warrior character, they heal some health.
        Regardless, the attack of the character in question is reverted to its original value which also makes it such that attack potions
        only last until an attack is cast. 

        Args:
            target: any created character, be it ally or an enemy
        """

        updated_health = target.health - self.attack_power
        target.health = updated_health
        if target.health < 0:
            target.health = 0
        if (isinstance(self, Assassin) and self.isInvisible):
            self.isInvisible = False
        if isinstance(self, Warrior):
            self.health = self.health + 10
        if self.attack_power > self.original_attack_power:
            self.attack_power = self.original_attack_power


    def add_to_pouch(self, item):
        """Method for adding an item to your pouch, initially defined as None. Only adds
        this item to your pouch if the number of uses of the item is more than 0. Additionally, Warrior characters benefit from 
        and extra use of whatever they stash in their inventory

        Args:
            item: item that you wish to add to your pouch
        """
        if item.num_uses > 0:
            self.pouch = item
            if isinstance(self, Warrior):
                item.num_uses += 1
        else:
            pass

    def use_item(self, target):
        """Method for using the item in your pouch and gaining its effects. If the number of
        uses of your item is 0, it sets your pouch to None.

        Args:
            target: target character you wish to use the item on
        """
        if self.pouch.num_uses >= 1:
            self.pouch.apply_effect(target)
            self.pouch.num_uses = self.pouch.num_uses - 1
            if self.pouch.num_uses == 0:
                self.pouch = None
            else:
                pass
        elif self.pouch.num_uses == 0:
            self.pouch = None
        else:
            pass


class Warrior(Character):

    """ Character subclass for defining a Warrior character. Warriors have an additional use of whatever item they have stored. They are by 
    default the units with the most health points. They also heal themselves for some health upon attacking a character.

    Attributes:
        name: define the name of your character as a string
        max_health: define the max health of your character
        attack_power: define the damage per attack your character will inflict on enemies

    """
    def __init__(self, name):

        """ Constructor for creating a new warrior character.

        Args:
            name: define the name of your character as a string

        """
        super().__init__(name, max_health = 100, attack_power = 15)


    def __str__(self):
        """Method for returning a string representation of
        your character's parameters (name, max health, etc.).

        Returns:
            string representation of
            your character's parameters (name, max health, etc.)
        """
        return f"\n{self.name} (Warrior)\nHP: {self.health}\nAP: {self.attack_power}\nPouch: {self.pouch}\n"


class Wizard(Character):

    """ Character subclass for defining a wizard character. Wizards have the ability to cast a fireball spell, which does damage
    to all enemies (as long as they are not invisible).

    Attributes:
        name: define the name of your character as a string
        max_health: define the max health of your character
        attack_power: define the damage per attack your character will inflict on enemies

    """
    def __init__(self, name, magic = 10):

        """ Constructor for creating a new wizard character. Aside from the three attributes, we also define
        magic, which is a resource they may use to summon spells that need it

        Args:
            name: define the name of your character as a string
            magic: number of magic points a wizard has

        """
        super().__init__(name, max_health = 60, attack_power = 5)
        self._magic = magic

    @property
    def magic(self):

        """ "Getter" method used to make it so that magic has a universal property that it can't be
         less than 0

         Returns:
              self._magic: protected attribute referring to the current magic point amount of a character

        """
        return self._magic

    @magic.setter
    def magic(self, new_magic):

        """ "Setter" method used to set magic without letting the user directly access the magic attribute such that
        it has a universal property that it can't be less than 0

        Args:
            new_magic: this is the value that gets changed and compared to 0 and is then set as the
            current magic of the character

        """
        if new_magic < 0:
            self._magic = 0
        else:
            self._magic = new_magic


    def fireball(self, targets):

        """ Method for summoning a fireball that damages all enemies (as long as they are not invisible). 3 magic points are deducted after the use
        of this method.


        Raises:
            NotEnoughMagicException: exception raised if the caster does not have enough
            magic to cast the spell

        """
        if self.magic >= 3:
            for target in targets:
                updated_health = target.health - 20
                target.health = updated_health
            self._magic = self._magic - 3
        else:
            raise NotEnoughMagicException


    def __str__(self):
        """Method for returning a string representation of
        your character's parameters (name, max health, etc.).

        Returns:
            string representation of
            your character's parameters (name, max health, etc.)
        """
        return f"\n{self.name} (Wizard)\nHP: {self.health}\nAP: {self.attack_power}\nMP: {self.magic}\nPouch: {self.pouch}\n"



class Assassin(Character):

    """ Character subclass for defining an assassin character. Assassin characters have the ability to turn invisible, making it
    such that they cannot be damaged or targeted while invisible. They also cannot be targeted by ally items.
    An assassin's next attack after coming out of invisibility also does triple damage. The assassin loses their invisibility 
    upon using an item or attacking. One cannot check the status of an invisible enemy. They also by default have the 
    lowest health to counteract the evasion they get from their invisibility ability. 

    Attributes:
        name: define the name of your character as a string
        max_health: define the max health of your character
        attack_power: define the damage per attack your character will inflict on enemies

    """
    def __init__(self, name):

        """ Constructor for creating a new assassin character.

        Args:
            name: define the name of your character as a string
            isInvisible: checks whether the character is invisible

        """
        super().__init__(name, max_health = 35, attack_power = 15)


    def invisibility(self):

        """ Method for making the character invisible, such that the enemies cannot target the character (which makes it so they cannot receive
        the effects of items from others nor be hit by attacks that hit more than one enemy) as well as premtively tripling the attack power for 
        the next attack only.

        """
        self.attack_power *= 3
        self.isInvisible = True


    def __str__(self):
        """Method for returning a string representation of
        your character's parameters (name, max health, etc.).

        Returns:
            string representation of
            your character's parameters (name, max health, etc.)
        """
        return f"\n{self.name} (Assassin)\nHP: {self.health}\nAP: {self.attack_power}\nPouch: {self.pouch}\nInvisible: {self.isInvisible}\n"



class Archer(Character):

    """ Character subclass for defining a archer character. This character shoots with arrows that do more damage than most normal 
    attacks and have a chance to critically strike the enemy for double damage. When the amount of arrows is depleted, the archer must attack 
    with his fists in melee range, which do considerably less damage

    Attributes:
        name: define the name of your character as a string
        max_health: define the max health of your character
        attack_power: define the damage per attack your character will inflict on enemies

    """
    def __init__(self, name, arrows = 3):

        """ Constructor for creating a new archer character. Aside from the three attributes, we also define
        arrows, which is a resource they may use to deal more damage while having them

        Args:
            name: define the name of your character as a string
            arrows: number of arrows the archer has

        """
        super().__init__(name, max_health = 70, attack_power = 5)
        self.arrows = arrows

    @property
    def arrows(self):

        """ "Getter" method used to make it so that arrows have a universal property that there can't be
         less than 0 of them

         Returns:
              self._arrows: protected attribute referring to the current arrow amount of a character

        """
        return self._arrows

    @arrows.setter
    def arrows(self, new_arrows):

        """ "Setter" method used to set arrows without letting the user directly access the arrows attribute such that
        it has a universal property that there can't be less than 0

        Args:
            new_arrows: this is the value that gets changed and compared to 0 and is then set as the
            current arrow amount of the character

        """
        if new_arrows < 0:
            self._arrows = 0
        else:
            self._arrows = new_arrows


    def arrow_strike(self, target):

        """ Method for hitting an enemy with an arrow, which does more damage than a normal attack and have a chance to 
        critically strike the enemy for double damage. Each time this is used, one arrow is used. Unlike magic, arrows cannot be replenished.

        Raises:
            NotEnoughArrowsException: exception raised if the character does not have enough
            arrows to cast this attack

        """
        if self._arrows > 0:
            if random.randint(1, 100) > 50:
                print(f"But the arrow is a critical strike, hitting for 40 damage instead...")
                updated_health = target.health - 40
            else:
                updated_health = target.health - 20
            target.health = updated_health
            self._arrows -= 1
        else:
            raise NotEnoughArrowsException


    def __str__(self):
        """Method for returning a string representation of
        your character's parameters (name, max health, etc.).

        Returns:
            string representation of your character's parameters (name, max health, etc.)
        """
        return f"\n{self.name} (Archer)\nHP: {self.health}\nAP: {self.attack_power}\nARROWS: {self.arrows}\nPouch: {self.pouch}\n"

    
class Consumable(ABC):

    """ Class where we define subclasses that will act as the items our character can use. We define it
    as a subclass itself of ABC in order to define an abstract method for the effect of each item on the
    character it is used on.

    Attributes:
            name: the name of the consumable
            num_uses: the number of times each consumable can be used before it runs out
    """
    def __init__(self, name, num_uses):

        """ Constructor for defining the attributes of any consumable. These attributes will be general and
        used by subclasses of this class.

        Args:
            name: the name of the consumable
            num_uses: the number of times each consumable can be used before it runs out
        """
        self.name = name
        self.num_uses = num_uses

    def __repr__(self):
        """Method for returning a string representation of the parameters of a potions
        such as name, number of uses left.

        Returns:
            a string representation of the parameters of a potions
            such as name, number of uses left
        """
        return f"{self.name} (uses: {self.num_uses})"

    @abstractmethod
    def apply_effect(self, target):

        """ Method for applying the effect of the potion you have equipped in your pouch.

        Args:
            target: the designated target on which you wish to apply the effects of the potion

        """
        pass


class HealingPotion(Consumable):
    """Subclass of Consumable for dealing with healing potions, which are used to restore
    your current health points.

    Attributes:
        name: the name of the potion you wish
        num_uses: the number of times you can use the potion until it runs out
        points_healed: the number of current health points restored per use of the potion
    """
    def __init__(self, name, num_uses, points_healed):

        """ Constructor for defining healing potions for this subclass. Note that the first two
        are "taken" attributes from the superclass Consumable, whereas we define the last one
        separately for this subclass.

        Args:
            name: the name of the consumable
            num_uses: the number of times each consumable can be used before it runs out
            points_healed: the amount of health one use of the healing potion restores

        """
        super().__init__(name, num_uses)
        self.points_healed = points_healed


    def __repr__(self):
        """Method for returning a string representation of the parameters of a potions
        such as name, number of uses left and the amount of points healed per use.

        Returns:
            a string representation of the parameters of a potions
            such as name, number of uses left and the amount of points healed per use.
        """
        return f"{self.name} (uses: {self.num_uses})"

    def apply_effect(self, target):
        """Method for applying the effect of the potion you have equipped in your pouch.

        Args:
            target: the designated target on which you wish to apply the effects of the potion
        """
        updated_health = target.health + self.points_healed
        target.health = updated_health


class AttackUpPotion(Consumable):

    """ Subclass of Consumable for dealing with attack increase potions, which are used to increase the attack
    power of your character until they attack. Note, this only increases the attack power and has no effect on magic or arrows. 
    The increase in attack lasts only until an attack goes through, after which the character's attack returns to its default value

    Attributes:
        name: the name of the potion you wish
        num_uses: the number of times you can use the potion until it runs out
        points_gained: the number by which your attack power increases per use of the potion
    """
    def __init__(self, name, num_uses, points_gained):

        """ Constructor for defining attack increase potions for this subclass. Note that the first two
        are "taken" attributes from the superclass Consumable, whereas we define the last one
        separately for this subclass.

        Args:
            name: the name of the consumable
            num_uses: the number of times each consumable can be used before it runs out
            points_gained: the number by which your attack power increases per use of the potion
            original_num_uses: the original number of uses that this consumable initially had

        """
        super().__init__(name, num_uses)
        self.points_gained = points_gained
        self.original_num_uses = num_uses

    def __repr__(self):
        """Method for returning a string representation of the parameters of a potions
        such as name, number of uses left and the amount of points by which the target's
        attack power increases per use.

        Returns:
            a string representation of the parameters of a potions
            such as name, number of uses left and the amount of points by which the target's
        attack power increases per use.
        """
        return f"{self.name} (uses: {self.num_uses})"

    def apply_effect(self, target):
        """Method for applying the effect of the potion you have equipped in your pouch.

        Args:
            target: the designated target on which you wish to apply the effects of the potion
        """
        updated_attack_power = target.attack_power + self.points_gained
        target.attack_power = updated_attack_power

class Grenade(Consumable):

    """ Subclass of Consumable for dealing with grenades, which are used to damage enemies. Much like a fireball, these hit all 
    visible enemies. By default, they have less charges than other items. 

    Attributes:
        name: the name of the grenade
        damage: the number by which a target's health will be decreased upon the use of this item

    """
    def __init__(self, name, num_uses, damage):

        """ Constructor for defining grenades for this subclass. Note that the attribute is
         "taken" from the superclass Consumable, whereas we define the second one
        separately for this subclass.

        Args:
            name: the name of the consumable
            damage: the number by which a target's health will be decreased upon the use of this item

        """
        super().__init__(name, 2)
        self.num_uses = num_uses
        self.damage = damage

    def __repr__(self):
        """Method for returning a string representation of the parameters of a potions
        such as name, number of uses left and the amount of damage each use of the
        grenade does to enemies

        Returns:
            a string representation of the parameters of an item
            such as name, number of uses left and the amount of damage each use of the
        grenade does to enemies.
        """
        return f"{self.name} (uses: {self.num_uses})"

    def apply_effect(self, targets):
        """Method for applying the effect of the item you have equipped in your pouch.

        Args:
            target: the designated target on which you wish to apply the effects of the potion
        """
        for target in targets:
            updated_health = target.health - self.damage
            target.health = updated_health


class MagicPotion(Consumable):

    """ Subclass of Consumable that defines a magic potion used to restore magic
    points to wizard characters.

    Attributes:
        name: the name of the consumable
        num_uses: the number of times each consumable can be used before it runs out


    """
    def __init__(self, name, num_uses, points_gained):

        """ Constructor for defining magic potions for this subclass. Note that the first two
        are "taken" attributes from the superclass Consumable, whereas we define the last one
        separately for this subclass.

        Args:
            name: the name of the consumable
            num_uses: the number of times each consumable can be used before it runs out
            points_gained: the amount of magic points one use of a magic potion restores

        """
        super().__init__(name, num_uses)
        self.points_gained = points_gained

    def __repr__(self):

        """ Method for returning a string representation of the parameters of a potions
        such as name, number of uses left and the amount of magic points gained per use.

        Returns:
            a string representation of the parameters of a potions
            such as name, number of uses left and the amount of magic points restored per use.

        """
        return f"{self.name} (uses: {self.num_uses})"

    def apply_effect(self, target):

        """ Method for applying the effect of the potion you have equipped in your pouch. If
        the target on which you wish to apply this magic potion is not a wizard class,
        an exception will be raised.

        Args:
            target: the designated target on which you wish to apply the effects of the potion

        Raises:
            CharacterClassException: exception raised when a non-wizard character
            attempts to use a magic potion
        """
        if isinstance(target, Wizard):
            updated_magic = target.magic + self.points_gained
            target.magic = updated_magic
        else:
            raise CharacterClassException









