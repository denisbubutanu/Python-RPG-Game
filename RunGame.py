from GameInterface import Game
from GameModel import *

warrior = Character("Actor Dave", 100, 15)
mage = Wizard("Larry Sender")
assassin = Assassin("Vin Petrol")
archer = Archer("Dumper Donny")
heal = HealingPotion("Healing Potion", 3, 30)
heal1 = HealingPotion("Healing Potion", 3, 30)
heal2 = HealingPotion("Healing Potion", 3, 30)
heal3 = HealingPotion("Healing Potion", 3, 30)
power1 = AttackUpPotion("Attack Potion", 3, 15)
grenade = Grenade("Grenade", 30)
magic1 = MagicPotion("Magic Potion", 3, 3)

enemy1 = Wizard("Justin")
enemy2 = Character("Primoz", 30, 10)




archer.add_to_pouch(power1)
game1 = Game(archer)
game1.add_enemy(enemy1)
game1.add_enemy(enemy2)
enemy1.add_to_pouch(heal1)
enemy2.add_to_pouch(heal2)
game1.run()






