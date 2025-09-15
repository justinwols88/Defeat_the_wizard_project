# The Dark Tower: Defeat the Wizard

## Overview
A turn-based RPG battle game where you play as one of five character classes to defeat the evil wizard Maleficus and save the kingdom. This game features:

- 5 unique character classes with special abilities
- Turn-based combat system
- Dynamic boss with multiple phases
- Colorful terminal output
- Status effects and ability cooldowns

## Character Classes

1. **Warrior** - A strong melee fighter with high health and defense
   - Battle Cry: Boosts attack power temporarily
   - Shield Bash: Deals damage and stuns the target

2. **Mage** - A powerful spellcaster with high damage but low health
   - Fireball: Deals high fire damage
   - Arcane Barrier: Creates a shield that reduces incoming damage

3. **Archer** - A ranged attacker with balanced stats and critical hits
   - Quick Shot: Fires two arrows in quick succession
   - Evade: Increases chance to evade the next attacks

4. **Paladin** - A holy warrior with high defense and healing powers
   - Holy Strike: Deals holy damage and heals the paladin
   - Divine Shield: Creates a shield that blocks the next attack

5. **Necromancer** - A dark summoner who controls undead minions
   - Summon Skeleton: Summons a skeleton that attacks each turn
   - Life Drain: Drains life from the target and heals the necromancer

## Evil Wizard
The evil wizard Maleficus has three phases, each unlocking at different health thresholds. As he gets weaker, he becomes more desperate and dangerous, gaining access to more powerful abilities:

- Shadow Blast: Deals high shadow damage
- Summon Minions: Summons shadow minions that attack for 3 turns
- Dark Barrier: Creates a barrier increasing defense permanently
- Catastrophe: Ultimate spell dealing massive damage (only available in Phase 3)

## Unique Features

- **Boss Phases**: The wizard becomes more powerful as his health decreases
- **Minion System**: Both the Necromancer and Evil Wizard can summon minions
- **Colorful Output**: Uses colorama for vibrant, easy-to-read terminal output
- **Status Effects**: Various effects like stuns, barriers, and evades
- **Critical Hits**: Archer has a chance to deal critical damage
- **Class-Specific Mechanics**: Each class has unique mechanics (Paladin healing bonus, Necromancer minions, etc.)

## Requirements
- Python 3.6+
- colorama package (`pip install colorama`)

## How to Play
1. Run the script: `python defeat_the_wizard.py`
2. Choose your character class and name
3. Battle the evil wizard using attacks, abilities, and healing
4. Defeat the wizard to save the kingdom!

## Controls
- Enter numbers to select options during the game
- Follow on-screen prompts to take actions during your turn

## Notes
The game includes both a victory and defeat ending depending on the battle outcome.

## Credits
This project was crafted with :heart: by Justin Wold.