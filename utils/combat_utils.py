"""Checked functions and imports 18/10/26"""

import random
import player
from utils.std_utils import lore_text
from utils import ui_state

STAMINA_COST = 10
STRENGTH_ADJUST = 100
FLEE_THRESHOLD = 70
FLANK_THRESHOLD = 70
FLANK_BONUS = player.player_stats["current"]["strength"] / 10
	
def roll_attack_dice():
	atk_roll = random.randint(1,6)
	return atk_roll
	
def attempt_to_flee():
	flee_roll = random.randint(1,100)
	if flee_roll >= FLEE_THRESHOLD:
		return True
	else:
		return False

def attempt_to_flank(mob):
	if player.player_stats["current"]["stamina"] < STAMINA_COST:
		lore_text("You have no energy left to fight")
		return False
	
	player.player_stats["current"]["stamina"] -= STAMINA_COST
	flank_roll = random.randint(1,100)
		
	if flank_roll >= FLANK_THRESHOLD:
		damage = player.player_stats["current"]["strength"]/STRENGTH_ADJUST * player.player_stats["current"]["luck"]+ FLANK_BONUS
		
		mob.health -= damage
		return True
			
	else:
		return False
			
def attack_mob(mob):
	if player.player_stats["current"]["stamina"] > 0:
		player.player_stats["current"]["stamina"] -= STAMINA_COST 
		atk_roll = roll_attack_dice()
		
		if atk_roll >=3:
			damage = player.player_stats["current"]["strength"]/STRENGTH_ADJUST * player.player_stats["current"]["luck"]
			mob.health -= damage
			
			ui_state.message["message"] = "You hit!"
		
		else: 
			ui_state.message["message"] = "You miss!"
		
	else :
		lore_text("You have no energy left to fight")
		
def combat_opener(mob):
	damage_roll = roll_attack_dice()
	if damage_roll > 3:
		
		crit_hit = player.player_stats["current"]["strength"]/STRENGTH_ADJUST * player.player_stats["current"]["luck"]
		
		mob.health -= crit_hit
		return True
			
	if damage_roll <=3 :
		
		player.player_stats["current"]["health"] -= mob.attack
		return False
		
		
def mob_counter(mob, absorb=0):
	mob_retaliate = mob.attack / random.randint(1,5)
	
	damage_taken = mob_retaliate - absorb
	
	if damage_taken < 0:
		damage_taken = 0
	
	player.player_stats["current"]["health"] -= damage_taken
	
def defend_attack():
	absorb = 10

	player.player_stats["current"]["stamina"] += 10

	if player.player_stats["current"]["stamina"] > player.player_stats["max"]["stamina"]:
		player.player_stats["current"]["stamina"] = player.player_stats["max"]["stamina"]

	return absorb
	
def special_attack(mob):
	pass
	
def use_pot():
	if player.base_inventory['cons_health_pot'] <= 0:
			
			lore_text("You dont have any potions")
			return
			
	if player.player_stats["current"]["health"] == player.player_stats["max"]["health"]:

		lore_text("You are already at full health")
		return
		
	health_missing = (

		player.player_stats["max"]["health"]
		- player.player_stats["current"]["health"]
	)
	if health_missing <= 50:
		player.player_stats["current"]["health"] = player.player_stats["max"]["health"]
	
	else:
		player.player_stats["current"]["health"] += 50
		
def resolve_turn(mob):
	if player.player_stats["current"]["health"] == 0 :
		game_over()
	
	if mob.health == 0 :
		combat_victory()
		return False
	
	else:
		return 
	
def combat_victory():
	lore_text("You have defeated your foe!")
	
def game_over():
	lore_text("You have died, your adventure has ended.. For now!")
	

			
