battles = [
    {"name": "Reaper", "damage": 250, "received": 120, "won": True},
    {"name": "Mage", "damage": 100, "received": 250, "won": False},
    {"name": "Knight", "damage": 180, "received": 90, "won": True},
    {"name": "Dragon", "damage": 400, "received": 300, "won": True},
    {"name": "Goblin", "damage": 40, "received": 180, "won": False}
]
def analyze_battles(battles):
    if not battles:
        print("No Battles to summarize")
    else:
        print("Battle Summary:\n")
        total_damage = sum(battle["damage"] for battle in battles)
        total_damage_received = sum(battle["received"] for battle in battles)
        w_rate = sum(battle["won"] for battle in battles)/len(battles)

        #Logic to handle ties in top damage dealer
        current_top = None
        dealer = []


        for battle in battles:
            if current_top is None or battle["damage"] > current_top:
                current_top = battle["damage"]
                dealer = [battle["name"]]
            elif battle["damage"] == current_top:
                dealer.append(battle["name"])

        if len(dealer)>1:
            print(f"Top damage dealers: {', '.join(dealer)} ({current_top} damage)")
        else:
            print(f"Top damage dealt by {dealer[0]} with {current_top} damage")
        
        avg_damage = round(total_damage/len(battles))
        verdict = ""

        if w_rate >= 0.8:
            verdict="Excellent!" 
        elif w_rate>=0.5:
            verdict="Decent"
        else:
            verdict="Needs Improvement"

        print(f"Total damage dealt across {len(battles)} battles: {total_damage}")
        print(f"Total damage received across {len(battles)} battles: {total_damage_received}")
        print(f"The win rate is: {w_rate*100}% verdict: {verdict}")
        print(f"The average damage per battle is: {avg_damage}")
        print("sorted list:")
        print(sorted(battles, key=lambda battle: battle["damage"], reverse=True))
