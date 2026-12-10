## This is my Python folder where I will be hosting my implementation of a text-based RPG Game!

This started off as university coursework meant to practice and consolidate OOP concepts such as classes, objects, setter/getters, etc. I thought an RPG game with different classes of characters, potions, etc lent itself quite nicely to this. Combined with my love for videogames, this project was born. 

Over time I added some extra functionality to this than what I had originally such as multiple enemies, more classes, allies, etc. (Attempt adding an external HTML/CSS frontend to make things nice). 


## Skills and design choices

To be written
Notes to remember all the changes i've done so far:

added ability to fight multiple enemies

added archer and assassin and warrior classes with their unique abilities and gimmicks (arrows for archers, invisibility status, critical attack chance, etc). Obviously, the enemies also have access to these classes and abilities

made grenades AOE

added a pass command when otherwise you would be forced to attack yourself in edge cases with invisible assassins

added a back command which can be used to return to the menu where you enter a command if you change you mind on your action

made attack potions lose their effect after an attack

general changes to logic, number tweaks, etc

add slightly better computer logic so enemies are smarter in their actions


to be completed: 
ability to fight alongside allies
fix bug where if i go invis first thing eventually the nemy attacks the wrong target first
fix a bug wehre statusing an invis enemy bugs the board


## How to run

Using GitHub Codespaces, the following link should allow you to play the game: [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/denisbubutanu/Python-RPG-Game)
