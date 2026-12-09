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
]
BY = {r[0]: r for r in ITEMS}
COLLECTIONS = {1: "Collection_1", 2: "Collection_2", 3: "Collection_3", 4: "Collection_4"}
STARTS = [1, 11, 21, 31, 43]                                                   # first number of each collection (Collection 4 has the two trophies on top of its ten)
NAMEABLE = {"xcrtrophy", "xcrceremony"}                                                       # items with a name engraved per copy (run.py --name)                     # top folder of each release of ten


def item_id(key):
    return f"CCR-{BY[key][1]:03d}"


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
