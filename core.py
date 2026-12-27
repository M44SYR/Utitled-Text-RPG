from utils import player_utils
from menus import choices
from utils import world_utils
from utils import display_utils
from utils import ui_utils
import logo
import player
import world
import lore

def main():
	logo.game_logo()
	lore.game_start(player)
	player_utils.take_player_name()
	lore.act_1_open(player)
	player_utils.initialise_player_stats()
	player_utils.set_start_location(player, world)
	world_utils.initialise_world_safety(world)
	world_utils.make_start_node_safe(world)
	world_utils.initialise_mobs(world)
	while True:
		choices.choice_select()
	
if __name__ == "__main__":
	main()
	
