#main story text

import player
from utils import std_utils

def game_start(player):
	std_utils.npc_lore(f"""\n[Warm Voice]:- \"Are you there? Are you with us? ... Oh... steady now, take it easy. Start by telling us what your name is.\"\n""")
	
def act_1_open(player):
	std_utils.lore_text(f"""\n[{player.player_name}]:- \"i... i... it\'s {player.player_name}. What happened to me?\"""")
	std_utils.lore_text("\"........\"")
	std_utils.npc_lore(f"""\n[Warm Voice]:- \"Well {player.player_name}, you took a pretty hard fall running away from something. \nI don’t know what it was... but whatever it was, it had you spooked... \nThey call me Arty. I work as a blacksmith in the village.\"\n\"Take your time, get yourself sorted, and come see me at my forge when you’re ready.\"\n""")
