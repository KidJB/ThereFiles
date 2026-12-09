"""The collection's register: one row per item. The model and textures of an item are in items/<key>.py."""
import os

SERIES = {1: "Garage Essentials", 2: "Professional Racer", 3: "Pit Crew", 4: "Championship", 5: "Street Racing", 6: "Luxury Garage", 7: "CCR Limited Edition"}
RARITY = ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Limited Edition"]

# key, number, folder name, series, rarity, category
ITEMS = [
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
]
BY = {r[0]: r for r in ITEMS}


def item_id(key):
    return f"CCR-{BY[key][1]:03d}"


def folder(setdir, key):
    """Everything There needs for one item sits together, because the .preview file and the Submit panel look for the textures beside the model."""
    _, n, name, s, _, _ = BY[key]
    return os.path.join(setdir, "Collections", f"S{s}_{SERIES[s].replace(' ', '_')}", f"{item_id(key)}_{name}")


def pick(s):
    return [r[0] for r in ITEMS] if s == "all" else [k for k in s.split(",") if k in BY]
