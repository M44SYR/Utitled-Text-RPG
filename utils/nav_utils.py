"""checked functions and imports removed lore_input import as dead code 18/10/26"""

import player
import world
import random
from utils.std_utils import lore_text
from utils.display_utils import clear_screen
from utils import ui_state

def roll_move_dice():
	move_roll = random.randint(1,2)
	return move_roll
	
def print_current_location(player):
	location_node = player.player_current_location["node"]
	location_text = world.world_1[location_node]["name"]
	lore_text(f"You move to: {location_text}")
	
def player_move(player, world, ui_state):
	current_world = player.player_current_location["world"]
	current_node = player.player_current_location["node"]
	
	world_map = getattr(world, current_world)
	node = world_map[current_node]
	
	move_input = input()
	move = move_input.strip().upper()
	
	if move not in ("N", "E", "S", "W"):
		clear_screen()
		ui_state.message["message"] = "Try again only using N|E|S|W"
		return
		
	destination = node[move]
		
	if destination is None:
		lore_text("You cannot travel in that direction.")
		return
			
	player.player_current_location["node"] = destination
	
	#print_current_location(player)
	
	if not world_map[destination]["is_safe"]:
		return True
	
	return False

	

