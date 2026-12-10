"""The collection's register: one row per item. The model and textures of an item are in items/<key>.py."""
import os

SERIES = {1: "Garage Essentials", 2: "Professional Racer", 3: "Pit Crew", 4: "Championship", 5: "Street Racing", 6: "Luxury Garage", 7: "CCR Limited Edition"}
RARITY = ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Limited Edition"]

# key, number, folder name, series, rarity, category
ITEMS = [
    # Collection 1 (Collection_1/)
    ("fuelcan", 1, "Race_Fuel_Can", 1, "Common", "Garage"),
    ("oildrum", 2, "Shop_Oil_Drum", 1, "Common", "Garage"),
    ("slickstack", 3, "Race_Slick_Stack", 3, "Uncommon", "Vehicle"),
    ("floorjack", 4, "Low_Rider_Floor_Jack", 3, "Uncommon", "Garage"),
    ("toolchest", 5, "Pro_Rolling_Tool_Chest", 1, "Rare", "Garage"),
    ("racehelmet", 6, "Race_Helmet_Display", 2, "Rare", "Racing Equipment"),
    ("neonsign", 7, "Midnight_Garage_Neon_Sign", 5, "Epic", "Garage"),
    ("v8engine", 8, "Blown_V8_Show_Engine", 6, "Epic", "Vehicle"),
    ("championcup", 9, "Grand_Champion_Cup", 4, "Legendary", "Trophies & Achievements"),
    ("founderscar", 10, "Founders_Race_Car_Display", 7, "Limited Edition", "Vehicle"),
    # Collection 2 (Collection_2/)
    ("revclock", 11, "Rev_Counter_Wall_Clock", 1, "Common", "Garage"),
    ("sixpack", 12, "Nitro_Energy_Six_Pack", 5, "Common", "Racer Lifestyle"),
    ("lapboard", 13, "Pit_Wall_Lap_Board", 3, "Uncommon", "Pit Crew Equipment"),
    ("bobblehead", 14, "Racer_Bobblehead", 2, "Uncommon", "Fun & Unusual"),
    ("racewheel", 15, "Formula_Steering_Wheel", 2, "Rare", "Vehicle"),
    ("podium", 16, "Podium_Medal_Display", 4, "Rare", "Trophies & Achievements"),
    ("gtwing", 17, "Carbon_GT_Wing_Wall_Display", 5, "Epic", "Vehicle"),
    ("arcade", 18, "Turbo_Racer_Arcade_Cabinet", 6, "Epic", "Fun & Unusual"),
    ("turbo", 19, "Molten_Turbo_Showpiece", 6, "Legendary", "Vehicle"),
    ("snowglobe", 20, "Winter_Rally_Snow_Globe", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 3 (Collection_3/)
    ("creeper", 21, "Mechanic_Creeper", 1, "Common", "Garage"),
    ("boombox", 22, "Street_Racer_Boombox", 5, "Common", "Racer Lifestyle"),
    ("headset", 23, "Pit_Crew_Headset_Stand", 3, "Uncommon", "Pit Crew Equipment"),
    ("pegboard", 24, "Garage_Pegboard_Tool_Wall", 1, "Uncommon", "Garage"),
    ("racesuit", 25, "Race_Suit_Display", 2, "Rare", "Racing Equipment"),
    ("laurel", 26, "Victory_Laurel_Wreath", 4, "Rare", "Trophies & Achievements"),
    ("lighttree", 27, "Drag_Start_Light_Tree", 5, "Epic", "Racing Equipment"),
    ("fuelpump", 28, "Vintage_Fuel_Pump", 6, "Epic", "Garage"),
    ("trophycase", 29, "Hall_Of_Fame_Trophy_Cabinet", 4, "Legendary", "Trophies & Achievements"),
    ("tirewreath", 30, "Holiday_Tire_Wreath", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 4 (Collection_4/): the one-off Cross Country Racers trophy and its big ceremony version first, then ten Gear Garage pieces
    ("xcrtrophy", 31, "Cross_Country_Racers_Trophy", 4, "Limited Edition", "Trophies & Achievements"),
    ("xcrceremony", 32, "Cross_Country_Racers_Ceremony_Trophy", 4, "Limited Edition", "Trophies & Achievements"),
    ("xcrwinner", 32, "Cross_Country_Racers_Winners_Trophy", 4, "Limited Edition", "Trophies & Achievements"),   # the individual (per-winner) size of CCR-032: CCR-032W
    ("shopstool", 33, "Rolling_Shop_Stool", 1, "Common", "Garage"),
    ("pitcooler", 34, "Pit_Lane_Cooler", 3, "Common", "Pit Crew Equipment"),
    ("compressor", 35, "Garage_Air_Compressor", 1, "Uncommon", "Garage"),
    ("extinguisher", 36, "Pit_Fire_Extinguisher_Station", 3, "Uncommon", "Pit Crew Equipment"),
    ("bucketseat", 37, "Racing_Bucket_Seat_Display", 2, "Rare", "Racing Equipment"),
    ("cardoor", 38, "Signed_Race_Car_Door", 4, "Rare", "Vehicle"),
    ("coilamp", 39, "Coilover_Floor_Lamp", 6, "Epic", "Fun & Unusual"),
    ("nitrousrack", 40, "Nitrous_Bottle_Rack", 5, "Epic", "Vehicle"),
    ("grille", 41, "Hot_Rod_Grille_Wall_Display", 6, "Legendary", "Vehicle"),
    ("newyear", 42, "New_Year_2027_Countdown_Sign", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 5 (Collection_5/)
    ("pitcones", 43, "Pit_Lane_Cone_Stack", 3, "Common", "Pit Crew Equipment"),
    ("oilshelf", 44, "Motor_Oil_Wall_Shelf", 1, "Common", "Garage"),
    ("wheelgun", 45, "Pit_Wheel_Gun_Station", 3, "Uncommon", "Pit Crew Equipment"),
    ("flagstand", 46, "Checkered_Flag_Stand", 2, "Uncommon", "Racing Equipment"),
    ("tiretable", 47, "Race_Tire_Coffee_Table", 6, "Rare", "Garage"),
    ("timingstand", 48, "Pit_Timing_Monitor_Stand", 2, "Rare", "Racing Equipment"),
    ("vending", 49, "Nitro_Energy_Vending_Machine", 5, "Epic", "Racer Lifestyle"),
    ("rimdisplay", 50, "Chrome_Spinner_Rim_Display", 6, "Epic", "Vehicle"),
    ("goldpiston", 51, "Golden_Piston_Monument", 4, "Legendary", "Trophies & Achievements"),
    ("raceheart", 52, "Valentines_2027_Racing_Heart", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 6 (Collection_6/)
    ("worklight", 53, "Tripod_LED_Work_Light", 1, "Common", "Garage"),
    ("pitpasses", 54, "Pit_Pass_Wall_Board", 3, "Common", "Pit Crew Equipment"),
    ("enginehoist", 55, "Engine_Hoist_Crane", 1, "Uncommon", "Garage"),
    ("partscrate", 56, "Parts_Shipping_Crate", 3, "Uncommon", "Vehicle"),
    ("exhaustart", 57, "Titanium_Exhaust_Wall_Art", 6, "Rare", "Vehicle"),
    ("directorchair", 58, "Pit_Wall_Director_Chair", 2, "Rare", "Racing Equipment"),
    ("shifter", 59, "Giant_Gear_Shifter_Sculpture", 5, "Epic", "Fun & Unusual"),
    ("trunksofa", 60, "Muscle_Car_Tail_Sofa", 6, "Epic", "Garage"),
    ("victoryarch", 61, "Victory_Lane_Arch", 4, "Legendary", "Trophies & Achievements"),
    ("luckyshoe", 62, "Lucky_Lap_Horseshoe_2027", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 7 (Collection_7/)
    ("pitspeed", 63, "Pit_Lane_Speed_Limit_Sign", 3, "Common", "Pit Crew Equipment"),
    ("platewall", 64, "Street_Plate_Wall_Collection", 5, "Common", "Vehicle"),
    ("workbench", 65, "Mechanic_Workbench", 1, "Uncommon", "Garage"),
    ("lockers", 66, "Pit_Crew_Locker_Bank", 3, "Uncommon", "Pit Crew Equipment"),
    ("sparkplug", 67, "Spark_Plug_Floor_Lamp", 5, "Rare", "Fun & Unusual"),
    ("gokart", 68, "Mini_Go_Kart", 2, "Rare", "Vehicle"),
    ("jukebox", 69, "Neon_Pit_Jukebox", 6, "Epic", "Racer Lifestyle"),
    ("carbed", 70, "Race_Car_Bed", 6, "Epic", "Fun & Unusual"),
    ("goldwrench", 71, "Golden_Wrench_Award", 4, "Legendary", "Trophies & Achievements"),
    ("easteregg", 72, "Easter_2027_Racing_Egg", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 8 (Collection_8/)
    ("lollipop", 73, "Pit_Lollipop_Sign_Stand", 3, "Common", "Pit Crew Equipment"),
    ("tireswing", 74, "Racing_Tire_Swing", 1, "Common", "Fun & Unusual"),
    ("partscart", 75, "Rolling_Parts_Cart", 1, "Uncommon", "Garage"),
    ("umbrella", 76, "Pit_Wall_Umbrella", 3, "Uncommon", "Pit Crew Equipment"),
    ("champagne", 77, "Winners_Champagne_Bucket", 4, "Rare", "Trophies & Achievements"),
    ("simrig", 78, "Sim_Racing_Rig", 5, "Rare", "Racer Lifestyle"),
    ("smoker", 79, "Fuel_Tank_BBQ_Smoker", 6, "Epic", "Racer Lifestyle"),
    ("streamliner", 80, "Land_Speed_Streamliner", 2, "Epic", "Vehicle"),
    ("champbelt", 81, "Championship_Belt_Case", 4, "Legendary", "Trophies & Achievements"),
    ("surfboard", 82, "Summer_2027_Racing_Surfboard", 7, "Limited Edition", "Fun & Unusual"),
    # Collection 9 (Collection_9/)
    ("beanbag", 83, "Checkered_Bean_Bag", 5, "Common", "Racer Lifestyle"),
    ("shopfan", 84, "Shop_Floor_Fan", 1, "Common", "Garage"),
    ("carlift", 85, "Two_Post_Car_Lift", 1, "Uncommon", "Garage"),
    ("waterstation", 86, "Pit_Crew_Water_Station", 3, "Uncommon", "Pit Crew Equipment"),
    ("wingbench", 87, "Rear_Wing_Bench", 6, "Rare", "Fun & Unusual"),
    ("hauler", 88, "Race_Team_Hauler_Model", 2, "Rare", "Vehicle"),
    ("djbooth", 89, "Pit_DJ_Booth", 5, "Epic", "Racer Lifestyle"),
    ("windtunnel", 90, "Wind_Tunnel_Display", 2, "Epic", "Racing Equipment"),
    ("crystalspeedo", 91, "Crystal_Speedometer_Trophy", 4, "Legendary", "Trophies & Achievements"),
    ("pumpkin", 92, "Halloween_2027_Pumpkin_Racer", 7, "Limited Edition", "Fun & Unusual"),
]
BY = {r[0]: r for r in ITEMS}
COLLECTIONS = {n: f"Collection_{n}" for n in range(1, 10)}
STARTS = [1, 11, 21, 31, 43, 53, 63, 73, 83]                                                 # first number of each collection (Collection 4 has the two trophies on top of its ten)
NAMEABLE = {"xcrtrophy", "xcrceremony", "xcrwinner"}                                                       # items with a name engraved per copy (run.py --name)                     # top folder of each release of ten


IDS = {"xcrwinner": "CCR-032W"}                                                              # shares number 32 with the ceremony trophy it comes from


def item_id(key):
    return IDS.get(key) or f"CCR-{BY[key][1]:03d}"


def collection(key):
    """Items come out ten at a time (1-10 Collection 1, 11-20 Collection 2, 21-30 Collection 3), but Collection 4 is 31-42: the one-off trophy, its ceremony version and ten more."""
    return sum(1 for s in STARTS if s <= BY[key][1])


def plaque_name():
    """The name to engrave, from run.py --name (the GEAR_NAME environment variable); empty for the plain copy."""
    return os.environ.get("GEAR_NAME", "").strip()


def safe(s):
    return "".join(ch if ch.isalnum() else "_" for ch in s).strip("_")


def folder(setdir, key):
    """Everything There needs for one item sits together, because the .preview file and the Submit panel look for the textures beside the model."""
    _, n, name, s, _, _ = BY[key]
    base = os.path.join(setdir, COLLECTIONS[collection(key)], f"S{s}_{SERIES[s].replace(' ', '_')}", f"{item_id(key)}_{name}")
    if key in NAMEABLE and plaque_name():                                      # each engraved name is its own item, in its own folder
        return os.path.join(base, "Named", safe(plaque_name()))
    return base


def pick(s):
    """all, c1 / c2 / c3 / c4 (one collection), or keys separated by commas."""
    if s == "all":
        return [r[0] for r in ITEMS]
    if s[:1] == "c" and s[1:].isdigit():
        return [r[0] for r in ITEMS if collection(r[0]) == int(s[1:])]
    return [k for k in s.split(",") if k in BY]
