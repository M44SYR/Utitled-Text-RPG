class NPC:
	def __init__(self, name, location):
		self.name = name
		self.location = location
		self.trust = 0
		self.inventory = []
		self.history = {}
		
	def update_trust(self, amount):
		self.trust += amount
		
	def move_to(self, location):
		self.location = location

class STORY_NPC(NPC):

	def __init__(self, name, location):
		super().__init__(name, location)
		self.quests = {}

