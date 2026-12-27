from utils.std_utils import lore_text
from utils.ui_utils import compile_combat_opener_ui
from utils.ui_utils import compile_combat_ui
from utils.display_utils import clear_screen
from utils import combat_utils
from NPCs.enemy_npcs import spawn_mob
from utils import ui_state
import player
import world
import time

DELAY = 2

def combat_mid_select(mob):

	compile_combat_ui(player, world, ui_state, mob)
	while True:
		if player.player_stats["current"]["health"] == 0:
			break
		elif mob.health <= 0 :
			break
			
		else:
			combat_choice = input()
			#1 Attack
			#2 Defend
			#3 Special
			#4 Use Potion
				
			if combat_choice == "1":
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				combat_utils.attack_mob(mob)
				combat_utils.mob_counter(mob)
				combat_utils.resolve_turn(mob)
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				
			elif combat_choice == "2":
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				absorb = combat_utils.defend_attack()
				combat_utils.mob_counter(mob, absorb)
				combat_utils.resolve_turn(mob)
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				
			elif combat_choice == "3":
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				combat_utils.special_attack(mob)
				combat_utils.mob_counter(mob)
				combat_utils.resolve_turn(mob)
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				
			elif combat_choice == "4":
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)
				combat_utils.use_pot()
				combat_utils.mob_counter(mob)
				combat_utils.resolve_turn(mob)
				clear_screen()
				compile_combat_ui(player, world, ui_state, mob)

def combat_opener_select(ui_state, world):
	location_node = player.player_current_location["node"]
	
	if world.world_1[location_node]["mob"] != None :
		mob = spawn_mob(world.world_1[location_node]["mob"])
		clear_screen()
		ui_state.message["message"] = "You\'ve been ambushed!"
		compile_combat_opener_ui(player, world, ui_state, mob)
		lore_text(f"You\'ve been ambushed by a {mob.name} you next decision could be life or death!")
		time.sleep(DELAY)
		clear_screen()
		ui_state.message["message"] = "Select an option"
		compile_combat_opener_ui(player, world, ui_state, mob)
		opener_combat_choice = input()
		#1 Stand and fight
		#2 Attempt to flee
		#3 Attempt to flank the enemy
		
	if opener_combat_choice == "1":
		crit_success = combat_utils.combat_opener(mob)
		
		if crit_success == True :
			ui_state.message["message"] = "CRITICAL HIT!"
			compile_combat_ui(player, world, ui_state, mob)
			lore_text(f"You swing your weapon high above your head, summoning all of your might.. You get the first blow!")
			
		elif crit_success == False :
			ui_state.message["message"] = "You miss!"
			compile_combat_ui(player, world, ui_state, mob)
			lore_text(f"You proceed with such pace, it\'s a huge swing of your weapon.. It\'s an even bigger miss, the enemy parry\'s and counters your blow forcing you to take unavoidable damage")
			
		clear_screen()
		combat_mid_select(mob)
		
	elif opener_combat_choice == "2":
		flee_success = combat_utils.attempt_to_flee()
		
		if flee_success == False :
			ui_state.message["message"] = "Attempting to flee.."
			compile_combat_ui(player, world, ui_state, mob)
			lore_text(f"You failed to get away, the enemy caught up and attacked!")
			combat_mid_select(mob)
		
		else:
			ui_state.message["message"] = "Attempting to flee.."
			compile_combat_ui(player, world, ui_state, mob)
			lore_text(f"You have managed to give the enemy the slip, you are safe for now!")
		
	elif opener_combat_choice == "3":
		clear_screen()
		flank_success = combat_utils.attempt_to_flank(mob)
		
		if flank_success == True :
			ui_state.message["message"] = "Flank Sucess!"
			compile_combat_ui(player, world, ui_state, mob)
			lore_text(f"You sneak around the side before the enemy realises you have moved. you got the jump on them!")
			
		elif flank_success == False :
			ui_state.message["message"] = "Flank Failed"
			compile_combat_ui(player, world, ui_state, mob)
			lore_text(f"You failed to flank the enemy, you\'re instantly in the thick of the combat")
			
		clear_screen()
		combat_mid_select(mob)
		

		
