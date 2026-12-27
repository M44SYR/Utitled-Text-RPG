"""checked 18/10/26"""

import player
import random
from utils.std_utils import lore_text
from utils.std_utils import fit_text
from player import equipped_items
from utils.ui_state import message
from utils import ui_state

def set_start_location(player, world):
	start_tile = random.choice(list(world.world_1.keys()))
	player.player_current_location["world"] = "world_1"
	player.player_current_location["node"] = start_tile
	player.player_current_location["is_safe"] = True
	
	node = world.world_1[start_tile]
	
	lore_text(f"Your starting area is: {node['name']}.")

def take_player_name():
	player.player_name = input("Enter name: ").strip().title()
	return player.player_name

def initialise_player_stats():
	for stat in player.player_stats["base"]:
		player.player_stats["max"][stat] = (player.player_stats["base"][stat] + player.player_stats["add"][stat])
		
		player.player_stats["current"][stat] = (player.player_stats["max"][stat])
		
def show_bag(player):
	
	print("┌───────────── BAG ─────────────┐")
	print("│                               │")
	print("│  [1]        [2]        [3]    │")
	print("│                               │")
	print("│  [4]        [5]        [6]    │")
	print("│                               │")
	print("├───────────────────────────────┤")
	print(f"│ Gold: {player.base_inventory['gold']:<22}  │")
	print(f"│ Torch: {player.base_inventory['cons_torch']:<5} "
	      f"Health Pot: {player.base_inventory['cons_health_pot']:<3}  │")
	print("└───────────────────────────────┘")
	
	input(f"Enter to exit")
	
def show_equipped():
	
	print("┌────────── EQUIPPED ───────────┐")
	print(f"│  [HEAD] {fit_text(equipped_items['head_slot']['name'], 20):<20}  │")
	print(f"│  [SHOULDER] {fit_text(equipped_items['shoulder_slot']['name'], 16):<18}│") 
	print(f"│  [CHEST] {fit_text(equipped_items['chest_slot']['name'], 19):<18}  │")
	print(f"│  [WRIST] {fit_text(equipped_items['wrist_slot']['name'], 19):<18}  │")
	print(f"│  [HANDS] {fit_text(equipped_items['hands_slot']['name'], 19):<18}  │")
	print(f"│  [LEGS] {fit_text(equipped_items['legs_slot']['name'], 20):<20}  │") 
	print(f"│  [FEET] {fit_text(equipped_items['feet_slot']['name'], 20):<20}  │")
	print("├───────────────────────────────┤")
	print(f"│  [MAIN HAND] {fit_text(equipped_items['main_hand']['name'], 15):<17}│")
	print(f"│  [OFF HAND] {fit_text(equipped_items['off_hand']['name'], 16):<18}│")
	print(f"│  [JEWELLERY] {fit_text(equipped_items['jewellery_slot']['name'], 15):<17}│")
	print("└───────────────────────────────┘")
	
	input(f"Enter to exit")
	
def update_inventory():
	pass

def equip_new_item():
	pass
	# check item's slot
	# check what is currently equipped in that slot
	# remove currently equipped item
	# put new item into equipment slot
	# put old equipped item into the bag slot the new item came from
	# recalculate player stats

def unequip_item():
	pass
	# find an empty bag slot
	# if no empty slot:
	#     refuse unequip
	# otherwise:
	#     move equipped item into empty bag slot
	#     clear equipment slot
	#     recalculate player stats
	
def recalculate_player_stats(): 
	# usually run after equiping/unequiping items not to be confused with similar function for post event 
	# establish slot 
	# get pre and post slot states
	# net off the differnece to calculate change
	# update the player_stats["add"] table
	pass

def player_rest():
	player.player_stats["current"]["health"] = player.player_stats["max"]["health"]
		
	player.player_stats["current"]["stamina"] = player.player_stats["max"]["stamina"]
		
	player.player_stats["current"]["mana"] = player.player_stats["max"]["mana"]
		
	ui_state.message["message"] = "Setting camp..."
	
def player_cant_rest():
	ui_state.message["message"] = "Danger lurks..."

def search_area():
	ui_state.message["message"] = "You search the area..."
	
def level_up():
	ui_state.message["message"] = "Ding! Level Up!"
	
