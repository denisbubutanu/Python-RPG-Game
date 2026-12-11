## This is my Python folder where I will be hosting my implementation of a text-based RPG Game!

This started off as university coursework meant to practice and consolidate OOP concepts such as classes, objects, setter/getters, etc. I thought an RPG game with different classes of characters, potions, etc lent itself quite nicely to this. Combined with my love for videogames, this project was born. 

Over time I added some extra functionality to this than what I had originally such as multiple enemies, multiple allies, more interesting classes, more fleshed out mechanics, etc.


## What is this project?

This is a Python text-based turn-based RPG game where the gameplay loop centres around battling enemies with a set of allies. The enemies and allies can be one of 4 distinct and interesting character classes, each with their own special abilities and different base statistics such as health, attack, etc. There is also an item system whereby the characters can equip different types of items such as grenades, potions, etc and use them in combat. The turns alternate between allies and enemies and as the player, you control all of your allies whereas the enemies are controlled by the computer and have pretty complicated logic as to what action they should perform based on the state of the game. Below is a quick summary of the different items and character classes:


# Character classes

Note, the computer-controlled enemies also have access to these classes and abilities, and they will try to use them smartly.

Warrior: A character that has high health and attack, as well as the ability to gain some health back upon attacking as well as gaining one extra use of whatever item they have equipped. The warrior is a reliable and consistent character than can also fulfil a more supportive role with the extra item use

Wizard: A character that has low attack damage but the ability to summon fireballs that attack the entire enemy team at once at the cost of magic points. The wizard cannot cast this spell unless they have enough magic points. Their area of effect attacks make them the best at dispatching multiple enemies at once, although they have comparatively low health

Archer: A character that can opt to shoot with arrows, which do more damage than usual attacks from other classes at the cost of an arrow resource. These attack also have a chance to critically strike the enemy, dealing double damage. Usually the strongest consistent damage dealer among the other classes, but runs out of steam quite quickly as arrows cannot be restocked.

Assassin: A character that has the lowest health of all the others but has the ability to go invisible, rendering them immune to damage and unable to be targeted. Upon attacking or using an item, the character will exit invisibility. Their next attack after exiting invisibility will deal triple damage. Note, while they are invisible, allies will also not be able to target the assassin with items or potions, making this a high risk character.


# Available items

Note, the computer-controlled enemies also have access to these items, and they will try to use them smartly. Also note, the number of uses of each item is increased by 1 if they are wielded by a Warrior character, as per the Warrior's abilities.

Healing Potion: An item which restores some amount of health to the target. It can also be used on allies whose health is 0 to bring them back into the fight. This item has 3 uses.

Magic Potions: An item which restores some amount of magic to a wizard character, allowing them to cast spells which consume magic points. This item has 3 uses.

Attack Potion: An item which increases the attack damage of the target's next attack. Note, this increase only works for the target's next attack, after which their attack will revert to normal. This item has 3 uses.

Grenade: An items which can be used to damage the entire enemy team. This damage is comparable to that of a fireball from a wizard character. Because of how powerful this item is, it has a lower number of uses compared to other items. This item has 1 use. 




## Skills and design choices

I instantly knew I wanted to add certain functionality to this game beyond what was required, such as fighting multiple enemies and being able to control multiple allies. I also knew that the base mechanics of the character classes I had initially were not the most interesting, and so I added some more interesting classes with more nuanced abilities such as invisibility (which in certain cases can have downsides, such as not being able to heal or increase the attack of an invisible ally). 

Having to fight against mutiple enemies as multiple allies, all with different classes and item combinations instantly make the game more fun and thoughtful. Some characters work better with some items than others, such as archers working well with grenades after they run out of arrows or warriors with healing potions, as they themselves do not get targeted for attacks much and as such they can utilise the extra healing potions to support their allies. There is also some nuance there, however, because warriors also work well with grenades because grenades are powerful but have less uses than most other items, and thus the extra use from the warrior is a nice benefit. I wanted to create decisions and trade-offs that the player would have to consider when giving items to characters, which I think I mostly succeeded in. The player also has to change their playstyle depending on the turn enemy turn order. For instance, they may want to save up using attack potions for when the enemy assassin breaks invisibility to quickly dispatch them in that short window of time before they turn invisible again. I am very happy with this outcome. 

I also wanted to make it such that the enemies use items and abilities in a smart way, so I dedicated quite some time refining their logic. In aprticular, they prioritise healing eachother, especially if one of their allies have 0 health. They also prioritise using magic potions on their wizards, particularly if their only other option would be to attack with low damage attacks. They also prioritise hitting the lowest health allies, so assassins and wizards are usually the highest priority targets. While this is an ideal way of making sure they make smart decisions and finish off low health allies, it has the unfortunate consequence of having warrior classes (or anyone with high health) feel as if they never really get hit. This often means the last few characters that are alive are warrior characters, making the endgame of fight a bit more stale than I would have liked, but the option to heal characters with 0 health somewhat helps with that. 

I made some thematic choices, such as the enemy assassin character disappearing from the list of enemies when they go invisible, adding some tension and gravidas to their eventual return, especially when they strike for increase damage. I decided not to do the same for allied invisible units and instead opted to mark them as invisible instead of removing them from the list. I decided to go with this as I still wanted the user to be able to check their assassin's status. I also did not want them to forget about their own character and be confused when it was their turn but it did not show on the list. 

Another design decision I made was having it be such that the team that actively ignored their dead characters would be punished, and comparatively the team that maintained their characters' health would be rewarded. I did not want to reach a state with the game where it was optimal to power up one character and have them deal all the damage while scrificing the rest. As such, I made it such that the team with more units attacks more often, which I think was successful to some extent but it still does feel as if some funky strategy where one character is power up was lost there. 


## How to run

Using GitHub Codespaces, the following link should allow you to play the game: [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/denisbubutanu/Python-RPG-Game)




# ⚔️ Text-Based Turn-Based RPG (Python)

A turn-based RPG played in the terminal. You command a party of allies against a team of computer-controlled enemies, each with a distinct class, special abilities and items.

Gif here of a turn or so

**Started as:** university coursework to practise OOP (classes, objects, getters/setters).
**Became:** a full game with multiple allies and enemies, four classes, an item system and enemy AI that makes situational decisions.

---

## TL;DR

| | |
|---|---|
| **Language** | Python |
| **Concepts** | OOP, inheritance and polymorphism across character classes, encapsulation (getters/setters), game state management, rule-based AI |
| **Gameplay** | Turn-based team combat, 4 classes, 4 item types, multiple allies vs. multiple enemies |
| **Highlights** | Enemy AI that makes situational decisions, user item and character class decisions have trade-offs |

---

## How to run

Using GitHub Codespaces, the following link should allow you to play the game: [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/denisbubutanu/Python-RPG-Game)



## 🧙 Character Classes

Every class has different base stats and a unique ability. Enemies use the same classes and abilities, and they use them intelligently based on the game state

| Class | Strength | Trade-off |
|---|---|---|
| **Warrior** | High health and attack. Heals on attack and gets **+1 use** of their equipped item. | Reliable, but with no flashy damage output. Doubles as a support character thanks to the extra item use. |
| **Wizard** | Casts **fireballs that hit the whole enemy team**, costing magic points. | Low health and weak basic attacks. Can't cast without enough magic. |
| **Archer** | Arrows deal bonus damage and can **crit for double damage**. | Arrows are finite and can't be restocked, so they burn out fast. |
| **Assassin** | Can go **invisible** (untargetable, immune to damage). The first attack after breaking invisibility deals **triple damage**. | Lowest health. While invisible, allies can't heal or buff them either. High risk, high reward. |

Gif here of the different classes

---

## 🎒 Items

Each character can have one item equipped and they can be used in combat. Enemies can use them too, and they use them intelligently based on the game state

| Item | Effect | Uses |
|---|---|---|
| **Healing Potion** | Restores health. Can revive a character at 0 HP. | 3 |
| **Magic Potion** | Restores magic points to a Wizard. | 3 |
| **Attack Potion** | Boosts the target's next attack only. | 3 |
| **Grenade** | Damages the entire enemy team (comparable to a fireball). | 1 |

> Warriors get +1 use of whatever they carry, which is where a lot of the item strategy comes from (see below).

---

## 🧠 Game Design

I wanted choices in this game to have tradeoffs. Here are the main design decisions and the reasoning behind them.

### 1. Item and class synergies create real decisions
Because there are multiple allies, each holding different items, *who carries what matters*:
- **Archer + Grenade:** the Archer's arrows run out, but a grenade gives them a useful action afterwards.
- **Warrior + Healing Potion:** Warriors rarely get targeted, so they can spend their extra potion uses supporting the team.
- **Warrior + Grenade:** grenades are powerful but have only 1 use, so the Warrior's bonus use is especially valuable.
- **Assassins + Healing Potion:** since Assassins have low health, they usually cannot afford to spend their turn using items as they will quickly get focused. As such, a simple item that should only be used in dire situations such as when you need to revive an ally works best.

### 2. Turn order changes how you play
The enemy Assassin's invisibility window is short and dangerous. A smart player saves **Attack Potions** for the moment it breaks cover, so they can eliminate it in the brief window before it vanishes again.

Gif of assassin breaking invisibility and getting punished

### 3. Enemy AI that plays to win
Enemy logic took a lot of iteration. It follows a priority system:
1. **Revive/heal teammates**, especially anyone at 0 HP
2. **Give Magic Potions to Wizards**, particularly when their alternative is a weak basic attack
3. **Target the lowest-health ally**, which makes Assassins and Wizards the usual priority targets

gif here of enemies making smart decisions

### 4. Thematic choices vs informative choices

- **Enemy Assassins disappear from the enemy list** when invisible, which is thematically accurate with going invisible and builds tension for their return
- **Allied Assassins stay on your list, marked as invisible.** I wanted players to be have the ability to keep track of their own units and to avoid confusion when it is the turn of an invisible character but it is missing from the list. As such, I decided to trade some thematic accuracy here for better readability and information

gif here of enemy assassin going invisible and disappearring from the list 

### 5. Rewarding team upkeep over "one-man army" strategies
I didn't want the optimal play to be buffing one character and sacrificing the rest as through testing I found that to not be particularly interesting because the user has less considerations to make about what the optimal play when there are less characters available. So **the team with more living units attacks more often**; ignoring downed teammates is punished, and keeping everyone alive is comparatively more rewarded.

---

## 🔍 What I'd Improve

- **Late-game can feel stale:** Since the enemy AI targets the lowest-health unit, high-health Warriors seldom get hit and often end up as the last survivors. Revival helps, but a smarter targeting model (e.g. weighing threat level, not just HP) would fix this.
- **The disincentivisation of one-man-armies gets rid of strategy variance:** Despite the fact that I believe that it makes for more interesting gameplay if there are more units available for the player, there is some loss of playstyle variety here that can probably be alleviated given better balancing.

---

## 💡 Skills Demonstrated

- **Object-oriented design:** class hierarchy for characters and items, encapsulation, polymorphic behaviour per class
- **Game systems design:** balancing resources, risk/reward trade-offs
- **Algorithmic thinking:** priority-based decision logic for the enemy AI
- **Iterative development:** extended a coursework assignment well beyond its requirements and refined mechanics based on playtesting

---
