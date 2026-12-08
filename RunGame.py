from GameInterface import Game
from GameModel import *

warrior = Character("Actor", 1000, 15)
mage = Wizard("Larry")
assassin = Assassin("Vin")
archer = Archer("Donny")
heal = HealingPotion("Healing Potion", 3, 30)
heal1 = HealingPotion("Healing Potion", 3, 30)
heal2 = HealingPotion("Healing Potion", 3, 30)
heal3 = HealingPotion("Healing Potion", 3, 30)
power1 = AttackUpPotion("Attack Potion", 3, 15)
grenade = Grenade("Grenade", 20)
magic1 = MagicPotion("Magic Potion", 3, 3)

enemy1 = Warrior("Justin")
enemy2 = Wizard("Primoz")
enemy3 = Archer("Nizma")
enemy4 = Assassin("Mandy")




assassin.add_to_pouch(magic1)
game1 = Game(assassin)
game1.add_enemy(enemy2)
game1.add_enemy(enemy4)
enemy2.add_to_pouch(magic1)
enemy4.add_to_pouch(heal2)
game1.run()






