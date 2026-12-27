"""checked 18/10/26"""

import world
import random
from player import player_current_location
from NPCs.enemy_npcs import MOB_TYPES

def initialise_world_safety(world):
	start_world = player_current_location["world"]
	world_to_init = getattr(world, start_world)
	for node in world_to_init :
		safety_roll = random.randint(1,6)
		if safety_roll <=2 :
			world_to_init[node]["is_safe"] = True
		else :
			world_to_init[node]["is_safe"] = False
	

def make_start_node_safe(world):
	start_node = player_current_location["node"]
	start_world = player_current_location["world"]
	current_world = getattr(world, start_world)
	
	current_world[start_node]["is_safe"] = True
	
def initialise_mobs(world):
	world_to_init = getattr(world, "world_1")
	for each in world_to_init:
		if world_to_init[each]["is_safe"] == False :
			world_to_init[each]["mob"] = random.choice(list(MOB_TYPES))
	
def initialise_bosses():
	pass
	
def initialise_chests():
	pass
	
def initialise_starter_chest():
	pass
	#using the initial start location
	#write the start location to the starter chest in thenloot table
	#re assign loot in the loot table from the start location as a bonus loot drop on boss 1 if they spot the extra action and use it of "cut open the beasts body with your sword"  
	#when a player selects search area on the start location they find the starter chest

