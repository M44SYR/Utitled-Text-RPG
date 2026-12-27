class MOB:
	def __init__(self, name, health, attack, max_health):
		self.name = name
		self.location = []
		self.health = health
		self.max_health = max_health
		self.attack = attack
		self.loot = []
		self.stats = {}
		

MOB_TYPES = {
	"murloc": {
		"name": "Murloc",
		"health": 30,
		"max_health": 30,
		"attack": 5,
		"image": ""
	},

	"goblin": {
		"name": "Goblin",
		"health": 40,
		"max_health": 40,
		"attack": 7
	},

	"wolf": {
		"name": "Ash Wolf",
		"health": 25,
		"max_health": 25,
		"attack": 9
	}
}

def spawn_mob(mob_type):
	data = MOB_TYPES[mob_type]
	
	mob = MOB(
		data["name"],
		data["health"],
		data["attack"],
		data["max_health"]
	)
		
	return mob
