from GameInterface import Game
from GameModel import *

#defining all of the different items we will use in this test game
heal1 = HealingPotion("Healing Potion", 3, 30)
heal2 = HealingPotion("Healing Potion", 3, 30)
power1 = AttackUpPotion("Attack Potion", 3, 15)
grenade1 = Grenade("Grenade", 1, 20)
grenade2 = Grenade("Grenade", 1, 20)
magic1 = MagicPotion("Magic Potion", 3, 3)
magic2 = MagicPotion("Magic Potion", 3, 3)
magic3 = MagicPotion("Magic Potion", 3, 3)

#defining all of the different enemies we will have in this test game
enemy1 = Warrior("Justin")
enemy2 = Wizard("Primoz")
enemy3 = Archer("Nizma")
enemy4 = Assassin("Mandy")

#defining all of the different allies we will have in this test game
warrior = Warrior("Actor")
mage = Wizard("Larry")
archer = Archer("Donny")
assassin = Assassin("Vin")

#adding the items defined above to the pouch of our allies
warrior.add_to_pouch(heal1)
mage.add_to_pouch(magic1)
archer.add_to_pouch(grenade1)
assassin.add_to_pouch(power1)

#adding the items defined above to the pouch of our enemies
enemy1.add_to_pouch(magic2)
enemy2.add_to_pouch(magic3)
enemy3.add_to_pouch(grenade2)
enemy4.add_to_pouch(heal2)

#starting the game and adding the enemies and allies to it
game1 = Game(assassin)
game1.add_enemy(enemy1)
game1.add_enemy(enemy2)
game1.add_enemy(enemy3)
game1.add_enemy(enemy4)

game1.add_allies(warrior)
game1.add_allies(mage)
game1.add_allies(archer)
game1.add_allies(assassin)

game1.run()






