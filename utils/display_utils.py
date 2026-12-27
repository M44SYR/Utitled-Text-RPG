"""checked 18/10/26"""

import os

RESET = "\033[0m"

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"

try :
	import console
	PYTHONISTA = True
except ImportError :
	PYTHONISTA = False

def print_colour(text, colour_name):
	if PYTHONISTA :
		colours = {
			"red" : (1.0, 0.2, 0.2),
			"green" : (0.2, 1.0, 0.2),
			"yellow" : (1.0, 0.75, 0.15),
			"blue" : (0.3, 0.6, 1.0),
			"cyan" : (0.2, 0.8, 1.0)
			}
			
		console.set_color(*colours[colour_name])
		print(text)
		console.set_color()
			
	else :
		ansi = {
			"red" : RED,
			"green" : GREEN,
			"yellow" : YELLOW,
			"blue" : BLUE,
			"cyan" : CYAN
			}
			
		print(f"{ansi[colour_name]}{text}{RESET}")

def clear_screen():
	if PYTHONISTA :
		console.clear()
	else :
		os.system("cls" if os.name == "nt" else "clear")
		
def next_screen():
	input(f"Press enter..")
