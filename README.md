# ⚔️ Text-Based Turn-Based RPG (Python)

A turn-based RPG played in the terminal. You command a party of allies against a team of computer-controlled enemies, each with a distinct class, special abilities and items.

<img width="800" height="335" alt="ScreenRecording2026-12-12182522-ezgif com-added-text" src="https://github.com/user-attachments/assets/b622843f-22e2-4be6-bec3-3ca61681d2ca" />
<br/><br/>

**Started as:** university coursework to practise OOP (classes, objects, getters/setters). It initially started as being a 1 vs 1 game with only two classes and far less nuance. 

**Became:** a full game with multiple allies and enemies, four classes, an item system and enemy AI that makes situational decisions. I felt as if this project had a solid foundation but could be made far more interesting with some more class and mechanics variety as well as extending its framework from a 1 vs 1 to multiple allies fighting multiple enemies.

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

---

## Supported terminal commands to play the game (please note, the commands and the names of the characters are case sensitive).

| | |
|---|---|
| **attack (all characters)** | current turn character attacks the target character |
| **fireball (Wizards only)** | current turn character casts a fireball to damage all enemies if the character is a Wizard and has enough magic points|
| **invisibility (Assassins only)** | current turn character goes invisible if the character is an Assassin and is not already invisible |
| **arrow (Archers only)** | current turn character shoots the target with an arrow if the character is an Archer and has enough arrows |
| **use (all characters)** | current turn character uses the item currently in their pouch on the target if the item has enough uses left |
| **status (all characters)** | current turn character checks the status of another target character. This does not take the character's turn |
| **pass (all characters)** | current turn character's turn is passed. Mostly developer command used for debugging and seldom useful in edge cases in combat with invisible characters |
| **quit (all characters)** | instantly ends the game |

---

## 🧙 Character Classes

Every class has different base stats and unique abilities. Enemies use the same classes and abilities, and they use them intelligently based on the game state

| Class | Strength | Trade-off |
|---|---|---|
| **Warrior** | High health and attack. Heals on attack and gets **+1 use** of their equipped item. | Consistent and reliable. Doubles as a support character thanks to the extra item use. |
| **Wizard** | Casts a **fireball spell that hits the whole enemy team**, costing magic points. | Low health and weak basic attacks. Cannot cast magic without enough magic points. |
| **Archer** | Arrows deal bonus damage and can **critically strike for double damage**. | Arrows are finite and can't be restocked, so Archers are front-loaded damage dealers. |
| **Assassin** | Can go **invisible** (untargetable, immune to damage). The first attack after breaking invisibility deals **triple damage**. | Lowest health. While invisible, allies can't heal or buff them either. High risk, high reward. |

<img width="1166" height="412" alt="image" src="https://github.com/user-attachments/assets/553638d8-ba2b-4a15-92f2-13f3d44283a3" />
<br/><br/>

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

### 3. Enemy AI that plays to win
Enemy logic took a lot of iteration. It follows a priority system:
1. **Revives/heals teammates**, especially anyone at 0 HP
2. **Gives Magic Potions to Wizards**, particularly when their alternative is a weak basic attack
3. **Targets the lowest-health player-controlled character**, which makes Assassins and Wizards the usual priority targets

### 4. Thematic choices vs informative choices

- **Enemy Assassins disappear from the enemy list** when invisible, which is thematically accurate with going invisible and builds tension for their return
- **Allied Assassins stay on your list, marked as invisible.** I wanted players to be have the ability to keep track of their own units and to avoid confusion when it is the turn of an invisible character but it is missing from the list. As such, I decided to trade some thematic accuracy here for better readability and information

<img width="800" height="317" alt="ScreenRecording2026-12-12200216-ezgif com-added-text" src="https://github.com/user-attachments/assets/ccfb89bc-4c56-49d6-84e5-9d3e2a623113" />
<br/><br/>

### 5. Rewarding team upkeep over "one-man army" strategies
One-man army strategies refer to stacking buffs on one character to make them very powerful at the cost of neglecting the rest of the team. In testing, I found that such strategies are far less interesting for the user to play, since with less characters there are less options for the user to consider, which gives rise to more linear gameplay. So **the team with more living units attacks more often**; ignoring downed teammates is punished, and keeping everyone alive is comparatively more rewarded.

---

## 🔍 What I'd Improve

- **Late-game can feel stale:** Since the enemy AI targets the lowest-health unit, high-health Warriors seldom get hit and often end up as the last survivors. Revival helps, but a smarter targeting model (e.g. weighing threat level, not just HP) would alleviate this issue.
- **The disincentivisation of one-man-armies gets rid of strategy variance:** Even though more units for the player to control makes for more interesting gameplay and decision-making, there is some loss of playstyle variety here that can probably be alleviated given better balancing.

---

## 💡 Skills Demonstrated

- **Object-oriented design:** class hierarchy for characters and items, encapsulation, polymorphic behaviour per class
- **Game systems design:** balancing resources, risk/reward trade-offs
- **Algorithmic thinking:** priority-based decision logic for the enemy AI
- **Iterative development:** extended a coursework assignment well beyond its requirements and refined mechanics based on playtesting

---
