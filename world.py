#world dicts

#grid tiles and their corresponding adjacent tiles for movement

world_1 = {
	"gt_1": {
		"name": "Frostwatch Ridge",
		"N": None,
		"S": "gt_6",
		"E": "gt_2",
		"W": None,
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_2": {
		"name": "Whispering Pines",
		"N": None,
		"S": "gt_7",
		"E": "gt_3",
		"W": "gt_1",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_3": {
		"name": "Morra Fen",
		"N": None,
		"S": "gt_8",
		"E": "gt_4",
		"W": "gt_2",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_4": {
		"name": "Moonfall Heights",
		"N": None,
		"S": "gt_9",
		"E": "gt_5",
		"W": "gt_3",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_5": {
		"name": "Stormglass Cliffs",
		"N": None,
		"S": "gt_10",
		"E": None,
		"W": "gt_4",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_6": {
		"name": "Ravenwood",
		"N": "gt_1",
		"S": "gt_11",
		"E": "gt_7",
		"W": None,
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_7": {
		"name": "Kings March",
		"N": "gt_2",
		"S": "gt_12",
		"E": "gt_8",
		"W": "gt_6",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_8": {
		"name": "Ashen Hollow",
		"N": "gt_3",
		"S": "gt_13",
		"E": "gt_9",
		"W": "gt_7",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_9": {
		"name": "Velmara Crossing",
		"N": "gt_4",
		"S": "gt_14",
		"E": "gt_10",
		"W": "gt_8",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_10": {
		"name": "Darkspan's Gullet",
		"N": "gt_5",
		"S": "gt_15",
		"E": None,
		"W": "gt_9",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_11": {
		"name": "Briar Vale",
		"N": "gt_6",
		"S": "gt_16",
		"E": "gt_12",
		"W": None,
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_12": {
		"name": "Elderwood Crossing",
		"N": "gt_7",
		"S": "gt_17",
		"E": "gt_13",
		"W": "gt_11",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_13": {
		"name": "Wyrmcrest",
		"N": "gt_8",
		"S": "gt_18",
		"E": "gt_14",
		"W": "gt_12",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_14": {
		"name": "The Sunken Fields",
		"N": "gt_9",
		"S": "gt_19",
		"E": "gt_15",
		"W": "gt_13",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_15": {
		"name": "Blackthorn Reach",
		"N": "gt_10",
		"S": "gt_20",
		"E": None,
		"W": "gt_14",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_16": {
		"name": "Mournwater Marsh",
		"N": "gt_11",
		"S": "gt_21",
		"E": "gt_17",
		"W": None,
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_17": {
		"name": "Hearthmere",
		"N": "gt_12",
		"S": "gt_22",
		"E": "gt_18",
		"W": "gt_16",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_18": {
		"name": "The Shattered Downs",
		"N": "gt_13",
		"S": "gt_23",
		"E": "gt_19",
		"W": "gt_17",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_19": {
		"name": "Redleaf Grove",
		"N": "gt_14",
		"S": "gt_24",
		"E": "gt_20",
		"W": "gt_18",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_20": {
		"name": "Wyrmstone Hills",
		"N": "gt_15",
		"S": "gt_25",
		"E": None,
		"W": "gt_19",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_21": {
		"name": "The Drowned Fen",
		"N": "gt_16",
		"S": None,
		"E": "gt_22",
		"W": None,
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_22": {
		"name": "Mistveil Woods",
		"N": "gt_17",
		"S": None,
		"E": "gt_23",
		"W": "gt_21",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_23": {
		"name": "Grimharbour",
		"N": "gt_18",
		"S": None,
		"E": "gt_24",
		"W": "gt_22",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_24": {
		"name": "Embermoor",
		"N": "gt_19",
		"S": None,
		"E": "gt_25",
		"W": "gt_23",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		},
		
	"gt_25": {
		"name": "The Ashen Coast",
		"N": "gt_20",
		"S": None,
		"E": None,
		"W": "gt_24",
		"mob": None,
		"is_safe": True,
		"treasure": None,
		"searched": False,
		"visited": False
		}
	}
