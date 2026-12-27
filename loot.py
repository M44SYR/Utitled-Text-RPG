class LOOT:
	def __init__(self, name, slot, stat_type="", add_value=0, drop_chance=0):
		self.name = name
		self.slot = slot
		self.stat_type = stat_type
		self.add_value = add_value
		self.drop_chance = drop_chance
		self.drop_from = []
		
