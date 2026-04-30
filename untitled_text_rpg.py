#Text based RPG coding practice exercise

# ============
# Player Table
# ============
player = {
    "name": "Adventurer",
    "level": 1,
    "health": 100,
    "stamina": 50,
    "gold": 25,
    "reputation": 0,
    "inventory": {
        "Bag Slots": 10,   # capacity
        "Health Potion": 2,
        "Rope": 1,
        "Torch": 3
    },
    "location": "Redwater"
}

# =============
# Levels Table
# =============
# key = level number → deltas gained on level-up
levels = {
    2: {"level": 2, "health": 30,  "stamina": 10,  "reputation": 1},
    3: {"level": 3, "health": 50,  "stamina": 30,  "reputation": 1},
    4: {"level": 4, "health": 100, "stamina": 50,  "reputation": 1},
    5: {"level": 5, "health": 150, "stamina": 100, "reputation": 1},
}

# ==========
# Shop Table
# ==========
# "slots" = how many bag slots one unit uses
# "price" = gold per unit
shop_inventory = {
    "Health Potion": {"stock": 10, "slots": 1, "price": 5},
    "Rope":          {"stock": 4,  "slots": 2, "price": 2},
    "Torch":         {"stock": 2,  "slots": 1, "price": 2},
    "Sword":         {"stock": 1,  "slots": 3, "price": 10},
    "Shield":        {"stock": 1,  "slots": 2, "price": 8},

}

#=========
#Map
#=========
# 5x5 grid #at is ajacent tiles
world_map = {
	1: {"gridref": 1, "location": "Redwater", "at1": None, "at2": None, "at3": None, "at4": None, "at5": 2, "at6": None, "at7": 6, "at8": 7},
	2: {"gridref": 2, "location": "Bridge", "at1": None, "at2": None, "at3": None, "at4": 1, "at5": 3, "at6": 6, "at7": 7, "at8": 8},
	3: {"gridref": 3, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	4: {"gridref": 4, "location": "Blind Man's Folly", "at1": None, "at2": None, "at3": None, "at4": 3, "at5": 5, "at6": 8, "at7": 9, "at8": 10}#,
	#3: {"gridref": 5, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 6, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 7, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 8, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 9, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 10, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 11, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 12, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 13, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 14, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 15, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 16, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 17, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 18, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 19, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 20, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 21, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 22, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 23, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 24, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9},
	#3: {"gridref": 25, "location": "The Farm", "at1": None, "at2": None, "at3": None, "at4": 2, "at5": 4, "at6": 7, "at7": 8, "at8": 9}
}

#==========
#Item Stats
#==========
#Scaling by level 
sword_stats = {
	1: {"level": 1, "AP": 3},
	2: {"level": 2, "AP": 5},
	3: {"level": 3, "AP": 10},
	4: {"level": 4, "AP": 15},
	5: {"level": 5, "AP": 20}
}

sheild_stats = {
	1: {"level": 1, "Block": 3},
	2: {"level": 2, "Block": 5},
	3: {"level": 3, "Block": 10},
	4: {"level": 4, "Block": 15},
	5: {"level": 5, "Block": 20}
}

#==========
#Monsters
#==========
enemy_npc_name = {
	1: {"Wolf"},
	2: {"Zombie"},
	3: {"Necromancer"},
	4: {"Urchin"},
	5: {"Bandit"}
}
#stats are placeholders these will scale off player level 
enemy_npc_stats = {
	"level": 0,
	"health": 0,
	"AP": 0
}

#==========
#Bosses
#==========
