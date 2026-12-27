def game_logo():
	WIDTH = 37
	INDENT = "    "

	sword_top = [
		"/\\",
		"/  \\",
		"/ /\\ \\",
		"/ /  \\ \\",
		"/_/ /\\ \\_\\",
		"||",
		"||"
	]

	sword_bottom = [
		"||",
		"____||____",
		"__/____||____\\__",
		"/______||______\\",
		"||",
		"||",
		"/\\",
		"\\/"
	]

	for line in sword_top:
		print(INDENT + line.center(WIDTH + 2))

	print(INDENT + "╔" + "═" * WIDTH + "╗")
	print(INDENT + "║" + "U N T I T L E D".center(WIDTH) + "║")
	print(INDENT + "╠" + "═" * 18 + "╪" + "═" * 18 + "╣")
	print(INDENT + "║" + "T E X T   R P G".center(WIDTH) + "║")
	print(INDENT + "╚" + "═" * 18 + "╪" + "═" * 18 + "╝")

	for line in sword_bottom:
		print(INDENT + line.center(WIDTH + 2))

	print(INDENT + "──────  by M44SYR  ──────".center(WIDTH + 2))
