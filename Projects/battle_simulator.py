import time as t

class Character:
    def __init__(self,name,hitpoints,attack,defense,heal):
        self.name = name
        self.hitpoints = hitpoints
        self.attack = attack
        self.defense = min(defense, 100)
        self.heal = heal
        self.maxhp = hitpoints

    def display_health(self):
        print(f"{self.name} has {self.hitpoints} health!")

    def take_damage(self,attacker):
        if self.hitpoints <= 0:
            print(f"{self.name} is already defeated and cannot be attacked!")
            return
        damage = (1 - self.defense/100)*attacker.attack
        self.hitpoints = max(0,self.hitpoints - damage)
        print(f"{self.name} took {damage} damage from {attacker.name} and blocked {attacker.attack - damage} damage!")
        self.display_health()

    def attack_target(self,target):
        if self.hitpoints <= 0:
            print(f"{self.name} cannot attack because they have died")
            return
        if target.hitpoints <= 0:
            print(f"{target.name} is already defeated and cannot be attacked!")
            return
        print(f"{self.name} attacked the {target.name} for {self.attack} hitpoints!")
        target.take_damage(self)
        self.display_health()

    def regenerate(self):
        if self.hitpoints <= 0:
            print(f"{self.name} cannot regenerate because they have died")
            return
        if self.hitpoints == self.maxhp:
            print(f"{self.name} is already at full health and cannot regenerate!")
            return
        self.hitpoints = min(self.maxhp,self.hitpoints + self.heal)
        print(f"{self.name} regenerated {self.heal} hitpoints!")
        self.display_health()

    def display_stats(self):
        print(f"{self.name} stats:\n hitpoints: {self.hitpoints}\n attack: {self.attack} \n defense: {self.defense} \n heal: {self.heal}")

enemy = Character("Mage of the Deep",500, 100, 10, 20)
player = Character("Reaper",750,250,25, 10)

player.display_stats()
t.sleep(0.5)
enemy.display_stats()
t.sleep(3)
enemy.attack_target(player)
t.sleep(2)
player.attack_target(enemy)
t.sleep(2)
player.regenerate()