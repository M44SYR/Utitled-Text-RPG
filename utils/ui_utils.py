"""checked 18/10/26 grown legs needs refractor"""

def get_location_name(player, world):
	current_world = player.player_current_location["world"]
	current_node = player.player_current_location["node"]
	
	world_map = getattr(world, current_world)
	
	location_name = world_map[current_node]["name"]
	
	return location_name

def stat_bar(current, maximum, width=20):
	if maximum <= 0:
		return "░" * width

	ratio = current / maximum
	ratio = max(0, min(ratio, 1))

	filled = int(ratio * width)
	empty = width - filled

	return "█" * filled + "░" * empty
	
def draw_base_ui(player, world, ui_state):
	player_name = player.player_name
	level = player.player_progress["player_level"]
	gold = player.base_inventory["gold"]

	health = player.player_stats["current"]["health"]
	max_health = player.player_stats["max"]["health"]

	mana = player.player_stats["current"]["mana"]
	max_mana = player.player_stats["max"]["mana"]

	stamina = player.player_stats["current"]["stamina"]
	max_stamina = player.player_stats["max"]["stamina"]

	location = get_location_name(player, world)
	
	message = ui_state.message["message"]

	print("╔══════════════════════════════════════════╗")
	print(f"║ {player_name:<18} LVL {level:<3} Gold: {gold:<7} ║")
	print("╠══════════════════════════════════════════╣")

	print(
		f"║ HP  [{stat_bar(health, max_health)}] "
		f"{health:>3.0f}/{max_health:<3.0f}       ║"
	)

	print(
		f"║ MP  [{stat_bar(mana, max_mana)}] "
		f"{mana:>3}/{max_mana:<3}       ║"
	)

	print(
		f"║ STA [{stat_bar(stamina, max_stamina)}] "
		f"{stamina:>3}/{max_stamina:<3}       ║"
	)

	print("╠══════════════════════════════════════════╣")
	print(f"║ Location: {location:<30} ║")
	print("╠══════════════════════════════════════════╣")
	print("║                                          ║")
	print(f"║ {message:<40} ║")
	print("║                                          ║")
	
def draw_choices_ui(player, world, ui_state):
	
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║"
	) 
	print("║                                          ║")
	print("╠══════════════════════════════════════════╣")
	print("║[1]Search [2]Move [3]Rest [4]Bags [5]Gear ║")
	print("╚══════════════════════════════════════════╝")

def draw_nav_ui(player, world, ui_state):
	
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║")
	print("║                                          ║"
	) 
	print("║                                          ║")
	print("╠══════════════════════════════════════════╣")
	print("║[N]North [E]East [S]South [W]West         ║")
	print("╚══════════════════════════════════════════╝")


def draw_base_combat_ui(player, mob, ui_state):
	
	enemy_name = mob.name
	enemy_health = mob.health
	enemy_max_health = mob.max_health

	print("║                  /\\                      ║")
	print("║                 (oo)                     ║")
	print("║                 /||\\                     ║")
	print("║                                          ║")
	print(f"║ {enemy_name:<40} ║")

	print(
		f"║ HP  [{stat_bar(enemy_health, enemy_max_health)}] "
		f"{enemy_health:>3.0f}/{enemy_max_health:<3.0f}       ║"
	)

	print("║                                          ║")
	print("╠══════════════════════════════════════════╣")
	
def draw_combat_ui():
	
	print("║[1]Attack [2] Defend [3]Special [4]Potion ║")
	print("╚══════════════════════════════════════════╝")

def draw_combat_open_ui():
	
	print("║ [1]Fight [2] Flee [3]Flank               ║")
	print("╚══════════════════════════════════════════╝")
	
def compile_combat_opener_ui(player, world, ui_state, mob):
	draw_base_ui(player, world, ui_state)
	draw_base_combat_ui(player, mob, ui_state)
	draw_combat_open_ui()
		
def compile_combat_ui(player, world, ui_state, mob):
	draw_base_ui(player, world, ui_state)
	draw_base_combat_ui(player, mob, ui_state)
	draw_combat_ui()
	

	
	

