import utils.std_utils
import console
import sys
import time
 
dot1 = utils.std_utils.npc_lore(".")
dot2 = utils.std_utils.npc_lore("..")
dot3 = utils.std_utils.npc_lore("...")
dot4 = utils.std_utils.npc_lore("....")


while True:
	print("Loading")
	console.clear()
	print(f"Loading",{dot2})
	console.clear()
	print(f"Loading",{dot3})
	console.clear()
	print(f"Loading",{dot4})
	console.clear()

