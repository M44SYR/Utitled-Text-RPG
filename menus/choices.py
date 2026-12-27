""" checked 18/10/26"""

from utils.std_utils import lore_text
from utils.display_utils import clear_screen
from utils.ui_utils import draw_base_ui
from utils.ui_utils import draw_choices_ui
from utils.ui_utils import draw_nav_ui
from utils import ui_state
from utils import nav_utils
from utils import player_utils
from utils import combat_utils
from menus import combat_choices
import player
import world
import random
import time

DELAY = 2

def choice_select():
	clear_screen()
	ui_state.message["message"] = "Select an action"
	draw_base_ui(player, world, ui_state)
	draw_choices_ui(player, world, ui_state)
	choice = input()
	#1 Search the area
	#2 Move to another area
	#3 Rest
	#4 Open bags
	#5 Open equipped items

	if choice == "1":
		clear_screen()
		player_utils.search_area()
		draw_base_ui(player, world, ui_state)
		draw_choices_ui(player, world, ui_state)
		lore_text(f"You thouroughly search the area, leaving not a stone unturned")
		time.sleep(DELAY)
		
	if choice == "2":
		clear_screen()
		ui_state.message["message"] = "Which direction?"
		draw_base_ui(player, world, ui_state)
		draw_nav_ui(player, world, ui_state)
		lore_text(f"You gaze into your compass, which direction will you take?")
		ambushed = nav_utils.player_move(player, world, ui_state)
		if ambushed == True:
			draw_base_ui(player, world, ui_state)
			draw_choices_ui(player, world, ui_state)
			combat_choices.combat_opener_select(ui_state, world)
		else:
			draw_base_ui(player, world, ui_state)
			draw_choices_ui(player, world, ui_state)
		
	if choice == "3":
		clear_screen()
		current_world = player.player_current_location["world"]
		current_node = player.player_current_location["node"]
		
		world_map = getattr(world, current_world)
		node = world_map[current_node]
		
		
		
		if node["is_safe"] ==  True:
			player_utils.player_rest()
			clear_screen()
			draw_base_ui(player, world, ui_state)
			draw_choices_ui(player, world, ui_state)
			lore_text(f"You find a secluded area to camp for the night, your health, stamina and mana are fully restored")
			time.sleep(DELAY)
			
		else:
			player_utils.player_cant_rest()
			clear_screen()
			draw_base_ui(player, world, ui_state)
			draw_choices_ui(player, world, ui_state)
			lore_text(f"It\'s too dangerous to camp here for the night")
			time.sleep(DELAY)
			
	if choice == "4":
		clear_screen()
		player_utils.show_bag(player)
	if choice == "5":
		clear_screen()
		player_utils.show_equipped()
			
	
	
			
