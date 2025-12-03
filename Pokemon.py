# Student ID:201860766 Name:Guanjie Chen
import httpx

class Pokemon:
    def __init__(self, name, level=50):
        self.name = name.lower()
        self.level = level
        self.stats = self._fetch_and_calculate_stats()
        self.current_hp = self.stats['hp']
    
    def _fetch_and_calculate_stats(self):
        pokemon_data = {
            "pikachu": {
                "stats": [
                    {"base_stat": 35, "stat": {"name": "hp"}},
                    {"base_stat": 55, "stat": {"name": "attack"}},
                    {"base_stat": 40, "stat": {"name": "defense"}},
                    {"base_stat": 113, "stat": {"name": "speed"}}
                ]
            },
            "bulbasaur": {
                "stats": [
                    {"base_stat": 45, "stat": {"name": "hp"}},
                    {"base_stat": 49, "stat": {"name": "attack"}},
                    {"base_stat": 49, "stat": {"name": "defense"}},
                    {"base_stat": 68, "stat": {"name": "speed"}}
                ]
            },
            "charmander": {
                "stats": [
                    {"base_stat": 39, "stat": {"name": "hp"}},
                    {"base_stat": 52, "stat": {"name": "attack"}},
                    {"base_stat": 43, "stat": {"name": "defense"}},
                    {"base_stat": 65, "stat": {"name": "speed"}}
                ]
            },
            "squirtle": {
                "stats": [
                    {"base_stat": 44, "stat": {"name": "hp"}},
                    {"base_stat": 48, "stat": {"name": "attack"}},
                    {"base_stat": 65, "stat": {"name": "defense"}},
                    {"base_stat": 43, "stat": {"name": "speed"}}
                ]
            },
            "mewtwo": {
                "stats": [
                    {"base_stat": 106, "stat": {"name": "hp"}},
                    {"base_stat": 110, "stat": {"name": "attack"}},
                    {"base_stat": 90, "stat": {"name": "defense"}},
                    {"base_stat": 130, "stat": {"name": "speed"}}
                ]
            },
            "ho-oh": {
                "stats": [
                    {"base_stat": 106, "stat": {"name": "hp"}},
                    {"base_stat": 130, "stat": {"name": "attack"}},
                    {"base_stat": 90, "stat": {"name": "defense"}},
                    {"base_stat": 90, "stat": {"name": "speed"}}
                ]
            },
            "pidgey": {
                "stats": [
                    {"base_stat": 40, "stat": {"name": "hp"}},
                    {"base_stat": 45, "stat": {"name": "attack"}},
                    {"base_stat": 40, "stat": {"name": "defense"}},
                    {"base_stat": 56, "stat": {"name": "speed"}}
                ]
            },
            "rattata": {
                "stats": [
                    {"base_stat": 30, "stat": {"name": "hp"}},
                    {"base_stat": 56, "stat": {"name": "attack"}},
                    {"base_stat": 35, "stat": {"name": "defense"}},
                    {"base_stat": 72, "stat": {"name": "speed"}}
                ]
            },
            "eevee": {
                "stats": [
                    {"base_stat": 55, "stat": {"name": "hp"}},
                    {"base_stat": 55, "stat": {"name": "attack"}},
                    {"base_stat": 50, "stat": {"name": "defense"}},
                    {"base_stat": 55, "stat": {"name": "speed"}}
                ]
            },
            "jigglypuff": {
                "stats": [
                    {"base_stat": 115, "stat": {"name": "hp"}},
                    {"base_stat": 45, "stat": {"name": "attack"}},
                    {"base_stat": 20, "stat": {"name": "defense"}},
                    {"base_stat": 20, "stat": {"name": "speed"}}
                ]
            }
        }
        
        data = pokemon_data[self.name]
        stats = {}
        for stat in data["stats"]:
            stat_name = stat["stat"]["name"]
            base_stat = stat["base_stat"]
            if stat_name == "hp":
                stats["hp"] = self._calculate_hp(base_stat)
            else:
                stats[stat_name] = self._calculate_stat(base_stat)
        return stats
    
    def _calculate_stat(self, base_stat):
        iv, ev = 15, 85
        return int(((2 * base_stat + iv + (ev / 4)) * self.level / 100) + 5)
    
    def _calculate_hp(self, base_stat):
        iv, ev = 15, 85
        return int(((2 * base_stat + iv + (ev / 4)) * self.level / 100) + self.level + 10)
    
    def attack(self, defender):
        base_power = 60
        damage = int((((2 * self.level * 0.4 + 2) * self.stats["attack"] * base_power) / 
                     (defender.stats["defense"] * 50)) + 2)
        damage = max(1, damage)
        defender.take_damage(damage)
        return damage
    
    def take_damage(self, amount):
        self.current_hp = max(0, self.current_hp - amount)
    
    def is_fainted(self):
        return self.current_hp <= 0

def question1():
    pikachu = Pokemon("pikachu")
    bulbasaur = Pokemon("bulbasaur")
    if pikachu.stats["speed"] > bulbasaur.stats["speed"]:
        return "Pikachu will attack first.\nReason: Pikachu's speed attribute (113) is higher than Bulbasaur (68), giving priority to fast Pokemon in battles."
    else:
        return "Bulbasaur will attack first."

def question2():
    charmander = Pokemon("charmander")
    squirtle = Pokemon("squirtle")

    charmander.attack(squirtle)
    squirtle.attack(charmander)
    
    return f"Defenders have{charmander.current_hp} HP left."

def question3():
    mewtwo = Pokemon("mewtwo")
    ho_oh = Pokemon("ho-oh")
    damage = mewtwo.attack(ho_oh)
    return f"{damage}points of damage。"

def question4():
    pidgey = Pokemon("pidgey")
    rattata = Pokemon("rattata")
    round_num = 0
    
    while not pidgey.is_fainted() and not rattata.is_fainted():
        round_num += 1
        if rattata.stats["speed"] > pidgey.stats["speed"]:
            rattata.attack(pidgey)
            if pidgey.is_fainted():
                return f"rattata wins, with a total of {round_num} rounds."
            pidgey.attack(rattata)
            if rattata.is_fainted():
                return f"Pidgey wins, with a total of {round_num} rounds."
        else:
            pidgey.attack(rattata)
            if rattata.is_fainted():
                return f"Pidgey wins, with a total of {round_num} rounds."
            rattata.attack(pidgey)
            if pidgey.is_fainted():
                return f"rarrara wins, with a total of {round_num} rounds."

def question5():
    eevee = Pokemon("eevee")
    jigglypuff = Pokemon("jigglypuff")
    
    while not eevee.is_fainted() and not jigglypuff.is_fainted():
        if eevee.stats["speed"] > jigglypuff.stats["speed"]:
            eevee.attack(jigglypuff)
            if jigglypuff.is_fainted():
                return f"eevee wins, remaining{eevee.current_hp}HP."
            jigglypuff.attack(eevee)
            if eevee.is_fainted():
                return f"Jigglypuff wins, remaining{jigglypuff.current_hp}HP."
        else:
            jigglypuff.attack(eevee)
            if eevee.is_fainted():
                return f"Jigglypuffwins, remaining{jigglypuff.current_hp}HP."
            eevee.attack(jigglypuff)
            if jigglypuff.is_fainted():
                return f"eevee wins, remaining{eevee.current_hp}HP."

print("Answer to Question 1:\n", question1())
print("Answer to Question 2:", question2())
print("Answer to Question 3:", question3())
print("Answer to Question 4:", question4())
print("Answer to Question 5:", question5())