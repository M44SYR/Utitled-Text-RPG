"""checked 18/10/26"""

import random
import time
import sys

def lore_text(text, speed=0.06):
	for char in text :
		sys.stdout.write(char)
		sys.stdout.flush()
		time.sleep(speed)
	print()
	
def lore_input(text, speed=0.03):	
	for char in text:
		sys.stdout.write(char)
		sys.stdout.flush()
		time.sleep(speed)
	return input(" ")
	
def npc_lore(text, speed=0.06):
	for char in text:
		sys.stdout.write(char)
		sys.stdout.flush()
		time.sleep(speed)
	print()
	
def fit_text(text, width):
	if len(text) > width:
		return text[:width - 3] + "..."
	return text

def calc_luck_threshold():
	luck_threshold = random.randint(60,100)
	return luck_threshold

def roll_luck_dice():
	luck_multiplier = random.randint(1,3)
	return luck_multiplier
	
def buy_shop_item():
	pass
	
def loot_body_or_object():
	pass
	
def interact_npc():
	pass
	
def reveal_history_npc():
	pass
	
def update_trust():
	pass
