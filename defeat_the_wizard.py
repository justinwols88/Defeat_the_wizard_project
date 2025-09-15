import random
import time
import sys
from colorama import init, Fore, Style

# Initialize colorama for colored terminal output
init()

class Character:
    def __init__(self, name, max_health, base_attack_power, defense):
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.base_attack_power = base_attack_power
        self.defense = defense
        self.abilities = []
        self.ability_cooldowns = {}
        self.status_effects = {}
        
    def attack(self, target):
        # Calculate random damage within a range (80-120% of base power)
        damage_multiplier = random.uniform(0.8, 1.2)
        raw_damage = int(self.base_attack_power * damage_multiplier)
        
        # Apply defense reduction
        actual_damage = max(1, raw_damage - target.defense)
        
        # Check if target has "Divine Shield" active
        if "Divine Shield" in target.status_effects and target.status_effects["Divine Shield"] > 0:
            print(f"{Fore.CYAN}Divine Shield absorbs the attack!{Style.RESET_ALL}")
            target.status_effects["Divine Shield"] -= 1
            if target.status_effects["Divine Shield"] <= 0:
                del target.status_effects["Divine Shield"]
            return 0
            
        # Check if target has "Evade" active
        if "Evade" in target.status_effects and target.status_effects["Evade"] > 0:
            evasion_chance = target.status_effects["Evade"] * 0.8
            if random.random() < evasion_chance:
                print(f"{Fore.CYAN}{target.name} evades the attack!{Style.RESET_ALL}")
                target.status_effects["Evade"] -= 1
                if target.status_effects["Evade"] <= 0:
                    del target.status_effects["Evade"]
                return 0
                
        # Apply damage
        target.health = max(0, target.health - actual_damage)
        return actual_damage
    
    def heal(self, amount):
        # Healing cannot exceed maximum health
        old_health = self.health
        self.health = min(self.max_health, self.health + amount)
        return self.health - old_health
        
    def use_ability(self, ability_name, target=None):
        # Check if ability exists and is not on cooldown
        if ability_name not in [a["name"] for a in self.abilities]:
            print(f"{Fore.RED}You don't have that ability!{Style.RESET_ALL}")
            return False
            
        if ability_name in self.ability_cooldowns and self.ability_cooldowns[ability_name] > 0:
            print(f"{Fore.RED}{ability_name} is on cooldown for {self.ability_cooldowns[ability_name]} more turns!{Style.RESET_ALL}")
            return False
            
        # Find the ability
        ability = next(a for a in self.abilities if a["name"] == ability_name)
        
        # Execute the ability function
        result = ability["function"](self, target)
        
        # Set cooldown
        self.ability_cooldowns[ability_name] = ability["cooldown"]
        
        return result
        
    def reduce_cooldowns(self):
        # Reduce all ability cooldowns by 1
        for ability in list(self.ability_cooldowns.keys()):
            self.ability_cooldowns[ability] = max(0, self.ability_cooldowns[ability] - 1)
            
    def display_status(self):
        # Display character status including health and active effects
        health_percent = (self.health / self.max_health) * 100
        
        if health_percent > 70:
            health_color = Fore.GREEN
        elif health_percent > 30:
            health_color = Fore.YELLOW
        else:
            health_color = Fore.RED
            
        health_bar = f"{health_color}{'█' * int(health_percent / 5)}{Fore.BLACK}{'█' * (20 - int(health_percent / 5))}{Style.RESET_ALL}"
        
        print(f"\n{Fore.CYAN}{self.name}'s Status:{Style.RESET_ALL}")
        print(f"Health: {health_bar} {self.health}/{self.max_health}")
        
        if self.status_effects:
            print(f"Active Effects: {', '.join([f'{effect} ({turns})' for effect, turns in self.status_effects.items()])}")
            
        if any(cd > 0 for cd in self.ability_cooldowns.values()):
            print(f"Abilities on Cooldown: {', '.join([f'{ability} ({cd})' for ability, cd in self.ability_cooldowns.items() if cd > 0])}")


class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, max_health=120, base_attack_power=15, defense=5)
        
        # Define Warrior abilities
        def battle_cry(self, target):
            """Increases attack power temporarily and taunts the enemy"""
            power_boost = int(self.base_attack_power * 0.3)
            self.status_effects["Battle Rage"] = 3  # Lasts for 3 turns
            print(f"{Fore.YELLOW}{self.name} lets out a mighty battle cry, gaining +{power_boost} attack for 3 turns!{Style.RESET_ALL}")
            return True
            
        def shield_bash(self, target):
            """Deals damage and stuns the target for 1 turn"""
            if not target:
                print(f"{Fore.RED}No target specified for Shield Bash!{Style.RESET_ALL}")
                return False
                
            damage = int(self.base_attack_power * 0.7)
            target.health = max(0, target.health - damage)
            target.status_effects["Stunned"] = 1  # Stunned for 1 turn
            print(f"{Fore.YELLOW}{self.name} bashes {target.name} with their shield, dealing {damage} damage and stunning them!{Style.RESET_ALL}")
            return True
            
        self.abilities = [
            {"name": "Battle Cry", "function": battle_cry, "cooldown": 4, "description": "Boost attack power by 30% for 3 turns"},
            {"name": "Shield Bash", "function": shield_bash, "cooldown": 3, "description": "Deal damage and stun the target for 1 turn"}
        ]
        
    def attack(self, target):
        # Check for Battle Rage effect
        bonus_damage = 0
        if "Battle Rage" in self.status_effects and self.status_effects["Battle Rage"] > 0:
            bonus_damage = int(self.base_attack_power * 0.3)
            self.status_effects["Battle Rage"] -= 1
            if self.status_effects["Battle Rage"] <= 0:
                del self.status_effects["Battle Rage"]
                print(f"{Fore.YELLOW}Battle Rage fades from {self.name}.{Style.RESET_ALL}")
                
        # Calculate random damage within a range (80-120% of base power + bonus)
        damage_multiplier = random.uniform(0.8, 1.2)
        raw_damage = int((self.base_attack_power + bonus_damage) * damage_multiplier)
        
        # Apply defense reduction
        actual_damage = max(1, raw_damage - target.defense)
        
        # Handle special effects on target
        if "Divine Shield" in target.status_effects and target.status_effects["Divine Shield"] > 0:
            print(f"{Fore.CYAN}Divine Shield absorbs the attack!{Style.RESET_ALL}")
            target.status_effects["Divine Shield"] -= 1
            if target.status_effects["Divine Shield"] <= 0:
                del target.status_effects["Divine Shield"]
            return 0
            
        if "Evade" in target.status_effects and target.status_effects["Evade"] > 0:
            evasion_chance = target.status_effects["Evade"] * 0.8
            if random.random() < evasion_chance:
                print(f"{Fore.CYAN}{target.name} evades the attack!{Style.RESET_ALL}")
                target.status_effects["Evade"] -= 1
                if target.status_effects["Evade"] <= 0:
                    del target.status_effects["Evade"]
                return 0
                
        # Apply damage
        target.health = max(0, target.health - actual_damage)
        return actual_damage


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, max_health=80, base_attack_power=20, defense=2)
        
        # Define Mage abilities
        def fireball(self, target):
            """Deals high fire damage to the target"""
            if not target:
                print(f"{Fore.RED}No target specified for Fireball!{Style.RESET_ALL}")
                return False
                
            damage = int(self.base_attack_power * 1.8)  # 180% base damage
            target.health = max(0, target.health - damage)
            print(f"{Fore.RED}{self.name} casts a powerful Fireball at {target.name}, dealing {damage} damage!{Style.RESET_ALL}")
            return True
            
        def arcane_barrier(self, target):
            """Creates a magic shield that reduces incoming damage"""
            self.status_effects["Arcane Barrier"] = 3  # Lasts for 3 turns
            self.defense += 5  # Temporary defense boost
            print(f"{Fore.BLUE}{self.name} surrounds themselves with an Arcane Barrier, gaining +5 defense for 3 turns!{Style.RESET_ALL}")
            return True
            
        self.abilities = [
            {"name": "Fireball", "function": fireball, "cooldown": 3, "description": "Launch a powerful fireball dealing 180% damage"},
            {"name": "Arcane Barrier", "function": arcane_barrier, "cooldown": 4, "description": "Create a magical barrier that gives +5 defense for 3 turns"}
        ]
        
    def reduce_cooldowns(self):
        super().reduce_cooldowns()
        
        # Check if Arcane Barrier is expiring
        if "Arcane Barrier" in self.status_effects:
            self.status_effects["Arcane Barrier"] -= 1
            if self.status_effects["Arcane Barrier"] <= 0:
                self.defense -= 5  # Remove temporary defense
                del self.status_effects["Arcane Barrier"]
                print(f"{Fore.BLUE}Arcane Barrier fades from {self.name}.{Style.RESET_ALL}")


class Archer(Character):
    def __init__(self, name):
        super().__init__(name, max_health=90, base_attack_power=18, defense=3)
        
        # Define Archer abilities
        def quick_shot(self, target):
            """Fires two arrows in quick succession"""
            if not target:
                print(f"{Fore.RED}No target specified for Quick Shot!{Style.RESET_ALL}")
                return False
                
            damage_per_arrow = int(self.base_attack_power * 0.7)
            total_damage = 0
            
            print(f"{Fore.GREEN}{self.name} fires two arrows in rapid succession!{Style.RESET_ALL}")
            
            # First arrow
            if random.random() < 0.9:  # 90% chance to hit
                target.health = max(0, target.health - damage_per_arrow)
                total_damage += damage_per_arrow
                print(f"{Fore.GREEN}First arrow hits for {damage_per_arrow} damage!{Style.RESET_ALL}")
            else:
                print(f"{Fore.GREEN}First arrow misses!{Style.RESET_ALL}")
                
            # Second arrow
            if random.random() < 0.7:  # 70% chance to hit
                target.health = max(0, target.health - damage_per_arrow)
                total_damage += damage_per_arrow
                print(f"{Fore.GREEN}Second arrow hits for {damage_per_arrow} damage!{Style.RESET_ALL}")
            else:
                print(f"{Fore.GREEN}Second arrow misses!{Style.RESET_ALL}")
                
            print(f"{Fore.GREEN}Total damage: {total_damage}{Style.RESET_ALL}")
            return True
            
        def evade(self, target):
            """Increases chance to evade the next attack"""
            self.status_effects["Evade"] = 2  # Gives 2 chances to evade
            print(f"{Fore.GREEN}{self.name} prepares to evade the next attacks!{Style.RESET_ALL}")
            return True
            
        self.abilities = [
            {"name": "Quick Shot", "function": quick_shot, "cooldown": 3, "description": "Fire two arrows with 70% base damage each"},
            {"name": "Evade", "function": evade, "cooldown": 4, "description": "Gain a high chance to evade the next 2 attacks"}
        ]
        
    def attack(self, target):
        # Archers have a chance for critical hits
        crit_chance = 0.2  # 20% chance
        is_critical = random.random() < crit_chance
        
        # Calculate damage
        damage_multiplier = random.uniform(0.8, 1.2)
        raw_damage = int(self.base_attack_power * damage_multiplier)
        
        if is_critical:
            raw_damage = int(raw_damage * 1.5)
            
        # Apply defense reduction
        actual_damage = max(1, raw_damage - target.defense)
        
        # Handle special effects on target
        if "Divine Shield" in target.status_effects and target.status_effects["Divine Shield"] > 0:
            print(f"{Fore.CYAN}Divine Shield absorbs the attack!{Style.RESET_ALL}")
            target.status_effects["Divine Shield"] -= 1
            if target.status_effects["Divine Shield"] <= 0:
                del target.status_effects["Divine Shield"]
            return 0
            
        # Apply damage
        target.health = max(0, target.health - actual_damage)
        
        if is_critical:
            print(f"{Fore.YELLOW}Critical hit!{Style.RESET_ALL}")
            
        return actual_damage


class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, max_health=110, base_attack_power=14, defense=7)
        
        # Define Paladin abilities
        def holy_strike(self, target):
            """Deals holy damage with bonus effect"""
            if not target:
                print(f"{Fore.RED}No target specified for Holy Strike!{Style.RESET_ALL}")
                return False
                
            damage = int(self.base_attack_power * 1.5)  # 150% base damage
            healing = int(damage * 0.3)  # 30% of damage dealt is returned as healing
            
            target.health = max(0, target.health - damage)
            self.heal(healing)
            
            print(f"{Fore.YELLOW}{self.name} strikes {target.name} with holy light for {damage} damage and heals for {healing} health!{Style.RESET_ALL}")
            return True
            
        def divine_shield(self, target):
            """Creates a divine shield that blocks the next attack"""
            self.status_effects["Divine Shield"] = 1  # Blocks 1 attack
            print(f"{Fore.YELLOW}{self.name} is surrounded by a Divine Shield that will block the next attack!{Style.RESET_ALL}")
            return True
            
        self.abilities = [
            {"name": "Holy Strike", "function": holy_strike, "cooldown": 3, "description": "Deal 150% damage and heal for 30% of damage dealt"},
            {"name": "Divine Shield", "function": divine_shield, "cooldown": 5, "description": "Create a shield that blocks the next attack completely"}
        ]
        
    def heal(self, amount):
        # Paladins get a 20% boost to all healing
        boosted_amount = int(amount * 1.2)
        old_health = self.health
        self.health = min(self.max_health, self.health + boosted_amount)
        healed = self.health - old_health
        
        if healed > 0:
            print(f"{Fore.GREEN}{self.name} heals for {healed} health (20% Paladin bonus included)!{Style.RESET_ALL}")
            
        return healed


class Necromancer(Character):
    def __init__(self, name):
        super().__init__(name, max_health=85, base_attack_power=16, defense=3)
        self.minions = 0  # Number of active minions
        
        # Define Necromancer abilities
        def summon_skeleton(self, target):
            """Summons a skeleton minion that deals damage each turn"""
            self.minions += 1
            print(f"{Fore.MAGENTA}{self.name} summons a skeleton minion! Total minions: {self.minions}{Style.RESET_ALL}")
            return True
            
        def life_drain(self, target):
            """Drains life from the target"""
            if not target:
                print(f"{Fore.RED}No target specified for Life Drain!{Style.RESET_ALL}")
                return False
                
            damage = int(self.base_attack_power * 1.2)
            healing = damage  # 100% of damage is returned as healing
            
            target.health = max(0, target.health - damage)
            self.heal(healing)
            
            print(f"{Fore.MAGENTA}{self.name} drains {damage} life from {target.name} and heals for {healing} health!{Style.RESET_ALL}")
            return True
            
        self.abilities = [
            {"name": "Summon Skeleton", "function": summon_skeleton, "cooldown": 3, "description": "Summon a skeleton minion that attacks each turn"},
            {"name": "Life Drain", "function": life_drain, "cooldown": 4, "description": "Drain life from the target, healing yourself for the same amount"}
        ]
        
    def attack(self, target):
        # Base attack
        damage_multiplier = random.uniform(0.8, 1.2)
        raw_damage = int(self.base_attack_power * damage_multiplier)
        
        # Apply defense reduction
        actual_damage = max(1, raw_damage - target.defense)
        
        # Handle special effects on target
        if "Divine Shield" in target.status_effects and target.status_effects["Divine Shield"] > 0:
            print(f"{Fore.CYAN}Divine Shield absorbs the attack!{Style.RESET_ALL}")
            target.status_effects["Divine Shield"] -= 1
            if target.status_effects["Divine Shield"] <= 0:
                del target.status_effects["Divine Shield"]
            return 0
            
        if "Evade" in target.status_effects and target.status_effects["Evade"] > 0:
            evasion_chance = target.status_effects["Evade"] * 0.8
            if random.random() < evasion_chance:
                print(f"{Fore.CYAN}{target.name} evades the attack!{Style.RESET_ALL}")
                target.status_effects["Evade"] -= 1
                if target.status_effects["Evade"] <= 0:
                    del target.status_effects["Evade"]
                return 0
                
        # Apply damage
        target.health = max(0, target.health - actual_damage)
        
        # Minion attacks (each minion deals 30% of base damage)
        minion_damage = 0
        if self.minions > 0:
            for i in range(self.minions):
                if random.random() < 0.7:  # 70% chance for each minion to hit
                    minion_hit = int(self.base_attack_power * 0.3)
                    target.health = max(0, target.health - minion_hit)
                    minion_damage += minion_hit
                    
            if minion_damage > 0:
                print(f"{Fore.MAGENTA}Skeleton minions deal an additional {minion_damage} damage!{Style.RESET_ALL}")
                
        return actual_damage + minion_damage


class EvilWizard(Character):
    def __init__(self):
        super().__init__("Maleficus the Dark Wizard", max_health=200, base_attack_power=18, defense=4)
        self.phase = 1  # Boss phases
        self.regeneration = 5  # Health regenerated each turn
        
        # Define Evil Wizard abilities
        def shadow_blast(self, target):
            """Deals high shadow damage to the target"""
            if not target:
                return False
                
            damage = int(self.base_attack_power * 2.2)  # 220% base damage
            target.health = max(0, target.health - damage)
            print(f"{Fore.RED}{self.name} casts Shadow Blast at {target.name}, dealing {damage} damage!{Style.RESET_ALL}")
            return True
            
        def summon_minions(self, target):
            """Summons shadow minions that attack the player"""
            self.status_effects["Shadow Minions"] = 3  # Lasts for 3 turns
            print(f"{Fore.RED}{self.name} summons shadow minions to assist in battle for 3 turns!{Style.RESET_ALL}")
            return True
            
        def dark_barrier(self, target):
            """Creates a barrier that reduces incoming damage"""
            self.defense += 6  # Permanent defense boost for this battle
            print(f"{Fore.RED}{self.name} surrounds himself with a Dark Barrier, gaining +6 defense permanently!{Style.RESET_ALL}")
            return True
            
        def catastrophe(self, target):
            """Ultimate ability that deals massive damage"""
            if not target:
                return False
                
            damage = int(self.base_attack_power * 3.0)  # 300% base damage
            target.health = max(0, target.health - damage)
            print(f"{Fore.RED}{self.name} unleashes CATASTROPHE on {target.name}, dealing {damage} massive damage!{Style.RESET_ALL}")
            return True
            
        self.abilities = [
            {"name": "Shadow Blast", "function": shadow_blast, "cooldown": 3, "description": "Unleash shadow energy dealing high damage"},
            {"name": "Summon Minions", "function": summon_minions, "cooldown": 4, "description": "Summon shadow minions that attack for 3 turns"},
            {"name": "Dark Barrier", "function": dark_barrier, "cooldown": 5, "description": "Create a barrier increasing defense permanently"},
            {"name": "Catastrophe", "function": catastrophe, "cooldown": 6, "description": "Ultimate spell dealing massive damage"}
        ]
        
    def attack(self, target):
        # Check if stunned
        if "Stunned" in self.status_effects and self.status_effects["Stunned"] > 0:
            print(f"{Fore.CYAN}{self.name} is stunned and cannot attack!{Style.RESET_ALL}")
            self.status_effects["Stunned"] -= 1
            if self.status_effects["Stunned"] <= 0:
                del self.status_effects["Stunned"]
            return 0
            
        # Base wizard attack
        damage_multiplier = random.uniform(0.9, 1.3)  # Wizard has slightly higher damage potential
        raw_damage = int(self.base_attack_power * damage_multiplier)
        
        # Phase 2 bonus damage (when below 50% health)
        if self.health < (self.max_health / 2) and self.phase == 1:
            self.phase = 2
            print(f"\n{Fore.RED}*** {self.name} enters Phase 2, growing more powerful! ***{Style.RESET_ALL}")
            self.base_attack_power += 5
            self.regeneration += 3
            
        # Phase 3 bonus damage (when below 25% health)
        if self.health < (self.max_health / 4) and self.phase == 2:
            self.phase = 3
            print(f"\n{Fore.RED}*** {self.name} enters Phase 3, reaching full power! ***{Style.RESET_ALL}")
            self.base_attack_power += 7
            self.regeneration += 5
            
        # Apply defense reduction
        actual_damage = max(1, raw_damage - target.defense)
        
        # Handle special effects on target
        if "Divine Shield" in target.status_effects and target.status_effects["Divine Shield"] > 0:
            print(f"{Fore.CYAN}Divine Shield absorbs the attack!{Style.RESET_ALL}")
            target.status_effects["Divine Shield"] -= 1
            if target.status_effects["Divine Shield"] <= 0:
                del target.status_effects["Divine Shield"]
            return 0
            
        if "Evade" in target.status_effects and target.status_effects["Evade"] > 0:
            evasion_chance = target.status_effects["Evade"] * 0.8
            if random.random() < evasion_chance:
                print(f"{Fore.CYAN}{target.name} evades the attack!{Style.RESET_ALL}")
                target.status_effects["Evade"] -= 1
                if target.status_effects["Evade"] <= 0:
                    del target.status_effects["Evade"]
                return 0
                
        # Shadow Minions bonus damage
        if "Shadow Minions" in self.status_effects and self.status_effects["Shadow Minions"] > 0:
            minion_damage = int(self.base_attack_power * 0.5)
            actual_damage += minion_damage
            print(f"{Fore.RED}Shadow Minions deal an additional {minion_damage} damage!{Style.RESET_ALL}")
            
        # Apply damage
        target.health = max(0, target.health - actual_damage)
        return actual_damage
        
    def take_turn(self, player):
        # First, regenerate health
        if self.health < self.max_health:
            regen_amount = self.heal(self.regeneration)
            if regen_amount > 0:
                print(f"{Fore.RED}{self.name} regenerates {regen_amount} health!{Style.RESET_ALL}")
                
        # Reduce cooldowns
        self.reduce_cooldowns()
        
        # Decide what action to take based on AI logic
        # Phase 3 - use Catastrophe if available
        if self.phase == 3 and "Catastrophe" not in self.ability_cooldowns:
            print(f"{Fore.RED}{self.name} prepares a devastating spell...{Style.RESET_ALL}")
            time.sleep(1)
            self.use_ability("Catastrophe", player)
            return
            
        # If health is low and Dark Barrier is available, use it
        if self.health < (self.max_health * 0.4) and "Dark Barrier" not in self.ability_cooldowns:
            self.use_ability("Dark Barrier")
            return
            
        # If Shadow Blast is available and not in danger, use it
        if "Shadow Blast" not in self.ability_cooldowns and self.health > (self.max_health * 0.3):
            self.use_ability("Shadow Blast", player)
            return
            
        # If in Phase 2+ and Summon Minions is available, use it
        if self.phase >= 2 and "Summon Minions" not in self.ability_cooldowns:
            self.use_ability("Summon Minions")
            return
            
        # Default: regular attack
        damage = self.attack(player)
        print(f"{Fore.RED}{self.name} attacks {player.name} for {damage} damage!{Style.RESET_ALL}")


def slow_print(text, delay=0.03):
    """Print text with a slight delay between characters for effect"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def display_intro():
    """Display the game introduction"""
    print(f"\n{Fore.CYAN}=" * 80)
    slow_print(f"{Fore.YELLOW}THE DARK TOWER: DEFEAT THE WIZARD", 0.05)
    print(f"{Fore.CYAN}=" * 80)
    slow_print(f"{Fore.WHITE}The kingdom lies in shadow. For centuries, Maleficus the Dark Wizard has ruled from his obsidian tower,")
    slow_print(f"spreading corruption across the once-beautiful landscape.")
    slow_print(f"You are the realm's last hope - a hero chosen by destiny to challenge the wizard and restore light to the world.")
    slow_print(f"Your journey has led you to the top of the Dark Tower, where Maleficus awaits...")
    slow_print(f"Steel your nerves, brave warrior. The final battle begins now!{Style.RESET_ALL}", 0.04)
    print(f"{Fore.CYAN}=" * 80 + Style.RESET_ALL)
    time.sleep(1)


def choose_character():
    """Let player choose their character class"""
    print(f"\n{Fore.CYAN}Choose your hero class:{Style.RESET_ALL}")
    print(f"{Fore.RED}1. Warrior {Fore.WHITE}- A strong melee fighter with high health and defense. Special abilities: Battle Cry and Shield Bash.{Style.RESET_ALL}")
    print(f"{Fore.BLUE}2. Mage {Fore.WHITE}- A powerful spellcaster with high damage but low health. Special abilities: Fireball and Arcane Barrier.{Style.RESET_ALL}")
    print(f"{Fore.GREEN}3. Archer {Fore.WHITE}- A ranged attacker with balanced stats and high critical chance. Special abilities: Quick Shot and Evade.{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}4. Paladin {Fore.WHITE}- A holy warrior with high defense and healing powers. Special abilities: Holy Strike and Divine Shield.{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}5. Necromancer {Fore.WHITE}- A dark summoner who controls undead minions. Special abilities: Summon Skeleton and Life Drain.{Style.RESET_ALL}")
    
    while True:
        try:
            choice = int(input(f"\n{Fore.CYAN}Enter your choice (1-5): {Style.RESET_ALL}"))
            if 1 <= choice <= 5:
                name = input(f"\n{Fore.CYAN}Enter your hero's name: {Style.RESET_ALL}")
                
                if choice == 1:
                    return Warrior(name)
                elif choice == 2:
                    return Mage(name)
                elif choice == 3:
                    return Archer(name)
                elif choice == 4:
                    return Paladin(name)
                elif choice == 5:
                    return Necromancer(name)
            else:
                print(f"{Fore.RED}Invalid choice. Please enter a number between 1 and 5.{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Invalid input. Please enter a number.{Style.RESET_ALL}")


def display_abilities(character):
    """Display character abilities"""
    print(f"\n{Fore.CYAN}Your Abilities:{Style.RESET_ALL}")
    for i, ability in enumerate(character.abilities, 1):
        cooldown_info = f"(Cooldown: {character.ability_cooldowns.get(ability['name'], 0)}/{ability['cooldown']})" if ability['name'] in character.ability_cooldowns else ""
        print(f"{i}. {ability['name']} - {ability['description']} {cooldown_info}")


def player_turn(player, wizard):
    """Handle player's turn"""
    player.display_status()
    
    # Check if player is stunned
    if "Stunned" in player.status_effects and player.status_effects["Stunned"] > 0:
        print(f"{Fore.RED}You are stunned and cannot take action this turn!{Style.RESET_ALL}")
        player.status_effects["Stunned"] -= 1
        if player.status_effects["Stunned"] <= 0:
            del player.status_effects["Stunned"]
        return
    
    print(f"\n{Fore.CYAN}Choose your action:{Style.RESET_ALL}")
    print(f"1. Attack")
    print(f"2. Use Ability")
    print(f"3. Heal (Restores 20-30 health)")
    print(f"4. View Wizard Status")
    
    while True:
        try:
            choice = int(input(f"\n{Fore.CYAN}Enter your choice (1-4): {Style.RESET_ALL}"))
            
            if choice == 1:  # Attack
                damage = player.attack(wizard)
                print(f"{Fore.GREEN}{player.name} attacks {wizard.name} for {damage} damage!{Style.RESET_ALL}")
                break
                
            elif choice == 2:  # Use Ability
                display_abilities(player)
                
                ability_choice = int(input(f"\n{Fore.CYAN}Choose an ability (1-{len(player.abilities)}), or 0 to go back: {Style.RESET_ALL}"))
                
                if 1 <= ability_choice <= len(player.abilities):
                    ability = player.abilities[ability_choice - 1]
                    
                    # Check if ability is on cooldown
                    if ability["name"] in player.ability_cooldowns and player.ability_cooldowns[ability["name"]] > 0:
                        print(f"{Fore.RED}{ability['name']} is on cooldown for {player.ability_cooldowns[ability['name']]} more turns!{Style.RESET_ALL}")
                        continue
                        
                    # Use the ability
                    success = player.use_ability(ability["name"], wizard)
                    if success:
                        break
                elif ability_choice == 0:
                    continue  # Go back to action selection
                else:
                    print(f"{Fore.RED}Invalid ability choice.{Style.RESET_ALL}")
                    
            elif choice == 3:  # Heal
                heal_amount = random.randint(20, 30)
                actual_heal = player.heal(heal_amount)
                if actual_heal > 0:
                    print(f"{Fore.GREEN}{player.name} heals for {actual_heal} health!{Style.RESET_ALL}")
                else:
                    print(f"{Fore.YELLOW}You are already at full health!{Style.RESET_ALL}")
                break
                
            elif choice == 4:  # View Wizard Status
                wizard.display_status()
                continue  # Don't end turn, let player choose again
                
            else:
                print(f"{Fore.RED}Invalid choice. Please enter a number between 1 and 4.{Style.RESET_ALL}")
                
        except ValueError:
            print(f"{Fore.RED}Invalid input. Please enter a number.{Style.RESET_ALL}")
            
    # Reduce cooldowns at the end of turn
    player.reduce_cooldowns()


def run_battle(player, wizard):
    """Run the main battle loop"""
    turn = 1
    
    while player.health > 0 and wizard.health > 0:
        print(f"\n{Fore.CYAN}=" * 80)
        print(f"{Fore.YELLOW}TURN {turn}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}=" * 80 + Style.RESET_ALL)
        
        # Player's turn
        print(f"\n{Fore.GREEN}*** {player.name}'s Turn ***{Style.RESET_ALL}")
        player_turn(player, wizard)
        
        # Check if wizard is defeated
        if wizard.health <= 0:
            break
            
        # Small delay between turns
        time.sleep(1)
        
        # Wizard's turn
        print(f"\n{Fore.RED}*** {wizard.name}'s Turn ***{Style.RESET_ALL}")
        wizard.take_turn(player)
        
        # Increment turn counter
        turn += 1
        
        # Brief pause between turns
        time.sleep(1.5)
        
    # Display result
    if player.health <= 0:
        display_defeat(player, wizard)
    else:
        display_victory(player, wizard)


def display_victory(player, wizard):
    """Display victory message"""
    print(f"\n{Fore.CYAN}=" * 80)
    slow_print(f"{Fore.YELLOW}VICTORY!", 0.05)
    print(f"{Fore.CYAN}=" * 80)
    
    slow_print(f"{Fore.GREEN}With a final, decisive blow, {player.name} defeats {wizard.name}!")
    slow_print(f"The dark wizard falls to his knees, his malevolent power fading.")
    slow_print(f"\"Impossible... How could a mere mortal...\" he gasps, before dissolving into shadow.")
    slow_print(f"Light begins to return to the realm as the dark tower crumbles around you.")
    slow_print(f"You escape just in time to witness the dawn of a new era.")
    slow_print(f"The kingdom is saved, and your name will be remembered in legends for generations to come!")
    
    print(f"\n{Fore.YELLOW}Congratulations, {player.name}! You have defeated the evil wizard and saved the realm!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}=" * 80 + Style.RESET_ALL)


def display_defeat(player, wizard):
    """Display defeat message"""
    print(f"\n{Fore.CYAN}=" * 80)
    slow_print(f"{Fore.RED}DEFEAT!", 0.05)
    print(f"{Fore.CYAN}=" * 80)
    
    slow_print(f"{Fore.RED}Despite your valiant efforts, {wizard.name} proves too powerful.")
    slow_print(f"\"Foolish mortal,\" he cackles, \"did you truly believe you could challenge me?\"")
    slow_print(f"As darkness overtakes you, your last thoughts are of the kingdom you failed to save.")
    slow_print(f"The wizard's power grows stronger, and the realm falls deeper into shadow...")
    
    print(f"\n{Fore.RED}Game Over. The wizard has defeated you.{Style.RESET_ALL}")
    print(f"{Fore.CYAN}=" * 80 + Style.RESET_ALL)


def main():
    # Initialize colorama
    init()
    
    # Display intro
    display_intro()
    
    # Choose character
    player = choose_character()
    
    # Display chosen character abilities
    print(f"\n{Fore.CYAN}You have chosen the {player.__class__.__name__} class.{Style.RESET_ALL}")
    display_abilities(player)
    
    # Create the evil wizard
    wizard = EvilWizard()
    
    # Confirm start
    input(f"\n{Fore.YELLOW}Press Enter to begin the battle...{Style.RESET_ALL}")
    
    # Run the battle
    run_battle(player, wizard)
    
    # Play again?
    play_again = input(f"\n{Fore.CYAN}Would you like to play again? (y/n): {Style.RESET_ALL}").lower()
    if play_again == 'y':
        main()
    else:
        print(f"\n{Fore.YELLOW}Thank you for playing! Farewell, hero!{Style.RESET_ALL}")


if __name__ == "__main__":
    main()
