from copy import deepcopy
from BaseClasses import MultiWorld, Region, Entrance, LocationProgressType, ItemClassification
from .items import item_table, item_groups
from .rock_tunnel import randomize_rock_tunnel
from . import logic
from . import poke_data

map_ids = {
    "Pallet Town": 0x00,
    "Viridian City": 0x01,
    "Pewter City": 0x02,
    "Cerulean City": 0x03,
    "Lavender Town": 0x04,
    "Vermilion City": 0x05,
    "Celadon City": 0x06,
    "Fuchsia City": 0x07,
    "Cinnabar Island": 0x08,
    "Indigo Plateau": 0x09,
    "Saffron City": 0x0A,
    # "Unused Map 0B": 0x0B,
    "Route 1": 0x0C,
    "Route 2": 0x0D,
    "Route 3": 0x0E,
    "Route 4": 0x0F,
    "Route 5": 0x10,
    "Route 6": 0x11,
    "Route 7": 0x12,
    "Route 8": 0x13,
    "Route 9": 0x14,
    "Route 10": 0x15,
    "Route 11": 0x16,
    "Route 12": 0x17,
    "Route 13": 0x18,
    "Route 14": 0x19,
    "Route 15": 0x1A,
    "Route 16": 0x1B,
    "Route 17": 0x1C,
    "Route 18": 0x1D,
    "Route 19": 0x1E,
    "Route 20": 0x1F,
    "Route 21": 0x20,
    "Route 22": 0x21,
    "Route 23": 0x22,
    "Route 24": 0x23,
    "Route 25": 0x24,
    "Player's House 1F": 0x25,
    "Player's House 2F": 0x26,
    "Rival's House": 0x27,
    "Oak's Lab": 0x28,
    "Viridian Pokemon Center": 0x29,
    "Viridian Pokemart": 0x2A,
    "Viridian School House": 0x2B,
    "Viridian Nickname House": 0x2C,
    "Viridian Gym": 0x2D,
    "Diglett's Cave Route 2": 0x2E,
    "Viridian Forest North Gate": 0x2F,
    "Route 2 Trade House": 0x30,
    "Route 2 Gate": 0x31,
    "Viridian Forest South Gate": 0x32,
    "Viridian Forest": 0x33,
    "Pewter Museum 1F": 0x34,
    "Pewter Museum 2F": 0x35,
    "Pewter Gym": 0x36,
    "Pewter Nidoran House": 0x37,
    "Pewter Pokemart": 0x38,
    "Pewter Speech House": 0x39,
    "Pewter Pokemon Center": 0x3A,
    "Mt Moon 1F": 0x3B,
    "Mt Moon B1F": 0x3C,
    "Mt Moon B2F": 0x3D,
    "Cerulean Trashed House": 0x3E,
    "Cerulean Trade House": 0x3F, "Cerulean Melanie's House": 0x3F,
    "Cerulean Pokemon Center": 0x40,
    "Cerulean Gym": 0x41,
    "Cerulean Bicycle Shop": 0x42,
    "Cerulean Pokemart": 0x43,
    "Route 4 Pokemon Center": 0x44,
    # "Cerulean Trashed House Copy": 0x45,
    "Route 5 Gate": 0x46,
    "Underground Path Route 5": 0x47,
    "Daycare": 0x48,
    "Route 6 Gate": 0x49,
    "Underground Path Route 6": 0x4A,
    # "Underground Path Route 6 Copy": 0x4B,
    "Route 7 Gate": 0x4C,
    "Underground Path Route 7": 0x4D,
    # "Underground Path Route 7 Copy": 0x4E,
    "Route 8 Gate": 0x4F,
    "Underground Path Route 8": 0x50,
    "Rock Tunnel Pokemon Center": 0x51,
    "Rock Tunnel 1F": 0x52,
    "Power Plant": 0x53,
    "Route 11 Gate 1F": 0x54,
    "Diglett's Cave Route 11": 0x55,
    "Route 11 Gate 2F": 0x56,
    "Route 12 Gate 1F": 0x57,
    "Bill's House": 0x58,
    "Vermilion Pokemon Center": 0x59,
    "Vermilion Pokemon Fan Club": 0x5A,
    "Vermilion Pokemart": 0x5B,
    "Vermilion Gym": 0x5C,
    "Vermilion Pidgey House": 0x5D,
    "Vermilion Dock": 0x5E,
    "S.S. Anne 1F": 0x5F,
    "S.S. Anne 2F": 0x60,
    "S.S. Anne 3F": 0x61,
    "S.S. Anne B1F": 0x62,
    "S.S. Anne Bow": 0x63,
    "S.S. Anne Kitchen": 0x64,
    "S.S. Anne Captain's Room": 0x65,
    "S.S. Anne 1F Rooms": 0x66,
    "S.S. Anne 2F Rooms": 0x67,
    "S.S. Anne B1F Rooms": 0x68,
    # "Unused Map 69": 0x69,
    # "Unused Map 6A": 0x6A,
    # "Unused Map 6B": 0x6B,
    "Victory Road 1F": 0x6C,
    # "Unused Map 6D": 0x6D,
    # "Unused Map 6E": 0x6E,
    # "Unused Map 6F": 0x6F,
    # "Unused Map 70": 0x70,
    "Indigo Plateau Lance's Room": 0x71,
    # "Unused Map 72": 0x72,
    # "Unused Map 73": 0x73,
    # "Unused Map 74": 0x74,
    # "Unused Map 75": 0x75,
    "Indigo Plateau Hall of Fame": 0x76,
    "Underground Path North South": 0x77,
    "Indigo Plateau Champion's Room": 0x78,
    "Underground Path West East": 0x79,
    "Celadon Department Store 1F": 0x7A,
    "Celadon Department Store 2F": 0x7B,
    "Celadon Department Store 3F": 0x7C,
    "Celadon Department Store 4F": 0x7D,
    "Celadon Department Store Roof": 0x7E,
    "Celadon Department Store Elevator": 0x7F,
    "Celadon Mansion 1F": 0x80,
    "Celadon Mansion 2F": 0x81,
    "Celadon Mansion 3F": 0x82,
    "Celadon Mansion Roof": 0x83,
    "Celadon Mansion Roof House": 0x84,
    "Celadon Pokemon Center": 0x85,
    "Celadon Gym": 0x86,
    "Celadon Game Corner": 0x87,
    "Celadon Department Store 5F": 0x88,
    "Celadon Prize Corner": 0x89,
    "Celadon Diner": 0x8A,
    "Celadon Chief House": 0x8B,
    "Celadon Hotel": 0x8C,
    "Lavender Pokemon Center": 0x8D,
    "Pokemon Tower 1F": 0x8E,
    "Pokemon Tower 2F": 0x8F,
    "Pokemon Tower 3F": 0x90,
    "Pokemon Tower 4F": 0x91,
    "Pokemon Tower 5F": 0x92,
    "Pokemon Tower 6F": 0x93,
    "Pokemon Tower 7F": 0x94,
    "Lavender Mr. Fuji's House": 0x95,
    "Lavender Pokemart": 0x96,
    "Lavender Cubone House": 0x97,
    "Fuchsia Pokemart": 0x98,
    "Fuchsia Bill's Grandpa's House": 0x99,
    "Fuchsia Pokemon Center": 0x9A,
    "Fuchsia Warden's House": 0x9B,
    "Safari Zone Gate": 0x9C,
    "Fuchsia Gym": 0x9D,
    "Fuchsia Meeting Room": 0x9E,
    "Seafoam Islands B1F": 0x9F,
    "Seafoam Islands B2F": 0xA0,
    "Seafoam Islands B3F": 0xA1,
    "Seafoam Islands B4F": 0xA2,
    "Vermilion Old Rod House": 0xA3,
    "Fuchsia Good Rod House": 0xA4,
    "Pokemon Mansion 1F": 0xA5,
    "Cinnabar Gym": 0xA6,
    "Cinnabar Lab": 0xA7,
    "Cinnabar Lab Trade Room": 0xA8,
    "Cinnabar Lab R&D Room": 0xA9,
    "Cinnabar Lab Fossil Room": 0xAA,
    "Cinnabar Pokemon Center": 0xAB,
    "Cinnabar Pokemart": 0xAC,
    # "Cinnabar Pokemart Copy": 0xAD,
    "Indigo Plateau Lobby": 0xAE,
    "Saffron Copycat's House 1F": 0xAF,
    "Saffron Copycat's House 2F": 0xB0,
    "Saffron Fighting Dojo": 0xB1,
    "Saffron Gym": 0xB2,
    "Saffron Pidgey House": 0xB3,
    "Saffron Pokemart": 0xB4,
    "Silph Co 1F": 0xB5,
    "Saffron Pokemon Center": 0xB6,
    "Saffron Mr. Psychic's House": 0xB7,
    "Route 15 Gate 1F": 0xB8,
    "Route 15 Gate 2F": 0xB9,
    "Route 16 Gate 1F": 0xBA,
    "Route 16 Gate 2F": 0xBB,
    "Route 16 Fly House": 0xBC,
    "Route 12 Super Rod House": 0xBD,
    "Route 18 Gate 1F": 0xBE,
    "Route 18 Gate 2F": 0xBF,
    "Seafoam Islands 1F": 0xC0,
    "Route 22 Gate": 0xC1,
    "Victory Road 2F": 0xC2,
    "Route 12 Gate 2F": 0xC3,
    "Vermilion Trade House": 0xC4,
    "Diglett's Cave": 0xC5,
    "Victory Road 3F": 0xC6,
    "Rocket Hideout B1F": 0xC7,
    "Rocket Hideout B2F": 0xC8,
    "Rocket Hideout B3F": 0xC9,
    "Rocket Hideout B4F": 0xCA,
    "Rocket Hideout Elevator": 0xCB,
    # "Unused Map Cc": 0xCC,
    # "Unused Map Cd": 0xCD,
    # "Unused Map Ce": 0xCE,
    "Silph Co 2F": 0xCF,
    "Silph Co 3F": 0xD0,
    "Silph Co 4F": 0xD1,
    "Silph Co 5F": 0xD2,
    "Silph Co 6F": 0xD3,
    "Silph Co 7F": 0xD4,
    "Silph Co 8F": 0xD5,
    "Pokemon Mansion 2F": 0xD6,
    "Pokemon Mansion 3F": 0xD7,
    "Pokemon Mansion B1F": 0xD8,
    "Safari Zone East": 0xD9,
    "Safari Zone North": 0xDA,
    "Safari Zone West": 0xDB,
    "Safari Zone Center": 0xDC,
    "Safari Zone Center Rest House": 0xDD,
    "Safari Zone Secret House": 0xDE,
    "Safari Zone West Rest House": 0xDF,
    "Safari Zone East Rest House": 0xE0,
    "Safari Zone North Rest House": 0xE1,
    "Cerulean Cave 2F": 0xE2,
    "Cerulean Cave B1F": 0xE3,
    "Cerulean Cave 1F": 0xE4,
    "Lavender Name Rater's House": 0xE5,
    "Cerulean Badge House": 0xE6,
    # "Unused Map E7": 0xE7,
    "Rock Tunnel B1F": 0xE8,
    "Silph Co 9F": 0xE9,
    "Silph Co 10F": 0xEA,
    "Silph Co 11F": 0xEB,
    "Silph Co Elevator": 0xEC,
    # "Unused Map Ed": 0xED,
    # "Unused Map Ee": 0xEE,
    "Trade Center": 0xEF,
    "Colosseum": 0xF0,
    # "Unused Map F1": 0xF1,
    # "Unused Map F2": 0xF2,
    # "Unused Map F3": 0xF3,
    # "Unused Map F4": 0xF4,
    "Indigo Plateau Lorelei's Room": 0xF5,
    "Indigo Plateau Bruno's Room": 0xF6,
    "Indigo Plateau Agatha's Room": 0xF7,
    "Summer Beach House": 0xF8,
}

town_map_coords = {
    "Route 2-SW": ("Viridian Forest South Gate to Route 2-SW", 2, 4, (3,), "Viridian Forest", 4), #ViridianForestName
    "Route 2-NE": ("Diglett's Cave Route 2 to Route 2-NE", 3, 4, (48,), "Diglett's Cave", 5), #DiglettsCaveName
    "Route 4-W": ("Mt Moon 1F to Route 4-W", 6, 2, (5,), "Mt Moon 1F", 8), #MountMoonName
    "Cerulean City-Cave": ("Cerulean Cave 1F-SE to Cerulean City-Cave", 9, 1, (54,), "Cerulean Cave 1F", 11), #CeruleanCaveName
    "Vermilion City-Dock": ("Vermilion Dock to Vermilion City-Dock", 9, 10, (19,), "S.S. Anne 1F", 17), #SSAnneName
    "Route 10-N": ("Rock Tunnel 1F-NE 1 to Route 10-N", 14, 3, (13, 57), "Rock Tunnel Pokemon Center", 19), #RockTunnelName
    "Lavender Town": ("Pokemon Tower 1F to Lavender Town", 15, 5, (27,), "Pokemon Tower 2F", 22), #PokemonTowerName
    "Celadon Game Corner-Hidden Stairs": ("Rocket Hideout B1F to Celadon Game Corner-Hidden Stairs", 7, 5, (50,), "Rocket Hideout B1F", 26), #RocketHQName
    "Saffron City-Silph": ("Silph Co 1F to Saffron City-Silph", 10, 5, (51, 58), "Silph Co 2F", 28), #SilphCoName
    "Route 20-IE": ("Seafoam Islands 1F to Route 20-IE", 5, 15, (32,), "Seafoam Islands B1F", 40), #SeafoamIslandsName
    "Cinnabar Island-M": ("Pokemon Mansion 1F to Cinnabar Island-M", 2, 15, (35, 52), "Pokemon Mansion 1F", 43), #PokemonMansionName
    "Route 23-C": ("Victory Road 1F-S to Route 23-C", 0, 4, (20, 45, 49), "Victory Road 1F", 47), #VictoryRoadName
    "Route 10-P": ("Power Plant to Route 10-P", 15, 4, (14,), "Power Plant", 49), #PowerPlantName
}



silph_co_warps = [
    'Silph Co 4F to Silph Co 10F-SE', 'Silph Co 4F to Silph Co 10F', 'Silph Co 4F-N to Silph Co 6F',
    'Silph Co 4F-N to Silph Co 10F-SE', 'Silph Co 5F to Silph Co 7F-SE', 'Silph Co 5F to Silph Co 9F',
    'Silph Co 5F to Silph Co 3F', 'Silph Co 5F-SW to Silph Co 3F', 'Silph Co 6F to Silph Co 4F-N',
    'Silph Co 6F to Silph Co 2F-SW', 'Silph Co 7F-NW to Silph Co 3F-C', 'Silph Co 7F-NW to Silph Co 11F-W',
    'Silph Co 7F-SE to Silph Co 5F', 'Silph Co 8F to Silph Co 2F S', 'Silph Co 8F to Silph Co 2F N',
    'Silph Co 8F to Silph Co 8F-W', 'Silph Co 8F-W to Silph Co 8F', 'Silph Co 2F-NW to Silph Co 3F',
    'Silph Co 2F to Silph Co 8F N', 'Silph Co 2F to Silph Co 8F S', 'Silph Co 2F-SW to Silph Co 6F',
    'Silph Co 3F to Silph Co 3F N', 'Silph Co 3F to Silph Co 5F', 'Silph Co 3F to Silph Co 5F-SW',
    'Silph Co 3F to Silph Co 2F-NW', 'Silph Co 3F to Silph Co 3F S', 'Silph Co 3F-C to Silph Co 7F-NW',
    'Silph Co 3F-W to Silph Co 9F-NW', 'Silph Co 10F to Silph Co 4F', 'Silph Co 10F-SE to Silph Co 4F-N',
    'Silph Co 10F-SE to Silph Co 4F', 'Silph Co 9F to Silph Co 5F', 'Silph Co 9F-NW to Silph Co 3F-W',
    'Silph Co 11F-W to Silph Co 7F-NW'
]

saffron_gym_warps = [
    'Saffron Gym-NW to Saffron Gym-NE', 'Saffron Gym-NW to Saffron Gym-N', 'Saffron Gym-NW to Saffron Gym-C',
    'Saffron Gym-NW to Saffron Gym-W', 'Saffron Gym-W to Saffron Gym-E', 'Saffron Gym-W to Saffron Gym-N',
    'Saffron Gym-W to Saffron Gym-NW', 'Saffron Gym-W to Saffron Gym-SW', 'Saffron Gym-SW to Saffron Gym-NE',
    'Saffron Gym-SW to Saffron Gym-SE', 'Saffron Gym-SW to Saffron Gym-N', 'Saffron Gym-SW to Saffron Gym-W',
    'Saffron Gym-N to Saffron Gym-E', 'Saffron Gym-N to Saffron Gym-NW', 'Saffron Gym-N to Saffron Gym-W',
    'Saffron Gym-N to Saffron Gym-SW', 'Saffron Gym-C to Saffron Gym-NW', 'Saffron Gym-S to Saffron Gym-SE',
    'Saffron Gym-NE to Saffron Gym-E', 'Saffron Gym-NE to Saffron Gym-SE', 'Saffron Gym-NE to Saffron Gym-NW',
    'Saffron Gym-NE to Saffron Gym-SW', 'Saffron Gym-E to Saffron Gym-NE', 'Saffron Gym-E to Saffron Gym-SE',
    'Saffron Gym-E to Saffron Gym-N', 'Saffron Gym-E to Saffron Gym-W', 'Saffron Gym-SE to Saffron Gym-NE',
    'Saffron Gym-SE to Saffron Gym-E', 'Saffron Gym-SE to Saffron Gym-SW', 'Saffron Gym-SE to Saffron Gym-S'
]

silph_co_warp_tile_regions = tuple(sorted({warp_name.split(" to ", 1)[0] for warp_name in silph_co_warps}))
saffron_gym_warp_tile_regions = tuple(sorted({warp_name.split(" to ", 1)[0] for warp_name in saffron_gym_warps}))

entrance_only = [
    "Route 4-W to Mt Moon 1F", "Saffron City-G to Saffron Gym-S", "Saffron City-Copycat to Saffron Copycat's House 1F",
    "Saffron City-Pidgey to Saffron Pidgey House", "Celadon Game Corner-Hidden Stairs to Rocket Hideout B1F",
    "Cinnabar Island-M to Pokemon Mansion 1F", "Mt Moon B2F to Mt Moon B1F-W", "Silph Co 7F-NW to Silph Co 11F-W",
    "Viridian City-G to Viridian Gym", "Cerulean City-Cave to Cerulean Cave 1F-SE",
    "Cerulean City-T to Cerulean Trashed House",
    "Route 10-P to Power Plant", "S.S. Anne 2F to S.S. Anne Captain's Room", "Pewter City-M to Pewter Museum 1F-E",
    "Pokemon Mansion 1F-SE to Cinnabar Island-M", "Cinnabar Island-G to Cinnabar Gym",
    "Saffron City-Silph to Silph Co 1F",
]

pokemon_center_entrances = ['Viridian City to Viridian Pokemon Center', 'Celadon City to Celadon Pokemon Center',
                            'Route 4-W to Route 4 Pokemon Center', 'Route 10-N to Rock Tunnel Pokemon Center',
                            'Pewter City to Pewter Pokemon Center', 'Cerulean City to Cerulean Pokemon Center',
                            'Lavender Town to Lavender Pokemon Center', 'Vermilion City to Vermilion Pokemon Center',
                            'Saffron City to Saffron Pokemon Center', 'Fuchsia City to Fuchsia Pokemon Center',
                            'Cinnabar Island to Cinnabar Pokemon Center', 'Indigo Plateau to Indigo Plateau Lobby']
pokemon_centers = ['Celadon Pokemon Center to Celadon City', 'Viridian Pokemon Center to Viridian City',
                   'Pewter Pokemon Center to Pewter City', 'Cerulean Pokemon Center to Cerulean City',
                   'Vermilion Pokemon Center to Vermilion City', 'Fuchsia Pokemon Center to Fuchsia City',
                   'Cinnabar Pokemon Center to Cinnabar Island', 'Lavender Pokemon Center to Lavender Town',
                   'Saffron Pokemon Center to Saffron City', 'Route 4 Pokemon Center to Route 4-W',
                   'Rock Tunnel Pokemon Center to Route 10-N', 'Indigo Plateau Lobby to Indigo Plateau']

pokemart_entrances = ['Viridian City to Viridian Pokemart', 'Pewter City to Pewter Pokemart',
                      'Cerulean City to Cerulean Pokemart', 'Lavender Town to Lavender Pokemart',
                      'Vermilion City to Vermilion Pokemart', 'Saffron City to Saffron Pokemart',
                      'Fuchsia City to Fuchsia Pokemart', 'Cinnabar Island to Cinnabar Pokemart']

pokemarts = ['Viridian Pokemart to Viridian City', 'Pewter Pokemart to Pewter City',
             'Cerulean Pokemart to Cerulean City', 'Lavender Pokemart to Lavender Town',
             'Vermilion Pokemart to Vermilion City', 'Saffron Pokemart to Saffron City',
             'Fuchsia Pokemart to Fuchsia City', 'Cinnabar Pokemart to Cinnabar Island']


safe_rooms = ["Rival's House to Pallet Town",
              'Vermilion Trade House to Vermilion City',
              'Viridian School House to Viridian City', 'Viridian Nickname House to Viridian City',
              'Pewter Nidoran House to Pewter City', 'Pewter Speech House to Pewter City',
              'Cerulean Trade House to Cerulean City', "Cerulean Melanie's House to Cerulean City",
              'Cerulean Bicycle Shop to Cerulean City',
              "Lavender Mr. Fuji's House to Lavender Town", 'Lavender Cubone House to Lavender Town',
              "Lavender Name Rater's House to Lavender Town", 'Vermilion Pidgey House to Vermilion City',
              'Saffron Pidgey House to Saffron City-Pidgey', "Saffron Mr. Psychic's House to Saffron City",
              'Route 2 Trade House to Route 2-NE', 'Route 16 Fly House to Route 16-NW', "Bill's House to Route 25",
              'Safari Zone Center Rest House to Safari Zone Center-S',
              'Safari Zone West Rest House to Safari Zone West', 'Safari Zone East Rest House to Safari Zone East',
              'Safari Zone North Rest House to Safari Zone North',
              'Celadon Prize Corner to Celadon City', 'Celadon Diner to Celadon City',
              'Celadon Chief House to Celadon City', 'Celadon Hotel to Celadon City',
              'Safari Zone Secret House to Safari Zone West-NW',
              'Vermilion Old Rod House to Vermilion City', 'Daycare to Route 5',
              'Route 12 Super Rod House to Route 12-S', 'Vermilion Pokemon Fan Club to Vermilion City',
              "Fuchsia Bill's Grandpa's House to Fuchsia City", "Fuchsia Warden's House to Fuchsia City",
              'Fuchsia Meeting Room to Fuchsia City', 'Summer Beach House to Route 19-N']

insanity_safe_rooms = [
    'Cinnabar Lab Trade Room to Cinnabar Lab',
    'Cinnabar Lab R&D Room to Cinnabar Lab', 'Cinnabar Lab Fossil Room to Cinnabar Lab',
    'Celadon Mansion Roof House to Celadon Mansion Roof-Back',
    "Saffron Copycat's House 2F to Saffron Copycat's House 1F",
    'Route 11 Gate 2F to Route 11 Gate 1F', 'Route 12 Gate 2F to Route 12 Gate 1F',
    'Route 15 Gate 2F to Route 15 Gate 1F', 'Route 16 Gate 2F to Route 16 Gate 1F-E',
    'Route 18 Gate 2F to Route 18 Gate 1F-E',
    'Celadon Department Store Roof to Celadon Department Store 5F',
    'Pewter Museum 2F to Pewter Museum 1F',
    'S.S. Anne Kitchen to S.S. Anne 1F', "S.S. Anne Captain's Room to S.S. Anne 2F",
    'S.S. Anne 1F Rooms-Police Room to S.S. Anne 1F',
    'S.S. Anne 1F Rooms-Wigglytuff Room to S.S. Anne 1F',
    'S.S. Anne 1F Rooms-Cherry Pie Room to S.S. Anne 1F',
    'S.S. Anne 2F Rooms-Snorlax Room to S.S. Anne 2F',
    'S.S. Anne 2F Rooms-Surf and Cut Room to S.S. Anne 2F',
    'S.S. Anne 2F Rooms-Safari Zone Room to S.S. Anne 2F',
    'S.S. Anne 2F Rooms-Seasickness Room to S.S. Anne 2F',
    'S.S. Anne B1F Rooms-Machoke Room to S.S. Anne B1F',
]


def pair(a, b):
    return (f"{a} to {b}", f"{b} to {a}")


safari_zone_connections = {
    pair("Safari Zone Center-S", "Safari Zone Gate-N"),
    pair("Safari Zone East", "Safari Zone North"),
    pair("Safari Zone East", "Safari Zone Center-S"),
    pair("Safari Zone North", "Safari Zone Center-NE"),
    pair("Safari Zone North", "Safari Zone West"),
    pair("Safari Zone North", "Safari Zone West-NW"),
    pair("Safari Zone West", "Safari Zone Center-NW"),
}

full_mandatory_connections = {
    pair("Player's House 1F", "Player's House 2F"),
    pair("Indigo Plateau Lorelei's Room", "Indigo Plateau Lobby-N"),
    pair("Indigo Plateau Bruno's Room", "Indigo Plateau Lorelei's Room"),
    pair("Indigo Plateau Bruno's Room", "Indigo Plateau Agatha's Room"),
    pair("Indigo Plateau Agatha's Room", "Indigo Plateau Lance's Room"),
    pair("Indigo Plateau Champion's Room", "Indigo Plateau Lance's Room"),
    pair("Indigo Plateau Hall of Fame", "Indigo Plateau Champion's Room")
}

simple_mandatory_connections = {
    pair("Fuchsia City", "Safari Zone Gate-S")

}

safari_zone_houses = ["Safari Zone Center-S to Safari Zone Center Rest House",
                      "Safari Zone West to Safari Zone West Rest House",
                      "Safari Zone West-NW to Safari Zone Secret House",
                      "Safari Zone East to Safari Zone East Rest House",
                      "Safari Zone North to Safari Zone North Rest House"]

safe_connecting_interior_dungeons = [
    ["Viridian Forest South Gate to Route 2-SW", "Viridian Forest North Gate to Route 2-NW"],
    ["Diglett's Cave Route 2 to Route 2-NE", "Diglett's Cave Route 11 to Route 11"],
    ["Mt Moon 1F to Route 4-W", "Mt Moon B1F-NE to Route 4-C"],
]

unsafe_connecting_interior_dungeons = [
    ["Seafoam Islands 1F to Route 20-IE", "Seafoam Islands 1F-SE to Route 20-IW"],
    ["Rock Tunnel 1F-NE 1 to Route 10-N", "Rock Tunnel 1F-S 1 to Route 10-S"],
    ["Victory Road 1F-S to Route 23-C", "Victory Road 2F-E to Route 23-N"],
]

multi_purpose_dungeons = [
    ["Pokemon Mansion 1F to Cinnabar Island-M", "Pokemon Mansion 1F-SE to Cinnabar Island-M"],
    ["Power Plant to Route 10-P", "Power Plant to Route 10-P Back Door"]
]

multi_purpose_dungeon_entrances = [
    'Cinnabar Island-M to Pokemon Mansion 1F',
    'Route 10-P to Power Plant'
]

connecting_interior_dungeon_entrances = [
    ['Route 2-SW to Viridian Forest South Gate', 'Route 2-NW to Viridian Forest North Gate'],
    ["Route 2-NE to Diglett's Cave Route 2", "Route 11 to Diglett's Cave Route 11"],
    ['Route 20-IE to Seafoam Islands 1F', 'Route 20-IW to Seafoam Islands 1F-SE'],
    ['Route 4-W to Mt Moon 1F', 'Route 4-C to Mt Moon B1F-NE'],
    ['Route 10-N to Rock Tunnel 1F-NE 1', 'Route 10-S to Rock Tunnel 1F-S 1'],
    ['Route 23-C to Victory Road 1F-S', 'Route 23-N to Victory Road 2F-E'],
]


connecting_interiors = [
    ["Underground Path Route 5 to Route 5", "Underground Path Route 6 to Route 6"],
    ["Underground Path Route 7 to Route 7", "Underground Path Route 8 to Route 8"],
    ["Celadon Department Store 1F to Celadon City W", "Celadon Department Store 1F to Celadon City E"],
    ["Route 2 Gate to Route 2-E", "Route 2 Gate to Route 2-SE"],
    ["Cerulean Badge House to Cerulean City-Badge House Backyard", "Cerulean Badge House to Cerulean City"],
    ["Cerulean Trashed House to Cerulean City-T", "Cerulean Trashed House to Cerulean City-Outskirts"],
    ["Fuchsia Good Rod House to Fuchsia City", "Fuchsia Good Rod House to Fuchsia City-Good Rod House Backyard"],
    ["Route 11 Gate 1F to Route 11-E", "Route 11 Gate 1F to Route 11-C"],
    ["Route 12 Gate 1F to Route 12-N", "Route 12 Gate 1F to Route 12-L"],
    ["Route 15 Gate 1F to Route 15", "Route 15 Gate 1F to Route 15-W"],
    ["Route 16 Gate 1F-N to Route 16-NE", "Route 16 Gate 1F-N to Route 16-NW"],
    ["Route 16 Gate 1F-W to Route 16-SW", "Route 16 Gate 1F-E to Route 16-C"],
    ["Route 18 Gate 1F-W to Route 18-W", "Route 18 Gate 1F-E to Route 18-E"],
    ["Route 5 Gate-N to Route 5", "Route 5 Gate-S to Route 5-S"],
    ["Route 6 Gate-S to Route 6", "Route 6 Gate-N to Route 6-N"],
    ["Route 7 Gate-W to Route 7", "Route 7 Gate-E to Route 7-E"],
    ["Route 8 Gate-E to Route 8", "Route 8 Gate-W to Route 8-W"],
    ["Route 22 Gate-S to Route 22", "Route 22 Gate-N to Route 23-S"],

]

connecting_interior_entrances = [
    ['Route 5 to Underground Path Route 5', 'Route 6 to Underground Path Route 6'],
    ['Route 7 to Underground Path Route 7', 'Route 8 to Underground Path Route 8'],
    ["Celadon City to Celadon Department Store 1F W", "Celadon City to Celadon Department Store 1F E"],
    ['Route 2-E to Route 2 Gate', 'Route 2-SE to Route 2 Gate'],
    ['Cerulean City-Badge House Backyard to Cerulean Badge House',
     'Cerulean City to Cerulean Badge House'],
    ['Cerulean City-Outskirts to Cerulean Trashed House',
     'Cerulean City-T to Cerulean Trashed House',],
    ['Fuchsia City-Good Rod House Backyard to Fuchsia Good Rod House', 'Fuchsia City to Fuchsia Good Rod House'],
    ['Route 11-C to Route 11 Gate 1F', 'Route 11-E to Route 11 Gate 1F'],
    ['Route 12-L to Route 12 Gate 1F', 'Route 12-N to Route 12 Gate 1F'],
    ['Route 15-W to Route 15 Gate 1F', 'Route 15 to Route 15 Gate 1F'],
    ['Route 16-NW to Route 16 Gate 1F-N', 'Route 16-NE to Route 16 Gate 1F-N'],
    ['Route 16-SW to Route 16 Gate 1F-W', 'Route 16-C to Route 16 Gate 1F-E'],
    ['Route 18-W to Route 18 Gate 1F-W', 'Route 18-E to Route 18 Gate 1F-E'],
    ['Route 5 to Route 5 Gate-N', 'Route 5-S to Route 5 Gate-S'],
    ['Route 6-N to Route 6 Gate-N', 'Route 6 to Route 6 Gate-S'],
    ['Route 7 to Route 7 Gate-W', 'Route 7-E to Route 7 Gate-E'],
    ['Route 8-W to Route 8 Gate-W', 'Route 8 to Route 8 Gate-E',],
    ['Route 23-S to Route 22 Gate-N', 'Route 22 to Route 22 Gate-S']
]

dungeons = [
    "Silph Co 1F to Saffron City-Silph",
    "Rocket Hideout B1F to Celadon Game Corner-Hidden Stairs",
    "Cerulean Cave 1F-SE to Cerulean City-Cave",
    "Vermilion Dock to Vermilion City-Dock",
    "Pokemon Tower 1F to Lavender Town"
]

dungeon_entrances = [
    'Saffron City-Silph to Silph Co 1F', 'Celadon Game Corner-Hidden Stairs to Rocket Hideout B1F',
    'Cerulean City-Cave to Cerulean Cave 1F-SE', 'Vermilion City-Dock to Vermilion Dock',
    'Lavender Town to Pokemon Tower 1F'
]

gyms = [
    "Pewter Gym to Pewter City", "Cerulean Gym to Cerulean City", "Vermilion Gym to Vermilion City-G",
    "Celadon Gym to Celadon City-G", "Fuchsia Gym to Fuchsia City", "Saffron Gym-S to Saffron City-G",
    "Cinnabar Gym to Cinnabar Island-G", "Viridian Gym to Viridian City-G"
]

gym_entrances = [
    'Pewter City to Pewter Gym', 'Cerulean City to Cerulean Gym', 'Vermilion City-G to Vermilion Gym',
    'Celadon City-G to Celadon Gym', 'Fuchsia City to Fuchsia Gym', 'Saffron City-G to Saffron Gym-S',
    'Cinnabar Island-G to Cinnabar Gym', 'Viridian City-G to Viridian Gym'
]

initial_doors = [
    "Viridian City to Viridian Pokemart",
    "Viridian City to Viridian Nickname House",
    "Viridian City to Viridian School House",
    "Route 22 to Route 22 Gate-S"
]

mansion_dead_ends = [
    "Pokemon Mansion 2F-E to Pokemon Mansion 3F-SE",
    "Pokemon Mansion 3F-SW to Pokemon Mansion 2F",
]

mansion_stair_destinations = [
    "Pokemon Mansion 2F to Pokemon Mansion 1F",
    "Pokemon Mansion 2F to Pokemon Mansion 3F-SW",
    "Pokemon Mansion 3F to Pokemon Mansion 2F",
    "Pokemon Mansion 1F to Pokemon Mansion 2F"
]

unreachable_outdoor_entrances = [
    "Fuchsia City-Good Rod House Backyard to Fuchsia Good Rod House",
    "Cerulean City-Badge House Backyard to Cerulean Badge House",
    # TODO: This doesn't need to be forced if fly location is Pokemon League?
    "Route 23-N to Victory Road 2F-E"
]

# Multi-region mapped groups are static connected components after door warps, wild encounter helper regions,
# fishing/menu utility regions, and fly shortcuts are removed. Regions not listed here are singleton groups.
mapped_indoor_region_groups = {
    "Celadon Department Store Elevator": (
        "Celadon Department Store Elevator",
        "Celadon Department Store Elevator-1F",
        "Celadon Department Store Elevator-2F",
        "Celadon Department Store Elevator-3F",
        "Celadon Department Store Elevator-4F",
        "Celadon Department Store Elevator-5F",
    ),
    "Celadon Game Corner": ("Celadon Game Corner", "Celadon Game Corner-Hidden Stairs"),
    "Cerulean Cave 1F": (
        "Cerulean Cave 1F-N",
        "Cerulean Cave 1F-NE",
        "Cerulean Cave 1F-SE",
        "Cerulean Cave 1F-SW",
        "Cerulean Cave 1F-Water",
    ),
    "Indigo Plateau Lobby": ("Indigo Plateau Lobby", "Indigo Plateau Lobby-N"),
    "Pokemon Mansion Exit": (
        "Pokemon Mansion 1F-SE",
        "Pokemon Mansion 2F",
        "Pokemon Mansion 3F",
        "Pokemon Mansion 3F-SE",
    ),
    "Pokemon Tower 6F": ("Pokemon Tower 6F", "Pokemon Tower 6F-S"),
    "Rock Tunnel 1F-NE": (
        "Rock Tunnel 1F-NE",
        "Rock Tunnel 1F-NE 1",
        "Rock Tunnel 1F-NE 2",
    ),
    "Rock Tunnel 1F-NW": (
        "Rock Tunnel 1F-NW",
        "Rock Tunnel 1F-NW 1",
        "Rock Tunnel 1F-NW 2",
    ),
    "Rock Tunnel 1F-S": (
        "Rock Tunnel 1F-S",
        "Rock Tunnel 1F-S 1",
        "Rock Tunnel 1F-S 2",
    ),
    "Rock Tunnel B1F-E": (
        "Rock Tunnel B1F-E",
        "Rock Tunnel B1F-E 1",
        "Rock Tunnel B1F-E 2",
    ),
    "Rock Tunnel B1F-W": (
        "Rock Tunnel B1F-W",
        "Rock Tunnel B1F-W 1",
        "Rock Tunnel B1F-W 2",
    ),
    "Rocket Hideout B1F": ("Rocket Hideout B1F", "Rocket Hideout B1F-SE"),
    "Rocket Hideout Elevator": (
        "Rocket Hideout Elevator",
        "Rocket Hideout Elevator-B1F",
        "Rocket Hideout Elevator-B2F",
        "Rocket Hideout Elevator-B4F",
    ),
    "Route 16 Gate 1F": ("Route 16 Gate 1F-E", "Route 16 Gate 1F-W"),
    "Route 18 Gate 1F": ("Route 18 Gate 1F-E", "Route 18 Gate 1F-W"),
    "Route 22 Gate": ("Route 22 Gate-N", "Route 22 Gate-S"),
    "Route 5 Gate": ("Route 5 Gate-N", "Route 5 Gate-S"),
    "Route 6 Gate": ("Route 6 Gate-N", "Route 6 Gate-S"),
    "Route 7 Gate": ("Route 7 Gate-E", "Route 7 Gate-W"),
    "Route 8 Gate": ("Route 8 Gate-E", "Route 8 Gate-W"),
    "Safari Zone Gate": ("Safari Zone Gate-N", "Safari Zone Gate-S"),
    "Saffron Gym": (
        "Saffron Gym-C",
        "Saffron Gym-E",
        "Saffron Gym-N",
        "Saffron Gym-NE",
        "Saffron Gym-NW",
        "Saffron Gym-S",
        "Saffron Gym-SE",
        "Saffron Gym-SW",
        "Saffron Gym-W",
    ),
    "Seafoam Islands 1F": (
        "Seafoam Islands 1F",
        "Seafoam Islands B1F",
        "Seafoam Islands B1F-NE",
        "Seafoam Islands B2F-NE",
        "Seafoam Islands B2F-NW",
        "Seafoam Islands B3F",
        "Seafoam Islands B3F-SE",
        "Seafoam Islands B4F",
        "Seafoam Islands B4F-W",
    ),
    "Silph Co 10F": ("Silph Co 10F", "Silph Co 10F-SE"),
    "Silph Co 11F-W": ("Silph Co 11F-C", "Silph Co 11F-W"),
    "Silph Co 2F": ("Silph Co 2F", "Silph Co 2F-NW", "Silph Co 2F-SW"),
    "Silph Co 3F": ("Silph Co 3F", "Silph Co 3F-C", "Silph Co 3F-W"),
    "Silph Co 4F": ("Silph Co 4F", "Silph Co 4F-N", "Silph Co 4F-W"),
    "Silph Co 5F": ("Silph Co 5F", "Silph Co 5F-NW", "Silph Co 5F-SW"),
    "Silph Co 6F": ("Silph Co 6F", "Silph Co 6F-SW"),
    "Silph Co 7F": ("Silph Co 7F", "Silph Co 7F-E", "Silph Co 7F-SE"),
    "Silph Co 8F": ("Silph Co 8F", "Silph Co 8F-W"),
    "Silph Co 9F": ("Silph Co 9F", "Silph Co 9F-NW", "Silph Co 9F-SW"),
    "Silph Co Elevator": (
        "Silph Co Elevator",
        "Silph Co Elevator-10F",
        "Silph Co Elevator-11F",
        "Silph Co Elevator-1F",
        "Silph Co Elevator-2F",
        "Silph Co Elevator-3F",
        "Silph Co Elevator-4F",
        "Silph Co Elevator-5F",
        "Silph Co Elevator-6F",
        "Silph Co Elevator-7F",
        "Silph Co Elevator-8F",
        "Silph Co Elevator-9F",
    ),
    "Victory Road 1F": ("Victory Road 1F", "Victory Road 1F-S"),
    "Victory Road 2F-3F": (
        "Victory Road 2F-C",
        "Victory Road 2F-NW",
        "Victory Road 2F-SE",
        "Victory Road 2F-W",
        "Victory Road 3F",
        "Victory Road 3F-S",
        "Victory Road 3F-SE",
    ),
}

mapped_outdoor_region_groups = {
    "Celadon City": ("Celadon City", "Celadon City-G", "Route 16-C", "Route 16-E", "Route 16-NE", "Route 7"),
    "Cerulean City": (
        "Cerulean City",
        "Cerulean City-Cave",
        "Cerulean City-Outskirts",
        "Cerulean City-T",
        "Cerulean City-Water",
        "Route 10-C",
        "Route 10-N",
        "Route 10-P",
        "Route 24",
        "Route 25",
        "Route 4-C",
        "Route 4-E",
        "Route 4-Lass",
        "Route 5",
        "Route 9",
    ),
    "Indigo Plateau": ("Indigo Plateau", "Route 23-N"),
    "Lavender Town": ("Lavender Town", "Route 10-S", "Route 12-L", "Route 8"),
    "Vermilion City": ("Route 11", "Route 11-C", "Route 6", "Vermilion City", "Vermilion City-Dock", "Vermilion City-G"),
    "Route 11-15": (
        "Route 11-E",
        "Route 12-N",
        "Route 12-S",
        "Route 12-W",
        "Route 13",
        "Route 13-E",
        "Route 14",
        "Route 15",
    ),
    "Route 17": ("Route 16-SW", "Route 17", "Route 18-W"),
    "Route 23": ("Route 23-C", "Route 23-S"),
    "Saffron City": (
        "Route 5-S",
        "Route 6-N",
        "Route 7-E",
        "Route 8-W",
        "Saffron City",
        "Saffron City-Copycat",
        "Saffron City-G",
        "Saffron City-Pidgey",
        "Saffron City-Silph",
    ),
    "Fuchsia City": (
        "Fuchsia City",
        "Route 15-W",
        "Route 18-E",
        "Route 19-N",
        "Route 19-S",
        "Route 20-E",
        "Route 20-IW",
    ),
    "Pallet Town": (
        "Cinnabar Island",
        "Cinnabar Island-G",
        "Cinnabar Island-M",
        "Pallet Town",
        "Route 1",
        "Route 2-SE",
        "Route 2-SW",
        "Route 20-IE",
        "Route 20-W",
        "Route 21",
        "Route 22",
        "Viridian City",
        "Viridian City-G",
        "Viridian City-N",
    ),
    "Pewter City": (
        "Pewter City",
        "Pewter City-E",
        "Pewter City-M",
        "Route 2-E",
        "Route 2-NE",
        "Route 2-NW",
        "Route 3",
        "Route 4-W",
    ),
}


def get_mapped_indoor_region_groups(world):
    region_groups = dict(mapped_indoor_region_groups)
    if world.options.warp_tile_shuffle != "mixed":
        region_groups["Saffron Gym"] = saffron_gym_warp_tile_regions
        region_groups["Silph Co Warp Tiles"] = silph_co_warp_tile_regions
    return region_groups


def create_region(multiworld: MultiWorld, player: int, name: str, locations_per_region=None, exits=None):
    ret = PokemonRBRegion(name, player, multiworld)
    for location in locations_per_region.get(name, []):
        location.parent_region = ret
        ret.locations.append(location)
        if multiworld.worlds[player].options.randomize_hidden_items == "exclude" and "Hidden" in location.name:
            location.progress_type = LocationProgressType.EXCLUDED
    if exits:
        for exit in exits:
            ret.exits.append(Entrance(player, exit, ret))
    locations_per_region[name] = []
    return ret


def outdoor_map(name):
    i = map_ids[name.split("-")[0]]
    if i <= 0x24 or 0xD9 <= i <= 0xDC:
        return True
    return False


def create_regions(world):
    multiworld = world.multiworld
    player = world.player
    locations_per_region = {}
    rock_tunnel_parties = []

    start_inventory = world.options.start_inventory.value.copy()
    if world.options.randomize_pokedex == "start_with":
        start_inventory["Pokedex"] = 1
        world.multiworld.push_precollected(world.create_item("Pokedex"))
    if world.options.exp_all == "start_with":
        start_inventory["Exp. All"] = 1
        world.multiworld.push_precollected(world.create_item("Exp. All"))

    world.item_pool = []
    combined_traps = (world.options.poison_trap_weight.value
                      + world.options.fire_trap_weight.value
                      + world.options.paralyze_trap_weight.value
                      + world.options.ice_trap_weight.value
                      + world.options.sleep_trap_weight.value)

    stones = ["Moon Stone", "Fire Stone", "Water Stone", "Thunder Stone", "Leaf Stone"]

    if world.ut:
        seed = world.rock_tunnel_seed
    else:
        seed = world.random.randint(0, 999999999999999999)
        world.rock_tunnel_seed = seed
    world.random.seed(seed)

    if world.options.randomize_rock_tunnel:
        (rock_tunnel_regions, world.rock_tunnel_1f_data,
         world.rock_tunnel_b1f_data) = randomize_rock_tunnel(world.random)

    for location in world.location_data:
        if location.inclusion(world, player):
            location_object = world.location(player, location.name, location.address, location.rom_address,
                                                location.type, location.level, location.level_address,
                                                location.address_offset, location.level_address_offset)
            location_object.game = world.game
            location_region = location.region
            if (location.region.startswith("Rock Tunnel") and "Wild" not in location.region
                    and "Trainer Parties" not in location.name and world.options.randomize_rock_tunnel):
                for region_name, randomized_region in rock_tunnel_regions.items():
                    if location.name in randomized_region["objects"]:
                        location_region = region_name
                        break
                else:
                    raise Exception(f"Failed to find location {location.name} in randomized Rock Tunnel layout.")
            locations_per_region.setdefault(location_region, [])
            locations_per_region[location_region].append(location_object)

            if location.type in ("Item", "Trainer Parties"):
                event = location.event

                if location.original_item is None:
                    item = world.create_filler()
                elif location.original_item == "Exp. All" and world.options.exp_all == "remove":
                    item = world.create_filler()
                elif location.original_item == "Pokedex":
                    if world.options.randomize_pokedex == "vanilla":
                        location_object.event = True
                        event = True
                    item = world.create_item("Pokedex")
                elif location.original_item == "Moon Stone" and world.options.stonesanity:
                    stone = stones.pop()
                    item = world.create_item(stone)
                elif location.original_item.startswith("TM"):
                    if world.options.randomize_tm_moves:
                        item = world.create_item(location.original_item.split(" ")[0])
                    else:
                        item = world.create_item(location.original_item)
                elif location.original_item == "Card Key" and world.options.split_card_key == "on":
                    item = world.create_item("Card Key 3F")
                elif "Card Key" in location.original_item and world.options.split_card_key == "progressive":
                    item = world.create_item("Progressive Card Key")
                else:
                    item = world.create_item(location.original_item)
                    if (item.classification == ItemClassification.filler and world.random.randint(1, 100)
                            <= world.options.trap_percentage.value and combined_traps != 0):
                        item = world.create_item(world.select_trap())

                if item.name in start_inventory and start_inventory[item.name] > 0 and \
                        location.original_item in item_groups["Unique"]:
                    start_inventory[item.name] -= 1
                    item = world.create_filler()

                if event:
                    location_object.place_locked_item(item)
                    if location.type == "Trainer Parties":
                        if "Rock Tunnel" in location.region and world.options.randomize_rock_tunnel:
                            rock_tunnel_parties += deepcopy(location.party_data)
                            location_object.party_data = []
                        else:
                            location_object.party_data = deepcopy(location.party_data)
                else:
                    world.item_pool.append(item)

    advancement_items = [item.name for item in world.item_pool if item.advancement] \
                        + [item.name for item in world.multiworld.precollected_items[world.player] if
                           item.advancement]
    world.total_key_items = len(
        # The stonesanity items are not checked for here and instead just always added as the `+ 4`
        # They will always exist, but if stonesanity is off, then only as events.
        # We don't want to just add 4 if stonesanity is off while still putting them in this list in case
        # the player puts stones in their start inventory, in which case they would be double-counted here.
        [item for item in ["Bicycle", "Silph Scope", "Item Finder", "Super Rod", "Good Rod",
                           "Old Rod", "Lift Key", "Card Key", "Town Map", "Coin Case", "S.S. Ticket",
                           "Secret Key", "Poke Flute", "Mansion Key", "Safari Pass", "Plant Key",
                           "Hideout Key", "Card Key 2F", "Card Key 3F", "Card Key 4F", "Card Key 5F",
                           "Card Key 6F", "Card Key 7F", "Card Key 8F", "Card Key 9F", "Card Key 10F",
                           "Card Key 11F", "Exp. All", "Moon Stone", "Oak's Parcel", "Helix Fossil", "Dome Fossil",
                           "Old Amber", "Tea", "Gold Teeth", "Bike Voucher"] if item in advancement_items]) + 4
    if "Progressive Card Key" in advancement_items:
        world.total_key_items += 10

    world.options.cerulean_cave_key_items_condition.total = \
        int((world.total_key_items / 100) * world.options.cerulean_cave_key_items_condition.value)

    world.options.elite_four_key_items_condition.total = \
        int((world.total_key_items / 100) * world.options.elite_four_key_items_condition.value)

    regions = [create_region(multiworld, player, region, locations_per_region) for region in world.warp_data]
    multiworld.regions += regions
    if __debug__:
        for region in locations_per_region:
            assert not locations_per_region[region], f"locations not assigned to region {region}"

    world.random.shuffle(world.item_pool)

    def acceptable_item(item):
        return ("Badge" not in item.name and "Trap" not in item.name and item.name != "Pokedex"
                and "Coins" not in item.name and "Progressive" not in item.name
                and ("Player's House 2F - Player's PC" not in world.options.exclude_locations or item.excludable)
                and ("Player's House 2F - Player's PC" in world.options.exclude_locations or
                     "Player's House 2F - Player's PC" not in world.options.priority_locations or item.advancement))
    for i, item in enumerate(world.item_pool):
        if acceptable_item(item) and (item.name not in world.options.non_local_items.value):
            multiworld.get_location("Player's House 2F - Player's PC", player).place_locked_item(world.item_pool.pop(i))
            break
    else:
        for i, item in enumerate(world.item_pool):
            if acceptable_item(item):
                multiworld.get_location("Player's House 2F - Player's PC",
                                        player).place_locked_item(world.item_pool.pop(i))
                break

    if world.options.randomize_rock_tunnel:
        for party in rock_tunnel_parties:
            for region_name, randomized_region in rock_tunnel_regions.items():
                if party["location_name"] in randomized_region["objects"]:
                    trainer_parties_object = world.multiworld.get_location(f"{region_name} - Trainer Parties",
                                                                           world.player)
                    trainer_parties_object.party_data.append(party)

    connect(multiworld, player, "Menu", "Pallet Town", one_way=True)
    connect(multiworld, player, "Menu", "Pokedex", one_way=True)
    connect(multiworld, player, "Menu", "Evolution", one_way=True)
    connect(multiworld, player, "Menu", "Fossil", lambda state: logic.fossil_checks(state,
        world.options.second_fossil_check_condition.value, player), one_way=True)
    connect(multiworld, player, "Pallet Town", "Route 1")
    connect(multiworld, player, "Route 1", "Viridian City")
    connect(multiworld, player, "Viridian City", "Route 22")
    connect(multiworld, player, "Route 22", "Route 22-F", lambda state: state.has("Defeat Viridian Gym Giovanni", player), one_way=True)
    connect(multiworld, player, "Route 2-SW", "Route 2-Grass", one_way=True)
    connect(multiworld, player, "Route 2-NW", "Route 2-Grass", one_way=True)
    connect(multiworld, player, "Route 22 Gate-S", "Route 22 Gate-N",
            lambda state: logic.has_badges(state, world.options.route_22_gate_condition.value, player))
    connect(multiworld, player, "Route 23-Grass", "Route 23-C", lambda state: logic.has_badges(state, world.options.victory_road_condition.value, player))
    connect(multiworld, player, "Route 23-Grass", "Route 23-S", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Viridian City-N", "Viridian City-G", lambda state:
                     logic.has_badges(state, world.options.viridian_gym_condition.value, player))
    connect(multiworld, player, "Route 2-SW", "Route 2-SE", lambda state: logic.can_cut(state, world, player))
    connect(multiworld, player, "Route 2-NW", "Route 2-NE", lambda state: logic.can_cut(state, world, player))
    connect(multiworld, player, "Route 2-E", "Route 2-NE", lambda state: logic.can_cut(state, world, player))
    connect(multiworld, player, "Route 2-SW", "Viridian City-N")
    connect(multiworld, player, "Route 2-NW", "Pewter City")
    connect(multiworld, player, "Pewter City", "Pewter City-E")
    connect(multiworld, player, "Pewter City-M", "Pewter City", one_way=True)
    connect(multiworld, player, "Pewter City", "Pewter City-M", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Pewter City-E", "Route 3", lambda state: logic.route3(state, world, player), one_way=True)
    connect(multiworld, player, "Route 3", "Pewter City-E", one_way=True)
    connect(multiworld, player, "Route 4-W", "Route 3")
    connect(multiworld, player, "Route 24", "Cerulean City-Water", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Cerulean City-Water", "Route 4-Lass", lambda state: logic.can_surf(state, world, player), one_way=True)
    connect(multiworld, player, "Mt Moon B2F", "Mt Moon B2F-Wild", one_way=True)
    connect(multiworld, player, "Mt Moon B2F-NE", "Mt Moon B2F-Wild", one_way=True)
    connect(multiworld, player, "Mt Moon B2F-C", "Mt Moon B2F-Wild", one_way=True)
    connect(multiworld, player, "Route 4-Lass", "Route 4-C", one_way=True)
    connect(multiworld, player, "Route 4-C", "Route 4-E", one_way=True)
    connect(multiworld, player, "Route 4-E", "Cerulean City")
    connect(multiworld, player, "Cerulean City", "Route 24")
    connect(multiworld, player, "Cerulean City", "Cerulean City-T", lambda state: state.has("Help Bill", player))
    connect(multiworld, player, "Cerulean City-Outskirts", "Cerulean City", one_way=True)
    connect(multiworld, player, "Cerulean City", "Cerulean City-Outskirts", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Cerulean City-Outskirts", "Route 9", lambda state: logic.can_cut(state, world, player))
    connect(multiworld, player, "Cerulean City-Outskirts", "Route 5")
    connect(multiworld, player, "Cerulean Cave B1F", "Cerulean Cave B1F-E",
            lambda state: logic.can_surf(state, world, player), one_way=True)
    connect(multiworld, player, "Route 24", "Route 25")
    connect(multiworld, player, "Route 9", "Route 10-N")
    connect(multiworld, player, "Route 10-N", "Route 10-C", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Route 10-C", "Route 10-P", lambda state: state.has("Plant Key", player) or not world.options.extra_key_items.value)
    connect(multiworld, player, "Pallet Town", "Pallet/Viridian Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Viridian City", "Pallet/Viridian Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 22", "Route 22 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 24", "Route 24/25/Cerulean/Cerulean Gym Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 25", "Route 24/25/Cerulean/Cerulean Gym Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Cerulean City", "Route 24/25/Cerulean/Cerulean Gym Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Cerulean Gym", "Route 24/25/Cerulean/Cerulean Gym Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 6", "Route 6/11/Vermilion/Dock Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 11", "Route 6/11/Vermilion/Dock Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Vermilion City", "Route 6/11/Vermilion/Dock Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Vermilion Dock", "Route 6/11/Vermilion/Dock Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 10-N", "Route 10/Celadon Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 10-C", "Route 10/Celadon Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Celadon City", "Route 10/Celadon Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone Center-NW", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone Center-NE", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone Center-S", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone West", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone West-NW", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone East", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Safari Zone North", "Safari Zone Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 12-N", "Route 12/13/17/18 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 12-S", "Route 12/13/17/18 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 13", "Route 12/13/17/18 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 13-E", "Route 12/13/17/18 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 17", "Route 12/13/17/18 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 18-W", "Route 12/13/17/18 Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 21", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Cinnabar Island", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 20-IW", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 20-IE", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 19-N", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Seafoam Islands B3F", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Seafoam Islands B4F", "Sea Routes/Cinnabar/Seafoam Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 23-S", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Route 23-Grass", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-SE", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-SW", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Cerulean Cave B1F", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    if world.game == "Pokemon Yellow":
        connect(multiworld, player, "Cerulean Cave 1F-C", "Route 23/Cerulean Cave Fishing",
                lambda state: state.has("Super Rod", player), one_way=True)
    else:
        connect(multiworld, player, "Cerulean Cave 1F-NE", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
        connect(multiworld, player, "Cerulean Cave 1F-N", "Route 23/Cerulean Cave Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Fuchsia City", "Fuchsia Fishing", lambda state: state.has("Super Rod", player), one_way=True)
    connect(multiworld, player, "Pallet Town", "Old Rod Fishing", lambda state: state.has("Old Rod", player), one_way=True)
    connect(multiworld, player, "Pallet Town", "Good Rod Fishing", lambda state: state.has("Good Rod", player), one_way=True)
    connect(multiworld, player, "Cinnabar Lab Fossil Room", "Fossil Level", lambda state: logic.fossil_checks(state, 1, player), one_way=True)
    connect(multiworld, player, "Route 5 Gate-N", "Route 5 Gate-S", lambda state: logic.can_pass_guards(state, world, player))
    connect(multiworld, player, "Route 6 Gate-N", "Route 6 Gate-S", lambda state: logic.can_pass_guards(state, world, player))
    connect(multiworld, player, "Route 7 Gate-W", "Route 7 Gate-E", lambda state: logic.can_pass_guards(state, world, player))
    connect(multiworld, player, "Route 8 Gate-W", "Route 8 Gate-E", lambda state: logic.can_pass_guards(state, world, player))
    connect(multiworld, player, "Saffron City", "Route 5-S")
    connect(multiworld, player, "Saffron City", "Route 6-N")
    connect(multiworld, player, "Saffron City", "Route 7-E")
    connect(multiworld, player, "Saffron City", "Route 8-W")
    connect(multiworld, player, "Saffron City", "Saffron City-Copycat", lambda state: state.has("Silph Co Liberated", player))
    connect(multiworld, player, "Saffron City", "Saffron City-Pidgey", lambda state: state.has("Silph Co Liberated", player))
    connect(multiworld, player, "Saffron City", "Saffron City-G", lambda state: state.has("Silph Co Liberated", player))
    connect(multiworld, player, "Saffron City", "Saffron City-Silph", lambda state: state.has("Fuji Saved", player))
    connect(multiworld, player, "Route 6", "Vermilion City")
    connect(multiworld, player, "Vermilion City", "Vermilion City-G", lambda state: logic.can_surf(state, world, player) or logic.can_cut(state, world, player))
    connect(multiworld, player, "Vermilion City", "Vermilion City-Dock", lambda state: state.has("S.S. Ticket", player))
    connect(multiworld, player, "Vermilion City", "Route 11")
    connect(multiworld, player, "Route 12-N", "Route 12-S", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Route 12-W", "Route 11-E")
    connect(multiworld, player, "Route 12-W", "Route 12-N", lambda state: state.has("Poke Flute", player))
    connect(multiworld, player, "Route 12-W", "Route 12-S", lambda state: state.has("Poke Flute", player))
    connect(multiworld, player, "Route 12-S", "Route 12-Grass", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Route 12-L", "Lavender Town")
    connect(multiworld, player, "Route 10-S", "Lavender Town")
    connect(multiworld, player, "Route 8", "Lavender Town")
    connect(multiworld, player, "Pokemon Tower 6F", "Pokemon Tower 6F-S", lambda state: state.has("Silph Scope", player) or (state.has("Buy Poke Doll", player) and world.options.poke_doll_skip))
    connect(multiworld, player, "Route 8", "Route 8-Grass", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Route 7", "Celadon City")
    connect(multiworld, player, "Celadon City", "Celadon City-G", lambda state: logic.can_cut(state, world, player))
    connect(multiworld, player, "Celadon City", "Route 16-E")
    connect(multiworld, player, "Route 18 Gate 1F-W", "Route 18 Gate 1F-E", lambda state: state.has("Bicycle", player) or world.options.bicycle_gate_skips == "in_logic")
    connect(multiworld, player, "Route 16 Gate 1F-W", "Route 16 Gate 1F-E", lambda state: state.has("Bicycle", player) or world.options.bicycle_gate_skips == "in_logic")
    connect(multiworld, player, "Route 16-E", "Route 16-NE", lambda state: logic.can_cut(state, world, player))
    connect(multiworld, player, "Route 16-E", "Route 16-C", lambda state: state.has("Poke Flute", player))
    connect(multiworld, player, "Route 17", "Route 16-SW")
    connect(multiworld, player, "Route 17", "Route 18-W")
    # connect(multiworld, player, "Pokemon Mansion 2F", "Pokemon Mansion 2F-NW", one_way=True)
    connect(multiworld, player, "Safari Zone Gate-S", "Safari Zone Gate-N", lambda state: state.has("Safari Pass", player) or not world.options.extra_key_items.value, one_way=True)
    connect(multiworld, player, "Fuchsia City", "Route 15-W")
    connect(multiworld, player, "Fuchsia City", "Route 18-E")
    connect(multiworld, player, "Route 15", "Route 14")
    connect(multiworld, player, "Route 14", "Route 15-N", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Route 14", "Route 14-Grass", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Route 13", "Route 13-Grass", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Route 14", "Route 13")
    connect(multiworld, player, "Route 13", "Route 13-E", lambda state: logic.can_strength(state, world, player) or logic.can_surf(state, world, player) or not world.options.extra_strength_boulders.value)
    connect(multiworld, player, "Route 12-S", "Route 13-E")
    connect(multiworld, player, "Fuchsia City", "Route 19-N")
    connect(multiworld, player, "Route 19-N", "Route 19-S", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Route 20-E", "Route 20-IW", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Route 20-E", "Route 19-S")
    connect(multiworld, player, "Route 20-W", "Cinnabar Island", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Route 20-IE", "Route 20-W", lambda state: logic.can_surf(state, world, player))
    if world.game == "Pokemon Yellow":
        connect(multiworld, player, "Route 20-E", "Route 20-Water", one_way=True)
        connect(multiworld, player, "Route 20-W", "Route 20-Water", one_way=True)
        connect(multiworld, player, "Route 19-S", "Route 19-Water", one_way=True)
    else:
        connect(multiworld, player, "Route 20-E", "Route 19/20-Water", one_way=True)
        connect(multiworld, player, "Route 20-W", "Route 19/20-Water", one_way=True)
        connect(multiworld, player, "Route 19-S", "Route 19/20-Water", one_way=True)
    connect(multiworld, player, "Safari Zone West-NW", "Safari Zone West", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Safari Zone West", "Safari Zone West-Wild", one_way=True)
    connect(multiworld, player, "Safari Zone West-NW", "Safari Zone West-Wild", one_way=True)
    connect(multiworld, player, "Safari Zone Center-NW", "Safari Zone Center-C", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Safari Zone Center-NE", "Safari Zone Center-C", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Safari Zone Center-S", "Safari Zone Center-C", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Safari Zone Center-S", "Safari Zone Center-Wild", one_way=True)
    connect(multiworld, player, "Safari Zone Center-NW", "Safari Zone Center-Wild", one_way=True)
    connect(multiworld, player, "Safari Zone Center-NE", "Safari Zone Center-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 3F-S", "Victory Road 3F", lambda state: logic.can_strength(state, world, player))
    connect(multiworld, player, "Victory Road 3F-SE", "Victory Road 3F-S", lambda state: logic.can_strength(state, world, player), one_way=True)
    connect(multiworld, player, "Victory Road 3F", "Victory Road 3F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 3F-SE", "Victory Road 3F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 3F-S", "Victory Road 3F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 2F-W", "Victory Road 2F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 2F-NW", "Victory Road 2F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 2F-C", "Victory Road 2F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 2F-E", "Victory Road 2F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 2F-SE", "Victory Road 2F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 2F-W", "Victory Road 2F-C", lambda state: logic.can_strength(state, world, player), one_way=True)
    connect(multiworld, player, "Victory Road 2F-NW", "Victory Road 2F-W", lambda state: logic.can_strength(state, world, player), one_way=True)
    connect(multiworld, player, "Victory Road 2F-C", "Victory Road 2F-SE", lambda state: logic.can_strength(state, world, player) and state.has("Victory Road Boulder", player), one_way=True)
    connect(multiworld, player, "Victory Road 1F-S", "Victory Road 1F", lambda state: logic.can_strength(state, world, player))
    connect(multiworld, player, "Victory Road 1F", "Victory Road 1F-Wild", one_way=True)
    connect(multiworld, player, "Victory Road 1F-S", "Victory Road 1F-Wild", one_way=True)
    connect(multiworld, player, "Mt Moon B1F-W", "Mt Moon B1F-Wild", one_way=True)
    connect(multiworld, player, "Mt Moon B1F-C", "Mt Moon B1F-Wild", one_way=True)
    connect(multiworld, player, "Mt Moon B1F-NE", "Mt Moon B1F-Wild", one_way=True)
    connect(multiworld, player, "Mt Moon B1F-SE", "Mt Moon B1F-Wild", one_way=True)
    connect(multiworld, player, "Cerulean Cave 2F-N", "Cerulean Cave 2F-Wild", one_way=True)
    connect(multiworld, player, "Cerulean Cave 2F-E", "Cerulean Cave 2F-Wild", one_way=True)
    if world.game == "Pokemon Yellow":
        connect(multiworld, player, "Cerulean Cave 2F-S", "Cerulean Cave 2F-Wild", one_way=True)
    else:
        connect(multiworld, player, "Cerulean Cave 2F-W", "Cerulean Cave 2F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands 1F", "Seafoam Islands 1F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands 1F-SE", "Seafoam Islands 1F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B1F", "Seafoam Islands B1F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B1F-SE", "Seafoam Islands B1F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B1F-NE", "Seafoam Islands B1F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NW", "Seafoam Islands B2F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NE", "Seafoam Islands B2F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-SW", "Seafoam Islands B2F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-SE", "Seafoam Islands B2F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B3F", "Seafoam Islands B3F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B3F-NE", "Seafoam Islands B3F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B3F-SE", "Seafoam Islands B3F-Wild", one_way=True)
    connect(multiworld, player, "Seafoam Islands B4F", "Seafoam Islands B4F-W", lambda state: logic.can_surf(state, world, player), one_way=True)
    connect(multiworld, player, "Seafoam Islands B4F-W", "Seafoam Islands B4F", one_way=True)
    connect(multiworld, player, "Seafoam Islands B3F", "Seafoam Islands B3F-SE", lambda state: logic.can_surf(state, world, player) and logic.can_strength(state, world, player) and state.has("Seafoam Exit Boulder", player, 6))
    connect(multiworld, player, "Viridian City", "Viridian City-N", lambda state: state.has("Oak's Parcel", player) or world.options.old_man.value == 2 or logic.can_cut(state, world, player))
    connect(multiworld, player, "Route 11", "Route 11-C", lambda state: logic.can_strength(state, world, player) or not world.options.extra_strength_boulders)
    connect(multiworld, player, "Cinnabar Island", "Cinnabar Island-G", lambda state: state.has("Secret Key", player))
    connect(multiworld, player, "Cinnabar Island", "Cinnabar Island-M", lambda state: state.has("Mansion Key", player) or not world.options.extra_key_items.value)
    connect(multiworld, player, "Route 21", "Cinnabar Island", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Pallet Town", "Route 21", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Celadon Gym", "Celadon Gym-C", lambda state: logic.can_cut(state, world, player), one_way=True)
    connect(multiworld, player, "Celadon Game Corner", "Celadon Game Corner-Hidden Stairs", lambda state: (not world.options.extra_key_items) or state.has("Hideout Key", player), one_way=True)
    connect(multiworld, player, "Celadon Game Corner-Hidden Stairs", "Celadon Game Corner", one_way=True)
    connect(multiworld, player, "Rocket Hideout B1F-SE", "Rocket Hideout B1F", one_way=True)
    connect(multiworld, player, "Indigo Plateau Lobby", "Indigo Plateau Lobby-N", lambda state: logic.has_badges(state, world.options.elite_four_badges_condition.value, player) and logic.has_pokemon(state, world.options.elite_four_pokedex_condition.total, player) and logic.has_key_items(state, world.options.elite_four_key_items_condition.total, player) and (state.has("Pokedex", player, int(world.options.elite_four_pokedex_condition.total > 1) * world.options.require_pokedex.value)))
    connect(multiworld, player, "Pokemon Mansion 3F", "Pokemon Mansion 3F-Wild", one_way=True)
    connect(multiworld, player, "Pokemon Mansion 3F-SW", "Pokemon Mansion 3F-Wild", one_way=True)
    connect(multiworld, player, "Pokemon Mansion 3F-SE", "Pokemon Mansion 3F-Wild", one_way=True)
    connect(multiworld, player, "Pokemon Mansion 2F-E", "Pokemon Mansion 2F-Wild", one_way=True)
    connect(multiworld, player, "Pokemon Mansion 1F-SE", "Pokemon Mansion 1F-Wild", one_way=True)
    connect(multiworld, player, "Pokemon Mansion 1F", "Pokemon Mansion 1F-Wild", one_way=True)

    if world.options.randomize_rock_tunnel:
        for region_name, randomized_region in rock_tunnel_regions.items():
            for warp in randomized_region["warps"]:
                connect(multiworld, player, warp, region_name, lambda state: logic.rock_tunnel(state, world, player))
    else:
        connect(multiworld, player, "Rock Tunnel 1F-S 1", "Rock Tunnel 1F-S", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel 1F-S 2", "Rock Tunnel 1F-S", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel 1F-NW 1", "Rock Tunnel 1F-NW", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel 1F-NW 2", "Rock Tunnel 1F-NW", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel 1F-NE 1", "Rock Tunnel 1F-NE", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel 1F-NE 2", "Rock Tunnel 1F-NE", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel B1F-W 1", "Rock Tunnel B1F-W", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel B1F-W 2", "Rock Tunnel B1F-W", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel B1F-E 1", "Rock Tunnel B1F-E", lambda state: logic.rock_tunnel(state, world, player))
        connect(multiworld, player, "Rock Tunnel B1F-E 2", "Rock Tunnel B1F-E", lambda state: logic.rock_tunnel(state, world, player))
    connect(multiworld, player, "Rock Tunnel 1F-S", "Rock Tunnel 1F-Wild", lambda state: logic.rock_tunnel(state, world, player), one_way=True)
    connect(multiworld, player, "Rock Tunnel 1F-NW", "Rock Tunnel 1F-Wild", lambda state: logic.rock_tunnel(state, world, player), one_way=True)
    connect(multiworld, player, "Rock Tunnel 1F-NE", "Rock Tunnel 1F-Wild", lambda state: logic.rock_tunnel(state, world, player), one_way=True)
    connect(multiworld, player, "Rock Tunnel B1F-W", "Rock Tunnel B1F-Wild", lambda state: logic.rock_tunnel(state, world, player), one_way=True)
    connect(multiworld, player, "Rock Tunnel B1F-E", "Rock Tunnel B1F-Wild", lambda state: logic.rock_tunnel(state, world, player), one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-SE", "Cerulean Cave 1F-Wild", one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-SW", "Cerulean Cave 1F-Wild", one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-NW", "Cerulean Cave 1F-Wild", one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-N", "Cerulean Cave 1F-Wild", one_way=True)
    connect(multiworld, player, "Cerulean Cave 1F-SE", "Cerulean Cave 1F-Water",
            lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Cerulean Cave 1F-SW", "Cerulean Cave 1F-Water",
            lambda state: logic.can_surf(state, world, player))
    if world.game == "Pokemon Yellow":
        connect(multiworld, player, "Cerulean Cave 1F-C", "Cerulean Cave 1F-Wild", one_way=True)
    else:
        connect(multiworld, player, "Cerulean Cave 1F-NE", "Cerulean Cave 1F-Wild", one_way=True)
        connect(multiworld, player, "Cerulean Cave 1F-N", "Cerulean Cave 1F-Water", lambda state: logic.can_surf(state, world, player))
        connect(multiworld, player, "Cerulean Cave 1F-NE", "Cerulean Cave 1F-Water", lambda state: logic.can_surf(state, world, player))
    connect(multiworld, player, "Pokemon Mansion 3F", "Pokemon Mansion 3F-SE", one_way=True)
    connect(multiworld, player, "Silph Co 2F", "Silph Co 2F-NW", lambda state: logic.card_key(state, 2, player))
    connect(multiworld, player, "Silph Co 2F", "Silph Co 2F-SW", lambda state: logic.card_key(state, 2, player))
    connect(multiworld, player, "Silph Co 3F", "Silph Co 3F-C", lambda state: logic.card_key(state, 3, player))
    connect(multiworld, player, "Silph Co 3F-W", "Silph Co 3F-C", lambda state: logic.card_key(state, 3, player))
    connect(multiworld, player, "Silph Co 4F", "Silph Co 4F-N", lambda state: logic.card_key(state, 4, player))
    connect(multiworld, player, "Silph Co 4F", "Silph Co 4F-W", lambda state: logic.card_key(state, 4, player))
    connect(multiworld, player, "Silph Co 5F", "Silph Co 5F-NW", lambda state: logic.card_key(state, 5, player))
    connect(multiworld, player, "Silph Co 5F", "Silph Co 5F-SW", lambda state: logic.card_key(state, 5, player))
    connect(multiworld, player, "Silph Co 6F", "Silph Co 6F-SW", lambda state: logic.card_key(state, 6, player))
    connect(multiworld, player, "Silph Co 7F", "Silph Co 7F-E", lambda state: logic.card_key(state, 7, player))
    connect(multiworld, player, "Silph Co 7F-SE", "Silph Co 7F-E", lambda state: logic.card_key(state, 7, player))
    connect(multiworld, player, "Silph Co 8F", "Silph Co 8F-W", lambda state: logic.card_key(state, 8, player), one_way=True, name="Silph Co 8F to Silph Co 8F-W (Card Key)")
    connect(multiworld, player, "Silph Co 8F-W", "Silph Co 8F", lambda state: logic.card_key(state, 8, player), one_way=True, name="Silph Co 8F-W to Silph Co 8F (Card Key)")
    connect(multiworld, player, "Silph Co 9F", "Silph Co 9F-SW", lambda state: logic.card_key(state, 9, player))
    connect(multiworld, player, "Silph Co 9F-NW", "Silph Co 9F-SW", lambda state: logic.card_key(state, 9, player))
    connect(multiworld, player, "Silph Co 10F", "Silph Co 10F-SE", lambda state: logic.card_key(state, 10, player))
    connect(multiworld, player, "Silph Co 11F-W", "Silph Co 11F-C", lambda state: logic.card_key(state, 11, player))
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-1F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-2F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-3F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-4F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-5F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-6F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-7F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-8F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-9F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-10F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Silph Co Elevator", "Silph Co Elevator-11F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Rocket Hideout Elevator", "Rocket Hideout Elevator-B1F", lambda state: state.has("Lift Key", player))
    connect(multiworld, player, "Rocket Hideout Elevator", "Rocket Hideout Elevator-B2F", lambda state: state.has("Lift Key", player))
    connect(multiworld, player, "Rocket Hideout Elevator", "Rocket Hideout Elevator-B4F", lambda state: state.has("Lift Key", player))
    connect(multiworld, player, "Celadon Department Store Elevator", "Celadon Department Store Elevator-1F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Celadon Department Store Elevator", "Celadon Department Store Elevator-2F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Celadon Department Store Elevator", "Celadon Department Store Elevator-3F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Celadon Department Store Elevator", "Celadon Department Store Elevator-4F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Celadon Department Store Elevator", "Celadon Department Store Elevator-5F", lambda state: (not world.options.all_elevators_locked) or state.has("Lift Key", player)),
    connect(multiworld, player, "Route 23-N", "Indigo Plateau")
    connect(multiworld, player, "Cerulean City-Water", "Cerulean City-Cave", lambda state:
    logic.has_badges(state, world.options.cerulean_cave_badges_condition.value, player) and
    logic.has_key_items(state, world.options.cerulean_cave_key_items_condition.total, player) and logic.can_surf(state, world, player))

    # access to any part of a city will enable flying to the Pokemon Center
    connect(multiworld, player, "Cerulean City-Cave", "Cerulean City", lambda state: logic.can_fly(state, world, player), one_way=True, group_for_mapping=False)
    connect(multiworld, player, "Cerulean City-Badge House Backyard", "Cerulean City", lambda state: logic.can_fly(state, world, player), one_way=True, group_for_mapping=False)
    connect(multiworld, player, "Cerulean City-T", "Cerulean City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Cerulean City-T to Cerulean City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Fuchsia City-Good Rod House Backyard", "Fuchsia City", lambda state: logic.can_fly(state, world, player), one_way=True, group_for_mapping=False)
    connect(multiworld, player, "Saffron City-G", "Saffron City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Saffron City-G to Saffron City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Saffron City-Pidgey", "Saffron City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Saffron City-Pidgey to Saffron City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Saffron City-Silph", "Saffron City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Saffron City-Silph to Saffron City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Saffron City-Copycat", "Saffron City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Saffron City-Copycat to Saffron City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Celadon City-G", "Celadon City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Celadon City-G to Celadon City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Vermilion City-G", "Vermilion City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Vermilion City-G to Vermilion City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Vermilion City-Dock", "Vermilion City", lambda state: logic.can_fly(state, world, player), one_way=True, name="Vermilion City-Dock to Vermilion City (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Cinnabar Island-G", "Cinnabar Island", lambda state: logic.can_fly(state, world, player), one_way=True, name="Cinnabar Island-G to Cinnabar Island (Fly)", group_for_mapping=False)
    connect(multiworld, player, "Cinnabar Island-M", "Cinnabar Island", lambda state: logic.can_fly(state, world, player), one_way=True, name="Cinnabar Island-M to Cinnabar Island (Fly)", group_for_mapping=False)

    # drops
    connect(multiworld, player, "Seafoam Islands 1F", "Seafoam Islands B1F", one_way=True, name="Seafoam Islands 1F to Seafoam Islands B1F (Drop)")
    connect(multiworld, player, "Seafoam Islands 1F", "Seafoam Islands B1F-NE", one_way=True, name="Seafoam Islands 1F to Seafoam Islands B1F-NE (Drop)")
    connect(multiworld, player, "Seafoam Islands B1F", "Seafoam Islands B2F-NW", one_way=True, name="Seafoam Islands 1F to Seafoam Islands B2F-NW (Drop)")
    connect(multiworld, player, "Seafoam Islands B1F-NE", "Seafoam Islands B2F-NE", one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NW", "Seafoam Islands B3F", lambda state: logic.can_strength(state, world, player) and state.has("Seafoam Exit Boulder", player, 6), one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NE", "Seafoam Islands B3F", lambda state: logic.can_strength(state, world, player) and state.has("Seafoam Exit Boulder", player, 6), one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NW", "Seafoam Islands B3F-SE", lambda state: logic.can_strength(state, world, player) and state.has("Seafoam Exit Boulder", player, 6), one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NE", "Seafoam Islands B3F-SE", lambda state: logic.can_strength(state, world, player) and state.has("Seafoam Exit Boulder", player, 6), one_way=True)
    # If you haven't dropped the boulders, you'll go straight to B4F
    connect(multiworld, player, "Seafoam Islands B2F-NW", "Seafoam Islands B4F-W", one_way=True)
    connect(multiworld, player, "Seafoam Islands B2F-NE", "Seafoam Islands B4F-W", one_way=True)
    connect(multiworld, player, "Seafoam Islands B3F", "Seafoam Islands B4F", one_way=True, name="Seafoam Islands B1F to Seafoam Islands B4F (Drop)")
    connect(multiworld, player, "Seafoam Islands B3F", "Seafoam Islands B4F-W", lambda state: logic.can_surf(state, world, player), one_way=True)
    connect(multiworld, player, "Pokemon Mansion 3F-SE", "Pokemon Mansion 2F", one_way=True)
    connect(multiworld, player, "Pokemon Mansion 3F-SE", "Pokemon Mansion 1F-SE", one_way=True)
    connect(multiworld, player, "Victory Road 3F-S", "Victory Road 2F-C", one_way=True)

    if world.fly_map != "Pallet Town":
        connect(multiworld, player, "Menu", world.fly_map,
                lambda state: logic.can_fly(state, world, player), one_way=True, name="Free Fly Location")

    if world.town_map_fly_map != "Pallet Town":
        connect(multiworld, player, "Menu", world.town_map_fly_map,
                lambda state: logic.can_fly(state, world, player) and state.has("Town Map", player), one_way=True,
                name="Town Map Fly Location")

    cache = multiworld.regions.entrance_cache[world.player].copy()
    if world.options.badgesanity or world.options.door_shuffle in ("off", "simple"):
        badges = None
        badge_locs = None
    else:
        badges = [item for item in world.item_pool if "Badge" in item.name]
        for badge in badges:
            world.item_pool.remove(badge)
        badge_locs = [multiworld.get_location(loc, player) for loc in [
            "Pewter Gym - Brock Prize", "Cerulean Gym - Misty Prize", "Vermilion Gym - Lt. Surge Prize",
            "Celadon Gym - Erika Prize", "Fuchsia Gym - Koga Prize", "Saffron Gym - Sabrina Prize",
            "Cinnabar Gym - Blaine Prize", "Viridian Gym - Giovanni Prize"
        ]]

    if world.ut:
        seed = world.region_seed
    else:
        seed = world.random.randint(0, 999999999999999999)
        world.region_seed = seed
    world.random.seed(seed)

    def cleanup_door_shuffle_attempt():
        world.mapped_door_shuffle_spoiler = []
        for region in world.multiworld.get_regions(player):
            for entrance in reversed(region.exits):
                if isinstance(entrance, PokemonRBWarp):
                    region.exits.remove(entrance)
            for entrance in reversed(region.entrances):
                if isinstance(entrance, PokemonRBWarp):
                    region.entrances.remove(entrance)
        multiworld.regions.entrance_cache[world.player] = cache.copy()
        if badge_locs:
            for loc in badge_locs:
                loc.item = None
                loc.locked = False

    door_shuffle_attempts = 10

    for attempt in range(door_shuffle_attempts):
        try:
            door_shuffle(world, multiworld, player, badges, badge_locs)
        except DoorShuffleException as e:
            if isinstance(e, MappedDoorShuffleSearchExhausted):
                raise
            if attempt == door_shuffle_attempts - 1:
                raise e
            cleanup_door_shuffle_attempt()
        else:
            break


def count_shuffleable_warps(region_group):
    return len(region_group["warps"])


def validate_mapped_position_graph(edges, roots):
    reached = set()
    pending = list(roots)
    while pending:
        name = pending.pop()
        if name not in reached:
            reached.add(name)
            pending.extend(edges[name])
    sealed = set(edges) - reached
    if sealed:
        raise DoorShuffleException(f"Forced door setup seals mapped positions: {sorted(sealed)}")


def bucket_region_groups_by_warp_count(region_groups):
    buckets = {}
    for region_group in region_groups:
        buckets.setdefault(count_shuffleable_warps(region_group), []).append(region_group)
    return buckets


def mapped_warp_id_matches(warp_id, target_warp_id):
    if warp_id == target_warp_id:
        return True
    if isinstance(warp_id, tuple):
        if isinstance(target_warp_id, tuple):
            return bool(set(warp_id) & set(target_warp_id))
        return target_warp_id in warp_id
    if isinstance(target_warp_id, tuple):
        return warp_id in target_warp_id
    return False


def is_vanilla_reciprocal_warp(source_warp, destination_warp):
    return (source_warp.parent_region.name == destination_warp.vanilla_target_region
            and mapped_warp_id_matches(source_warp.warp_id, destination_warp.vanilla_target_warp_id))


def validate_mapped_region_groups(region_groups, shuffleable_warps, buckets=None, require_connected=False):
    expected_warps = set(shuffleable_warps)
    seen_warps = {}
    for region_group in region_groups:
        for warp in region_group["warps"]:
            if warp in seen_warps:
                raise DoorShuffleException(
                    f"Mapped door shuffle found duplicate shuffleable warp {warp.name} in region groups "
                    f"{seen_warps[warp]} and {region_group['name']}."
                )
            seen_warps[warp] = region_group["name"]

    missing_warps = expected_warps - set(seen_warps)
    if missing_warps:
        missing_names = sorted(warp.name for warp in missing_warps)
        raise DoorShuffleException(f"Mapped door shuffle did not place shuffleable warps in a region group: "
                                   f"{missing_names}")

    extra_warps = set(seen_warps) - expected_warps
    if extra_warps:
        extra_names = sorted(warp.name for warp in extra_warps)
        raise DoorShuffleException(f"Mapped door shuffle found unexpected shuffleable warps in region groups: "
                                   f"{extra_names}")

    if buckets is not None:
        for warp_count, bucket in buckets.items():
            for region_group in bucket:
                if count_shuffleable_warps(region_group) != warp_count:
                    raise DoorShuffleException(
                        f"Mapped door shuffle placed group {region_group['name']} in the wrong size bucket."
                    )

    if require_connected:
        unconnected_warps = [warp.name for warp in shuffleable_warps if warp.connected_region is None]
        if unconnected_warps:
            raise DoorShuffleException(f"Mapped door shuffle left shuffleable warps unconnected: "
                                       f"{sorted(unconnected_warps)}")


def validate_mapped_door_shuffle_accessibility(multiworld, player):
    reachable_regions = set()
    check_regions = [multiworld.get_region("Menu", player)]
    while check_regions:
        region = check_regions.pop()
        if region in reachable_regions:
            continue
        reachable_regions.add(region)
        for exit in region.exits:
            if exit.connected_region is not None and exit.connected_region not in reachable_regions:
                check_regions.append(exit.connected_region)

    inaccessible_locations = [
        location.name for location in multiworld.get_locations(player)
        if (location.progress_type != LocationProgressType.EXCLUDED
            and location.parent_region.name.split("-")[0] in map_ids
            and location.parent_region not in reachable_regions)
    ]
    if inaccessible_locations:
        raise DoorShuffleException(
            f"Mapped door shuffle left locations unreachable: {sorted(inaccessible_locations)}"
        )

    world = multiworld.worlds[player]
    state = multiworld.state.copy()
    state.allow_partial_entrances = True
    for item, data in item_table.items():
        if ((data.id or item in poke_data.pokemon_data)
                and ItemClassification.progression in data.classification):
            state.collect(world.create_item(item), True)
    for item in multiworld.precollected_items[player]:
        state.collect(item, True)
    for pokemon in poke_data.pokemon_data:
        state.collect(world.create_item(pokemon), True)
    state.sweep_for_advancements(locations=multiworld.get_filled_locations(player))

    required_locations = {
        location for location in multiworld.get_locations(player)
        if (location.progress_type != LocationProgressType.EXCLUDED
            and location.parent_region.name.split("-")[0] in map_ids)
    }
    inaccessible_locations = [
        location.name for location in required_locations
        if (location.progress_type != LocationProgressType.EXCLUDED
            and not state.can_reach(location, "Location", player))
    ]
    if inaccessible_locations:
        raise DoorShuffleException(
            f"Mapped door shuffle left locations logic-unreachable: {sorted(inaccessible_locations)}"
        )


def discover_mapped_region_groups(multiworld, player, shuffleable_warps, blocked_warps=None,
                                  include_outdoor_regions=True):
    shuffleable_warps = list(shuffleable_warps)
    shuffleable_warp_set = set(shuffleable_warps)
    shuffleable_warps_by_region = {}
    for warp in shuffleable_warps:
        shuffleable_warps_by_region.setdefault(warp.parent_region, []).append(warp)
    world = multiworld.worlds[player]
    indoor_region_groups = get_mapped_indoor_region_groups(world)
    forced_complete_group_names = set()
    if world.options.warp_tile_shuffle != "mixed":
        forced_complete_group_names.update({"Saffron Gym", "Silph Co Warp Tiles"})
    regions_with_authored_warps = {
        multiworld.get_region(region_name, player)
        for region_name, region_warps in world.warp_data.items()
        if region_warps
    }
    authored_warp_names = {
        entrance.get("name", f"{name} to {entrance['to']['map']}")
        for name, entrances in world.warp_data.items() for entrance in entrances
    }
    blocked_warp_set = set(blocked_warps if blocked_warps is not None else shuffleable_warps)
    blocked_warp_set = {
        warp for warp in blocked_warp_set
        if (not isinstance(warp, PokemonRBWarp) or warp in shuffleable_warp_set
            or warp.connected_region is None)
    }
    blocked_warp_set.update(
        edge for region in multiworld.get_regions(player) for edge in region.exits
        if not getattr(edge, "group_for_mapping", True)
    )
    start_regions = sorted({warp.parent_region for warp in shuffleable_warps}, key=lambda region: region.name)
    assigned_regions = set()
    region_groups = []

    explicit_group_regions = {}
    for group_name, region_names in indoor_region_groups.items():
        for region_name in region_names:
            explicit_group_regions[region_name] = group_name
    if include_outdoor_regions:
        for group_name, region_names in mapped_outdoor_region_groups.items():
            for region_name in region_names:
                explicit_group_regions[region_name] = group_name

    def mapped_region_group_name(region):
        return explicit_group_regions.get(region.name)

    def has_group_warp(region):
        return region in regions_with_authored_warps or region in shuffleable_warps_by_region

    regions_by_group_name = {}
    for region in multiworld.get_regions(player):
        group_name = mapped_region_group_name(region)
        if group_name is not None:
            regions_by_group_name.setdefault(group_name, set()).add(region)

    passage_regions = set(regions_with_authored_warps)
    pending_passages = list(passage_regions)
    while pending_passages:
        destination = pending_passages.pop()
        for edge in destination.entrances:
            source = edge.parent_region
            if (edge in blocked_warp_set or source.name == "Menu"
                    or (not isinstance(edge, PokemonRBWarp) and edge.name in authored_warp_names)):
                continue
            if source not in passage_regions:
                passage_regions.add(source)
                pending_passages.append(source)

    for start_region in start_regions:
        if start_region in assigned_regions:
            continue

        group_name = mapped_region_group_name(start_region)
        if group_name is None:
            if not has_group_warp(start_region):
                continue
            allowed_regions = {start_region}
        else:
            allowed_regions = set(regions_by_group_name[group_name])

        # Immutable connections must move with their endpoints. Shared encounter
        # helper regions must not join otherwise independent rooms.
        pending = list(allowed_regions)
        atomic_seeds = set()
        while pending:
            region = pending.pop()
            for edge in [*region.exits, *region.entrances]:
                if edge in blocked_warp_set or edge.connected_region is None:
                    continue
                adjacent = edge.connected_region if edge.parent_region is region else edge.parent_region
                if (adjacent not in allowed_regions and not isinstance(edge, PokemonRBWarp)
                        and edge.name in authored_warp_names):
                    continue
                is_passage = adjacent in passage_regions
                if (adjacent not in allowed_regions
                        and (has_group_warp(adjacent) or is_passage)
                        and adjacent.name != "Menu"
                        and (include_outdoor_regions or not outdoor_map(adjacent.name))):
                    allowed_regions.add(adjacent)
                    pending.append(adjacent)
                    adjacent_group = mapped_region_group_name(adjacent)
                    if adjacent_group in forced_complete_group_names:
                        atomic_regions = regions_by_group_name[adjacent_group]
                        atomic_seeds.update(atomic_regions)
                        pending.extend(atomic_regions - allowed_regions)
                        allowed_regions.update(atomic_regions)

        if group_name in forced_complete_group_names:
            checked_regions = set(allowed_regions)
        else:
            checked_regions = set()
            check_regions = [start_region, *atomic_seeds]
            while check_regions:
                region = check_regions.pop()
                if region in checked_regions or region not in allowed_regions:
                    continue
                checked_regions.add(region)
                for exit in [*region.exits, *region.entrances]:
                    if exit in blocked_warp_set or exit.connected_region is None:
                        continue
                    adjacent_region = exit.connected_region if exit.parent_region is region else exit.parent_region
                    if (adjacent_region in allowed_regions
                            and adjacent_region not in checked_regions):
                        check_regions.append(adjacent_region)

        for previous in region_groups[:]:
            previous_regions = previous["static_regions"]
            if checked_regions & previous_regions:
                checked_regions.update(previous_regions)
                assigned_regions.difference_update(previous_regions)
                region_groups.remove(previous)

        group_warps = sorted(
            [warp for warp in shuffleable_warps if warp.parent_region in checked_regions],
            key=lambda warp: warp.name,
        )
        if not group_warps:
            continue

        assigned_regions.update(checked_regions)
        group_regions = {region for region in checked_regions if has_group_warp(region)}
        if not group_regions:
            continue
        if group_name is not None and checked_regions == allowed_regions:
            display_group_name = group_name
        elif len(group_regions) == 1:
            display_group_name = next(iter(group_regions)).name
        else:
            display_group_name = ", ".join(sorted(region.name for region in group_regions))
        region_groups.append({
            "name": display_group_name,
            "regions": group_regions,
            "static_regions": checked_regions,
            "warps": group_warps,
        })

    validate_mapped_region_groups(region_groups, shuffleable_warp_set)
    return region_groups


def get_vanilla_destination_warps(shuffleable_warps, destination_warps, displaced_slots=False):
    warps_by_region = {}
    for warp in destination_warps:
        warps_by_region.setdefault(warp.parent_region.name, []).append(warp)

    vanilla_destination_warps = {}
    for warp in shuffleable_warps:
        slot_destination = getattr(warp, "mapped_slot_destination", None)
        if displaced_slots and slot_destination is not None:
            vanilla_destination_warps[warp] = slot_destination
            continue
        destination_warps = [
            destination_warp for destination_warp in warps_by_region.get(warp.vanilla_target_region, [])
            if mapped_warp_id_matches(destination_warp.warp_id, warp.vanilla_target_warp_id)
        ]
        if not destination_warps:
            raise DoorShuffleException(
                f"Mapped door shuffle could not find vanilla destination for shuffleable warp {warp.name}."
            )
        if len(destination_warps) > 1:
            raise DoorShuffleException(
                f"Mapped door shuffle found ambiguous vanilla destinations for shuffleable warp {warp.name}."
            )
        vanilla_destination_warps[warp] = destination_warps[0]
    return vanilla_destination_warps


def connect_mapped_region_group_directed(world, source_region_group, destination_region_group,
                                         vanilla_destination_warps=None):
    source_warps = source_region_group["warps"].copy()
    destination_warps = destination_region_group["warps"].copy()
    if len(source_warps) != len(destination_warps):
        raise DoorShuffleException(
            f"Mapped door shuffle tried to connect groups with different warp counts: "
            f"{source_region_group['name']} and {destination_region_group['name']}."
        )
    world.random.shuffle(source_warps)
    world.random.shuffle(destination_warps)
    for entrance_a, entrance_b in zip(source_warps, destination_warps):
        entrance_a.connect(entrance_b)


def connect_mapped_region_groups_bidirectional(world, region_group_a, region_group_b):
    warps_a = region_group_a["warps"].copy()
    warps_b = region_group_b["warps"].copy()
    if len(warps_a) != len(warps_b):
        raise DoorShuffleException(
            f"Mapped door shuffle tried to connect groups with different warp counts: "
            f"{region_group_a['name']} and {region_group_b['name']}."
        )
    world.random.shuffle(warps_a)
    world.random.shuffle(warps_b)
    for entrance_a, entrance_b in zip(warps_a, warps_b):
        entrance_a.connect(entrance_b)
        entrance_b.connect(entrance_a)


def connect_mapped_region_groups_to_vanilla(region_groups, shuffleable_warps, destination_warps=None):
    region_group_buckets = bucket_region_groups_by_warp_count(region_groups)
    validate_mapped_region_groups(region_groups, shuffleable_warps, region_group_buckets)
    vanilla_destination_warps = get_vanilla_destination_warps(shuffleable_warps, destination_warps or shuffleable_warps)
    for source_warp in shuffleable_warps:
        source_warp.connect(vanilla_destination_warps[source_warp])
    validate_mapped_region_groups(region_groups, shuffleable_warps, region_group_buckets, require_connected=True)


def find_mapped_warp_by_region_and_id(warps, region, warp_id):
    matching_warps = [
        warp for warp in warps
        if warp.parent_region is region and mapped_warp_id_matches(warp.warp_id, warp_id)
    ]
    if not matching_warps:
        return None
    if len(matching_warps) > 1:
        raise DoorShuffleException(
            f"Mapped door shuffle found ambiguous connected warp in region {region.name}."
        )
    return matching_warps[0]


def connect_mapped_warp_if_needed(source_warp, destination_warp):
    if source_warp.connected_region is None:
        source_warp.connect(destination_warp)
    elif (source_warp.connected_region is not destination_warp.parent_region
          or not mapped_warp_id_matches(source_warp.target, destination_warp.warp_id)):
        raise DoorShuffleException(
            f"Mapped door shuffle tried to reconnect {source_warp.name} from "
            f"{source_warp.connected_region.name} to {destination_warp.parent_region.name}."
        )


def reconnect_mapped_warp(source_warp, destination_warp):
    if source_warp.connected_region is destination_warp.parent_region and mapped_warp_id_matches(
            source_warp.target, destination_warp.warp_id):
        return
    if source_warp.connected_region is not None and source_warp in source_warp.connected_region.entrances:
        source_warp.connected_region.entrances.remove(source_warp)
    source_warp.connected_region = None
    source_warp.connect(destination_warp)


def connect_mapped_door_shuffle_region_groups(world, region_groups, shuffleable_warps, destination_warps,
                                              exterior_warps, state=None, event_locations=None,
                                              relevant_events=None, allow_reachable_source_warps_as_entries=False):
    region_group_buckets = bucket_region_groups_by_warp_count(region_groups)
    validate_mapped_region_groups(region_groups, shuffleable_warps, region_group_buckets)
    vanilla_destination_warps = get_vanilla_destination_warps(
        shuffleable_warps, destination_warps,
        displaced_slots=world.options.door_shuffle == "insanity_mapped")
    exterior_slot_warps = get_vanilla_destination_warps(exterior_warps, shuffleable_warps)
    event_locations = event_locations or []
    relevant_events = relevant_events or []

    group_by_warp = {
        warp: region_group
        for region_group in region_groups
        for warp in region_group["warps"]
    }
    exterior_warp_set = set(exterior_warps)
    shuffleable_warp_set = set(shuffleable_warps)
    required_location_regions = {
        location.parent_region for location in world.multiworld.get_locations(world.player)
        if (location.progress_type != LocationProgressType.EXCLUDED
            and location.parent_region.name.split("-")[0] in map_ids)
    }
    # Reject sealed forced components before exploring any permutations. This
    # over-approximation allows every remaining warp to reach every warp region.
    possible_regions = set()
    pending_regions = [world.multiworld.get_region("Menu", world.player)]
    open_portals = False
    while pending_regions:
        region = pending_regions.pop()
        if region in possible_regions:
            continue
        possible_regions.add(region)
        for edge in region.exits:
            if edge in shuffleable_warps or edge in exterior_warps:
                if not open_portals:
                    open_portals = True
                    pending_regions.extend(warp.parent_region for warp in shuffleable_warps)
                    pending_regions.extend(warp.parent_region for warp in exterior_warps)
            elif edge.connected_region is not None:
                pending_regions.append(edge.connected_region)
    sealed_regions = required_location_regions - possible_regions
    if sealed_regions:
        raise DoorShuffleException(
            "Forced connections seal off required regions: "
            f"{sorted(region.name for region in sealed_regions)}"
        )
    replacement_group_by_slot_group = {}
    slot_group_by_replacement_group = {}
    pinned_replacement_warp_by_slot_warp = {}
    ignored_forced_exterior_warps = set()
    ignored_forced_replacement_warps = set()

    def assign_replacement_group(slot_group, replacement_group):
        if count_shuffleable_warps(slot_group) != count_shuffleable_warps(replacement_group):
            raise DoorShuffleException(
                f"Mapped door shuffle tried to place group {replacement_group['name']} in "
                f"different-size slot {slot_group['name']}."
            )
        assigned_replacement = replacement_group_by_slot_group.get(slot_group["name"])
        if assigned_replacement is not None and assigned_replacement is not replacement_group:
            raise DoorShuffleException(
                f"Mapped door shuffle found conflicting forced placements for slot {slot_group['name']}."
            )
        assigned_slot = slot_group_by_replacement_group.get(replacement_group["name"])
        if assigned_slot is not None and assigned_slot is not slot_group:
            raise DoorShuffleException(
                f"Mapped door shuffle tried to place group {replacement_group['name']} in multiple slots."
            )
        replacement_group_by_slot_group[slot_group["name"]] = replacement_group
        slot_group_by_replacement_group[replacement_group["name"]] = slot_group

    def pin_replacement_warp(slot_warp, replacement_warp):
        pinned_warp = pinned_replacement_warp_by_slot_warp.get(slot_warp)
        if pinned_warp is not None and pinned_warp is not replacement_warp:
            raise DoorShuffleException(
                f"Mapped door shuffle found conflicting forced warp placements for {slot_warp.name}."
            )
        pinned_replacement_warp_by_slot_warp[slot_warp] = replacement_warp

    def group_static_regions(region_group):
        return region_group.get("static_regions", region_group["regions"])

    # Starting and Fly destinations are fixed physical maps. Their Menu links
    # cannot be moved by changing door warp destinations.
    for region_group in region_groups:
        if any(edge.parent_region.name == "Menu"
               for region in group_static_regions(region_group) for edge in region.entrances):
            assign_replacement_group(region_group, region_group)
            for warp in region_group["warps"]:
                pin_replacement_warp(warp, warp)

    for exterior_warp, slot_warp in exterior_slot_warps.items():
        if exterior_warp.connected_region is None:
            continue
        replacement_warp = find_mapped_warp_by_region_and_id(
            shuffleable_warps, exterior_warp.connected_region, exterior_warp.target)
        if replacement_warp is None:
            raise DoorShuffleException(
                f"Mapped door shuffle could not resolve forced exterior connection {exterior_warp.name}."
            )
        slot_group = group_by_warp[slot_warp]
        replacement_group = group_by_warp[replacement_warp]
        if (count_shuffleable_warps(slot_group) != count_shuffleable_warps(replacement_group)
                or not is_vanilla_reciprocal_warp(slot_warp, exterior_warp)):
            ignored_forced_exterior_warps.add(exterior_warp)
            ignored_forced_replacement_warps.add(replacement_warp)
            continue
        assign_replacement_group(slot_group, replacement_group)
        pin_replacement_warp(slot_warp, replacement_warp)

    # Cross-size forced links are retained physically rather than remapped.
    # Their door roles must also stay fixed during assignment enumeration.
    for warp in ignored_forced_replacement_warps:
        group = group_by_warp[warp]
        assign_replacement_group(group, group)
        pin_replacement_warp(warp, warp)

    # Group-sized forced placements are already represented by group mappings.
    # Only cross-size fixed ports need their displaced position links spliced.
    partners = {**vanilla_destination_warps, **exterior_slot_warps}
    fixed = {}
    for exterior in ignored_forced_exterior_warps:
        target = find_mapped_warp_by_region_and_id(
            shuffleable_warps, exterior.connected_region, exterior.target)
        fixed[exterior] = target
        fixed[target] = exterior
    for source, destination in partners.items():
        if source in fixed:
            continue
        visited = set()
        while destination in fixed:
            if destination in visited:
                raise DoorShuffleException("Cyclic displaced door partner chain.")
            visited.add(destination)
            destination = partners[fixed[destination]]
        if source in exterior_slot_warps:
            exterior_slot_warps[source] = destination
        else:
            vanilla_destination_warps[source] = destination

    replacement_warp_by_slot_warp = {}
    assigned_warp_slot_group_names = set()

    def static_reachable_regions_from(region, allowed_regions, check_state=None):
        reachable_regions = set()
        check_regions = [region]
        while check_regions:
            check_region = check_regions.pop()
            if check_region in reachable_regions or check_region not in allowed_regions:
                continue
            reachable_regions.add(check_region)
            for exit in check_region.exits:
                if (exit in shuffleable_warp_set or exit.connected_region is None
                        or not getattr(exit, "group_for_mapping", True)):
                    continue
                if check_state is not None and not exit.access_rule(check_state):
                    continue
                if exit.connected_region not in reachable_regions:
                    check_regions.append(exit.connected_region)
        return reachable_regions

    def assign_replacement_warps(slot_group, entry_slot_warps=None):
        if slot_group["name"] in assigned_warp_slot_group_names:
            return
        replacement_group = replacement_group_by_slot_group[slot_group["name"]]
        entry_slot_warps = [warp for warp in (entry_slot_warps or []) if warp in slot_group["warps"]]
        replacement_warps = [
            warp for warp in replacement_group["warps"]
            if warp not in pinned_replacement_warp_by_slot_warp.values()
        ]
        slot_warps = []
        for slot_warp in slot_group["warps"]:
            pinned_replacement_warp = pinned_replacement_warp_by_slot_warp.get(slot_warp)
            if pinned_replacement_warp is None:
                slot_warps.append(slot_warp)
                continue
            if pinned_replacement_warp not in replacement_group["warps"]:
                raise DoorShuffleException(
                    f"Mapped door shuffle pinned {slot_warp.name} to a warp outside its replacement group."
                )
            replacement_warp_by_slot_warp[slot_warp] = pinned_replacement_warp

        entry_reachable_warps = None
        if state is not None and entry_slot_warps:
            progress_slot_warps = [
                slot_warp for slot_warp in slot_group["warps"]
                if slot_warp not in entry_slot_warps and slot_group_has_unreached_exit(slot_group, slot_warp)
            ]
            selected_entry = None
            selected_reachable_warps = []
            selected_reachable_region_count = -1
            for entry_slot_warp in entry_slot_warps:
                pinned_entry = pinned_replacement_warp_by_slot_warp.get(entry_slot_warp)
                entry_candidates = [pinned_entry] if pinned_entry is not None else replacement_warps
                for replacement_warp in entry_candidates:
                    reachable_regions = static_reachable_regions_from(
                        replacement_warp.parent_region, group_static_regions(replacement_group), state)
                    reachable_warps = [
                        warp for warp in replacement_warps
                        if warp is not replacement_warp and warp.parent_region in reachable_regions
                    ]
                    if (len(reachable_warps) > len(selected_reachable_warps)
                            or (len(reachable_warps) == len(selected_reachable_warps)
                                and len(reachable_regions) > selected_reachable_region_count)):
                        selected_entry = (entry_slot_warp, replacement_warp)
                        selected_reachable_warps = reachable_warps
                        selected_reachable_region_count = len(reachable_regions)
            if selected_entry is not None:
                entry_slot_warp, replacement_warp = selected_entry
                replacement_warp_by_slot_warp[entry_slot_warp] = replacement_warp
                if entry_slot_warp in slot_warps:
                    slot_warps.remove(entry_slot_warp)
                    replacement_warps.remove(replacement_warp)
                entry_reachable_warps = selected_reachable_warps

        if len(slot_warps) != len(replacement_warps):
            raise DoorShuffleException(
                f"Mapped door shuffle found mismatched remaining warp slots for group {slot_group['name']}."
            )

        if entry_reachable_warps is not None:
            progress_slot_warps = [
                slot_warp for slot_warp in slot_warps
                if slot_group_has_unreached_exit(slot_group, slot_warp)
            ]
            world.random.shuffle(progress_slot_warps)
            for slot_warp in progress_slot_warps:
                reachable_replacements = [
                    warp for warp in replacement_warps
                    if warp in entry_reachable_warps
                ]
                if not reachable_replacements:
                    break
                replacement_warp = world.random.choice(reachable_replacements)
                replacement_warp_by_slot_warp[slot_warp] = replacement_warp
                slot_warps.remove(slot_warp)
                replacement_warps.remove(replacement_warp)

        world.random.shuffle(replacement_warps)
        for slot_warp, replacement_warp in zip(slot_warps, replacement_warps):
            replacement_warp_by_slot_warp[slot_warp] = replacement_warp
        assigned_warp_slot_group_names.add(slot_group["name"])

    def connect_available_edges():
        for exterior_warp, slot_warp in exterior_slot_warps.items():
            if exterior_warp in ignored_forced_exterior_warps:
                continue
            if slot_warp not in replacement_warp_by_slot_warp:
                continue
            reconnect_mapped_warp(exterior_warp, replacement_warp_by_slot_warp[slot_warp])

        for slot_warp, source_warp in list(replacement_warp_by_slot_warp.items()):
            if source_warp in ignored_forced_replacement_warps:
                continue
            destination_slot_warp = vanilla_destination_warps[slot_warp]
            if destination_slot_warp in replacement_warp_by_slot_warp:
                reconnect_mapped_warp(source_warp, replacement_warp_by_slot_warp[destination_slot_warp])
            elif destination_slot_warp in group_by_warp:
                continue
            else:
                reconnect_mapped_warp(source_warp, destination_slot_warp)
                if (destination_slot_warp in exterior_warp_set
                        and destination_slot_warp not in ignored_forced_exterior_warps
                        and is_vanilla_reciprocal_warp(slot_warp, destination_slot_warp)):
                    reconnect_mapped_warp(destination_slot_warp, source_warp)

    if state is None:
        for bucket in region_group_buckets.values():
            remaining_slots = [
                region_group for region_group in bucket
                if region_group["name"] not in replacement_group_by_slot_group
            ]
            remaining_replacements = [
                region_group for region_group in bucket
                if region_group["name"] not in slot_group_by_replacement_group
            ]
            if len(remaining_slots) != len(remaining_replacements):
                raise DoorShuffleException(
                    "Mapped door shuffle found an unequal number of open slots and replacement groups."
                )
            world.random.shuffle(remaining_replacements)
            for slot_group, replacement_group in zip(remaining_slots, remaining_replacements):
                assign_replacement_group(slot_group, replacement_group)

        for slot_group in region_groups:
            assign_replacement_warps(slot_group)
        connect_available_edges()
    else:
        player = world.player
        groups_by_name = {region_group["name"]: region_group for region_group in region_groups}

        def update_state(check_state):
            check_state.update_reachable_regions(player)
            check_state.sweep_for_advancements(locations=event_locations)

        def slot_source_warp_can_reach(warp, check_state):
            if warp.connected_region is not None:
                return warp.can_reach(check_state)
            if ("Elevator" in warp.parent_region.name and (
                    (check_state.multiworld.worlds[warp.player].options.all_elevators_locked
                     or "Rocket Hideout" in warp.parent_region.name)
                    and not check_state.has("Lift Key", warp.player))):
                return False
            return warp.parent_region.can_reach(check_state)

        initial_entry_slot_warps = set()
        if allow_reachable_source_warps_as_entries:
            update_state(state)
            initial_entry_slot_warps = {
                slot_warp for region_group in region_groups for slot_warp in region_group["warps"]
                if slot_source_warp_can_reach(slot_warp, state)
            }

        def reachable_entry_slot_warps(slot_group, check_state):
            entry_slot_warps = []
            if allow_reachable_source_warps_as_entries:
                for slot_warp in slot_group["warps"]:
                    if slot_warp in initial_entry_slot_warps:
                        entry_slot_warps.append(slot_warp)
            for exterior_warp, slot_warp in exterior_slot_warps.items():
                if group_by_warp.get(slot_warp) is slot_group and slot_source_warp_can_reach(exterior_warp, check_state):
                    entry_slot_warps.append(slot_warp)

            for source_slot_warp, destination_slot_warp in vanilla_destination_warps.items():
                if group_by_warp.get(destination_slot_warp) is not slot_group:
                    continue
                source_warp = replacement_warp_by_slot_warp.get(source_slot_warp)
                if source_warp is not None and slot_source_warp_can_reach(source_warp, check_state):
                    entry_slot_warps.append(destination_slot_warp)
            return entry_slot_warps

        def slot_group_has_reachable_entry(slot_group, check_state):
            return bool(reachable_entry_slot_warps(slot_group, check_state))

        def reachable_slot_groups(check_state):
            return [
                region_group for region_group in region_groups
                if (region_group["name"] not in replacement_group_by_slot_group
                    and slot_group_has_reachable_entry(region_group, check_state))
            ]

        def event_item_opens_reachable_slot(item):
            state_copy = state.copy()
            state_copy.collect(item, True)
            update_state(state_copy)
            return len(reachable_slot_groups(state_copy)) > len(reachable_slot_groups(state))

        def slot_group_has_unreached_exit(slot_group, only_slot_warp=None):
            slot_warps = [only_slot_warp] if only_slot_warp is not None else slot_group["warps"]
            for check_slot_warp in slot_warps:
                destination_slot_warp = vanilla_destination_warps[check_slot_warp]
                destination_group = group_by_warp.get(destination_slot_warp)
                if (destination_group is not None
                        and (destination_group["name"] not in replacement_group_by_slot_group
                             or not destination_group_is_reachable(destination_group))):
                    return True
                if (destination_group is None
                        and not destination_slot_warp.can_reach(state)):
                    return True
            return False

        def destination_group_is_reachable(slot_group):
            replacement_group = replacement_group_by_slot_group[slot_group["name"]]
            required_regions = {
                region for region in group_static_regions(replacement_group)
                if (region in required_location_regions
                    or any(location.item and location.item.name in relevant_events for location in region.locations))
            }
            if required_regions:
                return all(region.can_reach(state) for region in required_regions)
            return any(region.can_reach(state) for region in group_static_regions(replacement_group))

        def group_has_relevant_event(region_group):
            for region in group_static_regions(region_group):
                for location in region.locations:
                    if location.item and location.item.name in relevant_events:
                        return True
            return False

        def group_has_frontier_event(region_group):
            for region in group_static_regions(region_group):
                for location in region.locations:
                    if (location.item and location.item.name in relevant_events
                            and event_item_opens_reachable_slot(location.item)):
                        return True
            return False

        update_state(state)

        search_work = 0

        def spend_search_work():
            nonlocal search_work
            search_work += 1
            if search_work > MAPPED_DOOR_SHUFFLE_WORK_LIMIT:
                remaining = sorted(group["name"] for group in region_groups
                                   if group["name"] not in slot_group_by_replacement_group)
                missing_events = sorted(location.name for location in event_locations
                                        if location.item and location.item.name in relevant_events
                                        and not location.can_reach(state))
                raise MappedDoorShuffleSearchExhausted(
                    f"Mapped door shuffle search work limit ({MAPPED_DOOR_SHUFFLE_WORK_LIMIT}) exhausted; "
                    "this does not prove that no valid layout exists. "
                    f"Region seed: {world.region_seed}; "
                    f"placed groups: {len(replacement_group_by_slot_group)}/{len(region_groups)}; "
                    f"unplaced groups: {remaining}; unreachable events: {missing_events}"
                )

        def distinct_door_assignments(warps):
            # Destinations mutually reachable through fixed passages are
            # interchangeable. Keep one physical assignment per access pattern.
            by_region = {}
            for warp in warps:
                access = frozenset(static_reachable_regions_from(
                    warp.parent_region, group_static_regions(group_by_warp[warp]), state))
                by_region.setdefault(access, []).append(warp)
            arrangement = []
            preferred = tuple(warps)
            # One-way replacements are allowed; the completed layout's
            # reachability, not the original room's routes, decides validity.
            yield preferred

            def visit():
                spend_search_work()
                if len(arrangement) == len(warps):
                    if tuple(arrangement) != preferred:
                        yield tuple(arrangement)
                    return
                for choices in by_region.values():
                    if choices:
                        warp = choices.pop(0)
                        arrangement.append(warp)
                        yield from visit()
                        arrangement.pop()
                        choices.insert(0, warp)

            yield from visit()

        base_state = state.copy()
        graph_warps = list(dict.fromkeys([*destination_warps, *shuffleable_warps, *exterior_warps]))

        def snapshot():
            return (
                replacement_group_by_slot_group.copy(),
                slot_group_by_replacement_group.copy(),
                replacement_warp_by_slot_warp.copy(),
                assigned_warp_slot_group_names.copy(),
                [(warp, warp.connected_region, warp.target) for warp in graph_warps],
                state.copy(),
                [(region, region.entrances.copy()) for region in world.multiworld.get_regions(world.player)],
            )

        def restore(saved):
            nonlocal state
            groups, slots, warps, assigned, edges, saved_state, incoming = saved
            replacement_group_by_slot_group.clear()
            replacement_group_by_slot_group.update(groups)
            slot_group_by_replacement_group.clear()
            slot_group_by_replacement_group.update(slots)
            replacement_warp_by_slot_warp.clear()
            replacement_warp_by_slot_warp.update(warps)
            assigned_warp_slot_group_names.clear()
            assigned_warp_slot_group_names.update(assigned)
            for warp, _, _ in edges:
                if warp.connected_region is not None and warp in warp.connected_region.entrances:
                    warp.connected_region.entrances.remove(warp)
            for warp, region, target in edges:
                warp.connected_region = region
                warp.target = target
                if region is not None:
                    region.entrances.append(warp)
            for region, entrances in incoming:
                region.entrances[:] = entrances
            state = saved_state.copy()

        failed_states = {}
        conflict_slots = set()
        deepest_failure = [-1, (), ()]
        static_access = {
            warp: static_reachable_regions_from(warp.parent_region, group_static_regions(group))
            for group in region_groups for warp in group["warps"]
        }
        incoming_slots = set(vanilla_destination_warps.values()) | set(exterior_slot_warps.values())
        incoming_slots.update(initial_entry_slot_warps)

        # Even rooms with unrestricted internal travel cannot repair a sealed
        # component of positions created by the forced-door setup.
        position_edges = {group["name"]: set() for group in region_groups}
        for group in region_groups:
            for warp in group["warps"]:
                destination = vanilla_destination_warps[warp]
                if destination in group_by_warp:
                    position_edges[group["name"]].add(group_by_warp[destination]["name"])
        for group in region_groups:
            external_targets = {
                edge.connected_region for source in region_groups
                if count_shuffleable_warps(source) == count_shuffleable_warps(group)
                for region in group_static_regions(source) for edge in region.exits
                if edge not in shuffleable_warp_set
                and edge.connected_region is not None
                and edge.connected_region not in group_static_regions(source)
            }
            target_sizes = {count_shuffleable_warps(owner) for owner in region_groups
                            if group_static_regions(owner) & external_targets}
            position_edges[group["name"]].update(
                owner["name"] for owner in region_groups
                if count_shuffleable_warps(owner) in target_sizes)
        position_roots = {group_by_warp[warp]["name"] for warp in initial_entry_slot_warps}
        position_roots.update(group_by_warp[warp]["name"] for warp in exterior_slot_warps.values())
        position_roots.update(group["name"] for group in region_groups
                              if any(edge.parent_region.name == "Menu"
                                     for region in group_static_regions(group) for edge in region.entrances))
        validate_mapped_position_graph(position_edges, position_roots)

        def completion_can_reach_required_regions():
            # Give unfinished positions every same-sized replacement at once.
            # This graph is deliberately more permissive than any real finish.
            remaining_ports = {}
            remaining_slots = {}
            for group in region_groups:
                size = count_shuffleable_warps(group)
                if group["name"] not in slot_group_by_replacement_group:
                    remaining_ports.setdefault(size, []).extend(group["warps"])
                if group["name"] not in replacement_group_by_slot_group:
                    remaining_slots.setdefault(size, []).extend(group["warps"])

            def targets(slot):
                if slot in replacement_warp_by_slot_warp:
                    return {replacement_warp_by_slot_warp[slot].parent_region}
                if slot in group_by_warp:
                    return {warp.parent_region for warp in remaining_ports.get(
                        count_shuffleable_warps(group_by_warp[slot]), ())}
                return {slot.parent_region}

            virtual = {}
            for exterior, slot in exterior_slot_warps.items():
                if exterior not in ignored_forced_exterior_warps:
                    virtual[exterior] = targets(slot)
            for slot, source in replacement_warp_by_slot_warp.items():
                if source not in ignored_forced_replacement_warps:
                    virtual[source] = targets(vanilla_destination_warps[slot])
            for size, slots in remaining_slots.items():
                possible = set()
                for slot in slots:
                    possible.update(targets(vanilla_destination_warps[slot]))
                for source in remaining_ports[size]:
                    virtual[source] = possible
            reached = set()
            pending = [world.multiworld.get_region("Menu", player)]
            while pending:
                region = pending.pop()
                if region in reached:
                    continue
                reached.add(region)
                for edge in region.exits:
                    if edge in virtual:
                        pending.extend(virtual[edge])
                    elif edge.connected_region is not None:
                        pending.append(edge.connected_region)
            required_regions = required_location_regions | {
                warp.parent_region for group in region_groups for warp in group["warps"]
            }
            if required_regions.issubset(reached):
                return None
            return set(replacement_group_by_slot_group)

        def failure_dependencies():
            def has_uncollected_event(group):
                return any(
                    location.item and location.item.name in relevant_events
                    and location not in state.advancements
                    for region in group_static_regions(group) for location in region.locations
                )

            remaining_event_sizes = {
                count_shuffleable_warps(group) for group in region_groups
                if group["name"] not in slot_group_by_replacement_group and has_uncollected_event(group)
            }
            dependencies = set()
            for name, group in replacement_group_by_slot_group.items():
                reachable = {region for region in group_static_regions(group) if region.can_reach(state)}
                partially_reachable = bool(reachable) and (
                    any(warp.parent_region not in reachable for warp in group["warps"])
                    or bool((required_location_regions & group_static_regions(group)) - reachable)
                )
                if (partially_reachable or has_uncollected_event(group)
                        or count_shuffleable_warps(group) in remaining_event_sizes):
                    dependencies.add(name)
            if dependencies:
                return dependencies
            # All placed events are already available. Moving a one-door room
            # with no fixed onward route cannot add access to the blocked area.
            return {
                name for name, group in replacement_group_by_slot_group.items()
                if (count_shuffleable_warps(group) > 1
                    or any(location.item and location.item.advancement
                           and location not in state.advancements
                           for region in group_static_regions(group) for location in region.locations)
                    or any(edge not in shuffleable_warp_set
                           and edge.connected_region is not None
                           and edge.connected_region not in group_static_regions(group)
                           for region in group_static_regions(group) for edge in region.exits))
            }

        def search():
            nonlocal state, conflict_slots
            spend_search_work()
            signature = (
                tuple(sorted((name, group["name"]) for name, group in replacement_group_by_slot_group.items())),
                tuple(sorted((warp.name, target.name) for warp, target in replacement_warp_by_slot_warp.items())),
            )
            if signature in failed_states:
                conflict_slots = set(failed_states[signature])
                return False
            state = base_state.copy()
            state.reachable_regions[world.player].clear()
            state.blocked_connections[world.player].clear()
            state.stale[world.player] = True
            update_state(state)
            completion_conflict = completion_can_reach_required_regions()
            if completion_conflict is not None:
                conflict_slots = completion_conflict
                failed_states[signature] = frozenset(conflict_slots)
                return False
            if len(replacement_group_by_slot_group) == len(region_groups):
                try:
                    validate_mapped_door_shuffle_accessibility(world.multiworld, world.player)
                except DoorShuffleException:
                    conflict_slots = failure_dependencies()
                    return False
                events_reachable = all(
                    location.can_reach(state) for location in event_locations
                    if location.item and location.item.name in relevant_events
                )
                if not events_reachable:
                    conflict_slots = failure_dependencies()
                return events_reachable

            open_groups = reachable_slot_groups(state)
            world.random.shuffle(open_groups)
            available_by_size = {
                size: [group for group in bucket
                       if group["name"] not in slot_group_by_replacement_group]
                for size, bucket in region_group_buckets.items()
            }
            # An ordinary one-door room cannot extend the frontier. If every
            # possible next room is such a dead end, closed slots cannot open.
            def affects_frontier(group):
                regions = group_static_regions(group)
                return (count_shuffleable_warps(group) > 1
                        or any(location.item and location.item.advancement
                               for region in regions for location in region.locations)
                        or any(edge not in shuffleable_warp_set
                               and edge.connected_region is not None
                               and edge.connected_region not in regions
                               for region in regions for edge in region.exits))

            open_names = {group["name"] for group in open_groups}
            closed_slots = any(group["name"] not in replacement_group_by_slot_group
                               and group["name"] not in open_names for group in region_groups)
            if closed_slots and not any(
                    affects_frontier(group)
                    for slot in open_groups
                    for group in available_by_size[count_shuffleable_warps(slot)]):
                conflict_slots = {name for name, group in replacement_group_by_slot_group.items()
                                  if affects_frontier(group)}
                failed_states[signature] = frozenset(conflict_slots)
                return False
            open_groups.sort(key=lambda group: -count_shuffleable_warps(group))
            for slot in open_groups[:1]:
                candidates = available_by_size[count_shuffleable_warps(slot)].copy()
                world.random.shuffle(candidates)
                candidates.sort(key=lambda group: (
                    not group_has_frontier_event(group), not group_has_relevant_event(group)))
                for group in candidates:
                    saved = snapshot()
                    assign_replacement_group(slot, group)
                    entry_slots = reachable_entry_slot_warps(slot, state)
                    assign_replacement_warps(slot, entry_slots)
                    preferred = [replacement_warp_by_slot_warp[w] for w in slot["warps"]]
                    free_slots = [w for w in slot["warps"] if w not in pinned_replacement_warp_by_slot_warp]
                    free_warps = [replacement_warp_by_slot_warp[w] for w in free_slots]
                    required_regions = {
                        region for region in group_static_regions(group)
                        if (region in required_location_regions
                            or any(location.item and location.item.name in relevant_events
                                   for location in region.locations))
                    }
                    # Try the strategic assignment first, then every alternative.
                    for assignment in distinct_door_assignments(free_warps):
                        for warp, target in zip(slot["warps"], preferred):
                            replacement_warp_by_slot_warp[warp] = target
                        for warp, target in zip(free_slots, assignment):
                            replacement_warp_by_slot_warp[warp] = target
                        accessible_regions = set()
                        possible_required_access = set()
                        for entry in slot["warps"]:
                            if entry in incoming_slots:
                                possible_required_access.update(
                                    static_access[replacement_warp_by_slot_warp[entry]])
                        possible_required_access.update(
                            region for region in group_static_regions(group) if region.can_reach(state))
                        if not required_regions.issubset(possible_required_access):
                            continue
                        for entry in entry_slots:
                            accessible_regions.update(static_reachable_regions_from(
                                replacement_warp_by_slot_warp[entry].parent_region,
                                group_static_regions(group)))
                        if (len(set(entry_slots)) == len(slot["warps"])
                                and not required_regions.issubset(accessible_regions)):
                            continue
                        connect_available_edges()
                        if search():
                            return True
                        restore(saved)
                        if slot["name"] not in conflict_slots:
                            return False
                        assign_replacement_group(slot, group)
                        assigned_warp_slot_group_names.add(slot["name"])
                    restore(saved)
            conflict_slots = failure_dependencies()
            failed_states[signature] = frozenset(conflict_slots)
            if len(replacement_group_by_slot_group) > deepest_failure[0]:
                deepest_failure[:] = [
                    len(replacement_group_by_slot_group),
                    sorted(group["name"] for group in region_groups
                           if group["name"] not in replacement_group_by_slot_group),
                    sorted(group["name"] for group in region_groups
                           if group["name"] not in slot_group_by_replacement_group),
                ]
            return False

        fixed_slots = list(replacement_group_by_slot_group)

        def search_fixed_slots(index):
            nonlocal state
            spend_search_work()
            if index == len(fixed_slots):
                return search()
            slot = groups_by_name[fixed_slots[index]]
            saved = snapshot()
            entries = reachable_entry_slot_warps(slot, state)
            assign_replacement_warps(slot, entries)
            preferred = {warp: replacement_warp_by_slot_warp[warp] for warp in slot["warps"]}
            free = [warp for warp in slot["warps"] if warp not in pinned_replacement_warp_by_slot_warp]
            for assignment in distinct_door_assignments([preferred[warp] for warp in free]):
                replacement_warp_by_slot_warp.update(preferred)
                replacement_warp_by_slot_warp.update(zip(free, assignment))
                assigned_warp_slot_group_names.add(slot["name"])
                connect_available_edges()
                state = base_state.copy()
                state.reachable_regions[world.player].clear()
                state.blocked_connections[world.player].clear()
                state.stale[world.player] = True
                update_state(state)
                if search_fixed_slots(index + 1):
                    return True
                restore(saved)
                if slot["name"] not in conflict_slots:
                    return False
            restore(saved)
            return False

        if not search_fixed_slots(0):
            raise DoorShuffleException(
                "Mapped door shuffle exhausted all reachable placements. "
                f"Unfilled slots: {deepest_failure[1]}; unplaced groups: {deepest_failure[2]}"
            )

        for slot_group in region_groups:
            assign_replacement_warps(slot_group)
        connect_available_edges()

    for slot_warp in shuffleable_warps:
        source_warp = replacement_warp_by_slot_warp[slot_warp]
        if source_warp in ignored_forced_replacement_warps:
            continue
        destination_slot_warp = vanilla_destination_warps[slot_warp]
        if destination_slot_warp in replacement_warp_by_slot_warp:
            reconnect_mapped_warp(source_warp, replacement_warp_by_slot_warp[destination_slot_warp])
        else:
            reconnect_mapped_warp(source_warp, destination_slot_warp)
            if (destination_slot_warp in exterior_warp_set
                    and destination_slot_warp not in ignored_forced_exterior_warps
                    and is_vanilla_reciprocal_warp(slot_warp, destination_slot_warp)):
                reconnect_mapped_warp(destination_slot_warp, source_warp)

    unconnected_exterior_warps = [
        warp.name for warp in exterior_warps if warp.connected_region is None
    ]
    if unconnected_exterior_warps:
        raise DoorShuffleException(f"Mapped door shuffle left exterior warps unconnected: "
                                   f"{sorted(unconnected_exterior_warps)}")
    validate_mapped_region_groups(region_groups, shuffleable_warps, region_group_buckets, require_connected=True)

    if state is not None:
        state.update_reachable_regions(world.player)
        state.sweep_for_advancements(locations=event_locations)
        inaccessible_events = [
            location.name for location in event_locations
            if (location.item and location.item.name in relevant_events
                and not location.can_reach(state))
        ]
        if inaccessible_events:
            raise DoorShuffleException(
                f"Mapped door shuffle left relevant events unreachable: {sorted(inaccessible_events)}"
            )

    world.mapped_door_shuffle_spoiler = sorted(
        (slot_group_name, replacement_group["name"])
        for slot_group_name, replacement_group in replacement_group_by_slot_group.items())


def connect_mapped_region_groups_by_bucket(world, region_groups, shuffleable_warps, destination_warps=None,
                                           group_has_unconnected_exit=None):
    region_group_buckets = bucket_region_groups_by_warp_count(region_groups)
    validate_mapped_region_groups(region_groups, shuffleable_warps, region_group_buckets)
    vanilla_destination_warps = get_vanilla_destination_warps(shuffleable_warps, destination_warps or shuffleable_warps)

    vanilla_group_names = set()
    if group_has_unconnected_exit is not None:
        groups_by_name = {region_group["name"]: region_group for region_group in region_groups}
        groups_by_warp = {
            warp: region_group["name"]
            for region_group in region_groups
            for warp in region_group["warps"]
        }
        while True:
            changed = False
            for region_group_name in list(vanilla_group_names):
                for warp in groups_by_name[region_group_name]["warps"]:
                    destination_group_name = groups_by_warp.get(vanilla_destination_warps[warp])
                    if destination_group_name is not None and destination_group_name not in vanilla_group_names:
                        vanilla_group_names.add(destination_group_name)
                        changed = True
            for bucket in region_group_buckets.values():
                remaining_groups = [
                    region_group for region_group in bucket
                    if region_group["name"] not in vanilla_group_names
                ]
                groups_with_exit = [
                    region_group for region_group in remaining_groups
                    if group_has_unconnected_exit(region_group)
                ]
                dead_end_groups = [
                    region_group for region_group in remaining_groups
                    if region_group not in groups_with_exit
                ]
                world.random.shuffle(groups_with_exit)
                world.random.shuffle(dead_end_groups)
                while len(dead_end_groups) > len(groups_with_exit):
                    vanilla_group_names.add(dead_end_groups.pop()["name"])
                    changed = True
                if (len(groups_with_exit) + len(dead_end_groups)) % 2:
                    vanilla_group_names.add((dead_end_groups or groups_with_exit).pop()["name"])
                    changed = True
            if not changed:
                break

        for region_group_name in vanilla_group_names:
            region_group = groups_by_name[region_group_name]
            connect_mapped_region_group_directed(world, region_group, region_group, vanilla_destination_warps)

    for bucket in region_group_buckets.values():
        remaining_groups = [
            region_group for region_group in bucket
            if region_group["name"] not in vanilla_group_names
        ]
        if group_has_unconnected_exit is not None:
            groups_with_exit = [
                region_group for region_group in remaining_groups
                if group_has_unconnected_exit(region_group)
            ]
            dead_end_groups = [
                region_group for region_group in remaining_groups
                if region_group not in groups_with_exit
            ]
            world.random.shuffle(groups_with_exit)
            world.random.shuffle(dead_end_groups)
            while dead_end_groups:
                connect_mapped_region_groups_bidirectional(world, dead_end_groups.pop(), groups_with_exit.pop())
            remaining_groups = groups_with_exit

        world.random.shuffle(remaining_groups)
        if len(remaining_groups) % 2:
            unmatched_group = remaining_groups.pop()
            connect_mapped_region_group_directed(world, unmatched_group, unmatched_group, vanilla_destination_warps)
        while remaining_groups:
            connect_mapped_region_groups_bidirectional(world, remaining_groups.pop(), remaining_groups.pop())

    validate_mapped_region_groups(region_groups, shuffleable_warps, region_group_buckets, require_connected=True)


def door_shuffle(world, multiworld, player, badges, badge_locs):
    internal_warp_shuffle_modes = ("full", "mapped", "insanity", "insanity_mapped", "decoupled")
    full_interior_pool_modes = ("full", "mapped")
    all_warps_pool_modes = ("insanity", "insanity_mapped", "decoupled")
    mapped_region_group_modes = ("mapped", "insanity_mapped")
    interior_style_fill_modes = ("interiors", *full_interior_pool_modes)

    world.mapped_door_shuffle_spoiler = []
    entrances = []
    full_interiors = []
    for region_name, region_entrances in world.warp_data.items():
        region = multiworld.get_region(region_name, player)
        for entrance_data in region_entrances:
            shuffle = True
            interior = False
            if not outdoor_map(region.name) and not outdoor_map(entrance_data['to']['map']):
                if world.options.door_shuffle not in internal_warp_shuffle_modes:
                    shuffle = False
                interior = True
            if world.options.door_shuffle == "simple":
                if sorted([entrance_data['to']['map'], region.name]) == ["Celadon Game Corner-Hidden Stairs",
                                                                         "Rocket Hideout B1F"]:
                    shuffle = True
                elif sorted([entrance_data['to']['map'], region.name]) == ["Celadon City", "Celadon Game Corner"]:
                    shuffle = False
            if (f"{region.name} to {entrance_data['to']['map']}" if "name" not in entrance_data else
                    entrance_data["name"]) in silph_co_warps + saffron_gym_warps:
                if world.options.warp_tile_shuffle:
                    shuffle = True
                    if world.options.warp_tile_shuffle == "mixed" and world.options.door_shuffle in full_interior_pool_modes:
                        interior = True
                    else:
                        interior = False
                else:
                    shuffle = False
            elif not world.options.door_shuffle:
                shuffle = False
            if shuffle:
                entrance = PokemonRBWarp(player, f"{region.name} to {entrance_data['to']['map']}" if "name" not in
                                         entrance_data else entrance_data["name"], region, entrance_data["id"],
                                         entrance_data["address"], entrance_data["flags"] if "flags" in
                                         entrance_data else "")
                entrance.vanilla_target_region = entrance_data["to"]["map"]
                entrance.vanilla_target_warp_id = entrance_data["to"]["id"]
                if ((world.options.door_shuffle == "mapped" and not outdoor_map(region.name))
                        or (interior and world.options.door_shuffle in full_interior_pool_modes)):
                    full_interiors.append(entrance)
                else:
                    entrances.append(entrance)
                region.exits.append(entrance)
            else:
                connect(multiworld, player, region.name, entrance_data["to"]["map"], one_way=True,
                        name=entrance_data["name"] if "name" in entrance_data else None)

    all_warps = entrances + full_interiors
    mapped_interior_warps = []
    mapped_exterior_warps = []
    if world.options.door_shuffle == "mapped":
        mapped_static_forced_names = {door for pair in safari_zone_connections for door in pair}
        mapped_interior_warps = [
            entrance for entrance in full_interiors
            if entrance.name not in mapped_static_forced_names
        ]
        mapped_exterior_warps = [
            entrance for entrance in entrances
            if (not outdoor_map(entrance.vanilla_target_region)
                and entrance.name not in mapped_static_forced_names)
        ]
    forced_connections = set()
    one_way_forced_connections = set()
    available_entrance_names = {entrance.name for entrance in entrances + full_interiors}
    insanity_mapped_blocked_warps = set(entrances + full_interiors)
    mapped_blocked_warps = set(entrances + full_interiors)
    if world.options.warp_tile_shuffle == "shuffle":
        non_mixed_warp_tile_names = set(silph_co_warps + saffron_gym_warps)
        if world.options.door_shuffle == "insanity_mapped":
            insanity_mapped_blocked_warps = {
                warp for warp in insanity_mapped_blocked_warps
                if warp.name not in non_mixed_warp_tile_names
            }
        if world.options.door_shuffle == "mapped":
            mapped_blocked_warps = {
                warp for warp in mapped_blocked_warps
                if warp.name not in non_mixed_warp_tile_names
            }
            mapped_interior_warps = [
                warp for warp in mapped_interior_warps
                if warp.name not in non_mixed_warp_tile_names
            ]

    if world.options.door_shuffle:
        if world.options.door_shuffle in internal_warp_shuffle_modes:
            safari_zone_doors = [door for pair in safari_zone_connections for door in pair]
            safari_zone_doors.sort()
            order = ["Center", "East", "North", "West"]
            world.random.shuffle(order)
            usable_doors = ["Safari Zone Gate-N to Safari Zone Center-S"]
            for section in order:
                section_doors = [door for door in safari_zone_doors if door.startswith(f"Safari Zone {section}")]
                connect_door_a = world.random.choice(usable_doors)
                connect_door_b = world.random.choice(section_doors)
                usable_doors.remove(connect_door_a)
                section_doors.remove(connect_door_b)
                forced_connections.add((connect_door_a, connect_door_b))
                usable_doors += section_doors
                world.random.shuffle(usable_doors)
            while usable_doors:
                forced_connections.add((usable_doors.pop(), usable_doors.pop()))
        else:
            forced_connections.update(safari_zone_connections)

        usable_safe_rooms = safe_rooms.copy()

        if world.options.door_shuffle == "simple":
            forced_connections.update(simple_mandatory_connections)
        else:
            usable_safe_rooms += pokemarts
        if world.options.door_shuffle in internal_warp_shuffle_modes:
            forced_connections.update(full_mandatory_connections)
            if world.options.door_shuffle == "mapped":
                forced_connections.update({
                    ("Pokemon Mansion 1F-SE to Pokemon Mansion B1F",
                     "Pokemon Mansion B1F to Pokemon Mansion 1F-SE"),
                    ("Pokemon Mansion 1F to Pokemon Mansion 2F",
                     "Pokemon Mansion 2F to Pokemon Mansion 1F"),
                    ("Pokemon Mansion 2F to Pokemon Mansion 3F",
                     "Pokemon Mansion 3F to Pokemon Mansion 2F"),
                    ("Pokemon Mansion 2F to Pokemon Mansion 3F-SW",
                     "Pokemon Mansion 3F-SW to Pokemon Mansion 2F"),
                    ("Pokemon Mansion 2F-E to Pokemon Mansion 3F-SE",
                     "Pokemon Mansion 3F-SE to Pokemon Mansion 2F-E"),
                })
            else:
                r = world.random.randint(0, 3)
                if r == 2:
                    forced_connections.add(("Pokemon Mansion 1F-SE to Pokemon Mansion B1F",
                                            "Pokemon Mansion 3F-SE to Pokemon Mansion 2F-E"))
                    forced_connections.add(("Pokemon Mansion 2F to Pokemon Mansion 3F",
                                            world.random.choice(mansion_stair_destinations + mansion_dead_ends
                                                                     + ["Pokemon Mansion B1F to Pokemon Mansion 1F-SE"])))
                    if world.options.door_shuffle in full_interior_pool_modes:
                        forced_connections.add(("Pokemon Mansion 1F to Pokemon Mansion 2F",
                                                "Pokemon Mansion 3F to Pokemon Mansion 2F"))
                elif r == 3:
                    dead_end = world.random.randint(0, 1)
                    forced_connections.add(("Pokemon Mansion 3F-SE to Pokemon Mansion 2F-E",
                                            mansion_dead_ends[dead_end]))
                    forced_connections.add(("Pokemon Mansion 1F-SE to Pokemon Mansion B1F",
                                            "Pokemon Mansion B1F to Pokemon Mansion 1F-SE"))
                    forced_connections.add(("Pokemon Mansion 2F to Pokemon Mansion 3F",
                                            world.random.choice(mansion_stair_destinations
                                                                + [mansion_dead_ends[dead_end ^ 1]])))
                else:
                    forced_connections.add(("Pokemon Mansion 3F-SE to Pokemon Mansion 2F-E",
                                            mansion_dead_ends[r]))
                    forced_connections.add(("Pokemon Mansion 1F-SE to Pokemon Mansion B1F",
                                            mansion_dead_ends[r ^ 1]))
                    forced_connections.add(("Pokemon Mansion 2F to Pokemon Mansion 3F",
                                            world.random.choice(mansion_stair_destinations
                                                                     + ["Pokemon Mansion B1F to Pokemon Mansion 1F-SE"])))

            if world.options.door_shuffle in all_warps_pool_modes:
                usable_safe_rooms += insanity_safe_rooms

        usable_safe_rooms = [room for room in usable_safe_rooms if room in available_entrance_names]
        safe_rooms_sample = world.random.sample(usable_safe_rooms, 6)
        pallet_safe_room = safe_rooms_sample[-1]

        for a, b in zip(world.random.sample(["Pallet Town to Player's House 1F", "Pallet Town to Oak's Lab",
                                                  "Pallet Town to Rival's House"], 3), ["Oak's Lab to Pallet Town",
                                                  "Player's House 1F to Pallet Town", pallet_safe_room]):
            one_way_forced_connections.add((a, b))

        if world.options.door_shuffle == "decoupled":
            for a, b in zip(["Oak's Lab to Pallet Town", "Player's House 1F to Pallet Town", pallet_safe_room],
                            world.random.sample(["Pallet Town to Player's House 1F", "Pallet Town to Oak's Lab",
                                                      "Pallet Town to Rival's House"], 3)):
                one_way_forced_connections.add((a, b))

        for a, b in zip(safari_zone_houses, safe_rooms_sample):
            one_way_forced_connections.add((a, b))
        if world.options.door_shuffle == "decoupled":
            for a, b in zip(world.random.sample(safe_rooms_sample[:-1], len(safe_rooms_sample) - 1),
                            safari_zone_houses):
                one_way_forced_connections.add((a, b))

        if world.options.door_shuffle == "simple":
            # force Indigo Plateau Lobby to vanilla location on simple, otherwise shuffle with Pokemon Centers.
            for a, b in zip(world.random.sample(pokemon_center_entrances[0:-1], 11), pokemon_centers[0:-1]):
                forced_connections.add((a, b))
            forced_connections.add((pokemon_center_entrances[-1], pokemon_centers[-1]))
            forced_pokemarts = world.random.sample(pokemart_entrances, 8)
            for a, b in zip(forced_pokemarts, pokemarts):
                forced_connections.add((a, b))
        else:
            # Pokemon Centers must be reached from the Cities and Routes that have programmed coordinates for
            # fly / blackout warps. Rather than mess with those coordinates (besides in Pallet Town) or have players
            # warping outside an entrance that isn't the Pokemon Center, just always put Pokemon Centers at Pokemon
            # Center entrances
            for a, b in zip(world.random.sample(pokemon_center_entrances, 12), pokemon_centers):
                one_way_forced_connections.add((a, b))
            # Ensure a Pokemart is available at the beginning of the game
            if "Pokemart" not in pallet_safe_room:
                one_way_forced_connections.add((world.random.choice(initial_doors), world.random.choice(
                        [mart for mart in pokemarts if mart not in safe_rooms_sample])))

    if world.options.warp_tile_shuffle == "shuffle" or (world.options.warp_tile_shuffle == "mixed"
                                                        and world.options.door_shuffle
                                                        in ("off", "simple", "interiors")):
        warps = world.random.sample(silph_co_warps, len(silph_co_warps))
        # The only warp tiles never reachable from the stairs/elevators are the two 7F-NW warps (where the rival is)
        # and the final 11F-W warp. As long as the two 7F-NW warps aren't connected to each other, everything should
        # always be reachable.
        warps.sort(key=lambda i: 0 if i == "Silph Co 7F-NW to Silph Co 3F-C" else
                   2 if i == "Silph Co 7F-NW to Silph Co 11F-W" else 1)
        while warps:
            forced_connections.add((warps.pop(), warps.pop(),))

        # Shuffle Saffron Gym sections, then connect one warp from each section to the next.
        # Then connect the rest at random.
        warps = world.random.sample(saffron_gym_warps, len(saffron_gym_warps))
        solution = ["SW", "W", "NW", "N", "NE", "E", "SE"]
        world.random.shuffle(solution)
        solution = ["S"] + solution + ["C"]
        for i in range(len(solution) - 1):
            f, t = solution[i], solution[i + 1]
            fw = None
            tw = None
            for warp in warps:
                if fw is None and warp.split(" to ")[0].endswith(f"-{f}"):
                    fw = warp
                if tw is None and warp.split(" to ")[0].endswith(f"-{t}"):
                    tw = warp
                if fw is not None and tw is not None:
                    break
            warps.remove(fw)
            warps.remove(tw)
            forced_connections.add((fw, tw))
        while warps:
            forced_connections.add((warps.pop(), warps.pop(),))

    dc_destinations = None
    if world.options.door_shuffle == "decoupled":
        dc_destinations = entrances.copy()
        for pair in one_way_forced_connections:
            entrance_a = multiworld.get_entrance(pair[0], player)
            entrance_b = multiworld.get_entrance(pair[1], player)
            entrance_a.connect(entrance_b)
            entrances.remove(entrance_a)
            dc_destinations.remove(entrance_b)
    else:
        forced_connections.update(one_way_forced_connections)

    if world.options.door_shuffle in mapped_region_group_modes:
        vanilla_destination_warps = get_vanilla_destination_warps(all_warps, all_warps)
        forced_connection_partners = {}

        def add_forced_connection(entrance_a, entrance_b):
            assigned_partner = forced_connection_partners.get(entrance_a.name)
            if assigned_partner is not None and assigned_partner != entrance_b.name:
                raise DoorShuffleException(
                    f"Attempted to force {entrance_a.name} to connect to both "
                    f"{assigned_partner} and {entrance_b.name}."
                )
            assigned_partner = forced_connection_partners.get(entrance_b.name)
            if assigned_partner is not None and assigned_partner != entrance_a.name:
                raise DoorShuffleException(
                    f"Attempted to force {entrance_b.name} to connect to both "
                    f"{assigned_partner} and {entrance_a.name}."
                )
            forced_connection_partners[entrance_a.name] = entrance_b.name
            forced_connection_partners[entrance_b.name] = entrance_a.name
            forced_connections.add((entrance_a.name, entrance_b.name))

        for pair in list(forced_connections):
            entrance_a = multiworld.get_entrance(pair[0], player)
            entrance_b = multiworld.get_entrance(pair[1], player)
            add_forced_connection(entrance_a, entrance_b)

        # Rejoin displaced ends in the position graph, not in the physical
        # connections. Both ends remain available to the mapped search.
        for entrance in all_warps:
            if entrance.name in forced_connection_partners:
                continue
            destination = vanilla_destination_warps[entrance]
            if destination.name not in forced_connection_partners:
                continue
            visited = set()
            while destination.name in forced_connection_partners:
                if destination in visited:
                    raise DoorShuffleException("Cyclic forced door partner chain.")
                visited.add(destination)
                partner = multiworld.get_entrance(forced_connection_partners[destination.name], player)
                destination = vanilla_destination_warps[partner]
            if destination is not entrance:
                entrance.mapped_slot_destination = destination

    for pair in forced_connections:
        entrance_a = multiworld.get_entrance(pair[0], player)
        entrance_b = multiworld.get_entrance(pair[1], player)
        entrance_a.connect(entrance_b)
        entrance_b.connect(entrance_a)
        if world.options.door_shuffle == "insanity_mapped":
            insanity_mapped_blocked_warps.discard(entrance_a)
            insanity_mapped_blocked_warps.discard(entrance_b)
        if (world.options.door_shuffle == "mapped"
                and not outdoor_map(entrance_a.parent_region.name)
                and not outdoor_map(entrance_b.parent_region.name)):
            mapped_blocked_warps.discard(entrance_a)
            mapped_blocked_warps.discard(entrance_b)
        if entrance_a in entrances:
            entrances.remove(entrance_a)
        elif entrance_a in full_interiors:
            full_interiors.remove(entrance_a)
        else:
            raise DoorShuffleException("Attempted to force connection with entrance not in any entrance pool, likely because it tried to force an entrance to connect twice.")
        if entrance_b in entrances:
            entrances.remove(entrance_b)
        elif entrance_b in full_interiors:
            full_interiors.remove(entrance_b)
        else:
            raise DoorShuffleException("Attempted to force connection with entrance not in any entrance pool, likely because it tried to force an entrance to connect twice.")
        if world.options.door_shuffle == "decoupled":
            dc_destinations.remove(entrance_a)
            dc_destinations.remove(entrance_b)

    if world.options.door_shuffle == "simple":
        def connect_connecting_interiors(interior_exits, exterior_entrances):
            for interior, exterior in zip(interior_exits, exterior_entrances):
                for a, b in zip(interior, exterior):
                    entrance_a = multiworld.get_entrance(a, player)
                    if b is None:
                        # entrance_b = multiworld.get_entrance(entrances[0], player)
                        # should just be able to use the entrance_b from the previous link?
                        pass
                    else:
                        entrance_b = multiworld.get_entrance(b, player)
                        entrance_b.connect(entrance_a)
                        entrances.remove(entrance_b)
                    entrance_a.connect(entrance_b)
                    entrances.remove(entrance_a)

        def connect_interiors(interior_exits, exterior_entrances):
            for a, b in zip(interior_exits, exterior_entrances):
                if isinstance(a, list):
                    entrance_a = multiworld.get_entrance(a[0], player)
                else:
                    entrance_a = multiworld.get_entrance(a, player)
                entrance_b = multiworld.get_entrance(b, player)
                entrance_a.connect(entrance_b)
                entrance_b.connect(entrance_a)
                entrances.remove(entrance_b)
                entrances.remove(entrance_a)
                if isinstance(a, list):
                    entrance_a = multiworld.get_entrance(a[1], player)
                    entrance_a.connect(entrance_b)
                    entrances.remove(entrance_a)

        placed_connecting_interior_dungeons = safe_connecting_interior_dungeons + unsafe_connecting_interior_dungeons
        interior_dungeon_entrances = connecting_interior_dungeon_entrances.copy()

        placed_single_entrance_dungeons = dungeons.copy()
        single_entrance_dungeon_entrances = dungeon_entrances.copy()

        for i in range(2):
            if not world.random.randint(0, 2):
                placed_connecting_interior_dungeons.append(multi_purpose_dungeons[i])
                interior_dungeon_entrances.append([multi_purpose_dungeon_entrances[i], None])
            else:
                placed_single_entrance_dungeons.append(multi_purpose_dungeons[i])
                single_entrance_dungeon_entrances.append(multi_purpose_dungeon_entrances[i])

        world.random.shuffle(placed_connecting_interior_dungeons)
        while placed_connecting_interior_dungeons[0] in unsafe_connecting_interior_dungeons:
            world.random.shuffle(placed_connecting_interior_dungeons)
        connect_connecting_interiors(placed_connecting_interior_dungeons, interior_dungeon_entrances)
        dungeon_at_entrance = {
            entrance_pair[0]: dungeon
            for entrance_pair, dungeon in zip(interior_dungeon_entrances, placed_connecting_interior_dungeons)
        }

        interiors = connecting_interiors.copy()
        world.random.shuffle(interiors)
        while ((connecting_interiors[2] in (interiors[2], interiors[10], interiors[11])  # Dept Store at Dept Store
                                                                                         # or Rt 16 Gate S or N
                and (interiors[11] in connecting_interiors[13:17]  # Saffron Gate at Rt 16 Gate S
                     or interiors[12] in connecting_interiors[13:17]))  # Saffron Gate at Rt 18 Gate
                and interiors[15] in connecting_interiors[13:17]  # Saffron Gate at Rt 7 Gate
                and interiors[1] in connecting_interiors[13:17]  # Saffron Gate at Rt 7-8 Underground Path
                and (not world.options.tea) and world.fly_map != "Celadon City"
                and world.town_map_fly_map != "Celadon City"):
            world.random.shuffle(interiors)

        connect_connecting_interiors(interiors, connecting_interior_entrances)
        placed_gyms = gyms.copy()
        world.random.shuffle(placed_gyms)

        # Celadon Gym requires Cut access to reach the Gym Leader. There are some scenarios where its placement
        # could make badge placement impossible
        def celadon_gym_problem():
            # Badgesanity or no badges needed for HM moves means gyms can go anywhere
            if world.options.badgesanity or not world.options.badges_needed_for_hm_moves:
                return False

            # Celadon Gym in Pewter City and need one or more badges for Viridian City gym.
            # No gym leaders would be reachable.
            if gyms[3] == placed_gyms[0] and world.options.viridian_gym_condition > 0:
                return True

            # Celadon Gym not on Cinnabar Island or can access Viridian City gym with one badge
            if not gyms[3] == placed_gyms[6] and world.options.viridian_gym_condition > 1:
                return False

            # At this point we need to see if we can get beyond Pewter/Cinnabar with just one badge

            # Can get Fly access from Pewter City gym and fly beyond Pewter/Cinnabar
            if world.fly_map not in ("Pallet Town", "Viridian City", "Cinnabar Island",
                    "Indigo Plateau") and world.town_map_fly_map not in ("Pallet Town",
                    "Viridian City", "Cinnabar Island", "Indigo Plateau"):
                return False

            # Route 3 condition is boulder badge but Mt Moon entrance leads to safe dungeons or Rock Tunnel
            mt_moon_dungeon = dungeon_at_entrance["Route 4-W to Mt Moon 1F"]
            if (world.options.route_3_condition == "boulder_badge"
                    and mt_moon_dungeon not in (unsafe_connecting_interior_dungeons[0],
                                                unsafe_connecting_interior_dungeons[2])):
                return False

            # Route 3 condition is Defeat Brock and he is in Pewter City, or any other condition besides Boulder Badge.
            # Any badge can land in Pewter City, so the only problematic dungeon at Mt Moon is Seafoam Islands since
            # it requires two badges
            if (((world.options.route_3_condition == "defeat_brock" and gyms[0] == placed_gyms[0])
                    or world.options.route_3_condition not in ("defeat_brock", "boulder_badge"))
                    and mt_moon_dungeon != unsafe_connecting_interior_dungeons[0]):
                return False

            # If dungeon at Diglett's Cave does not require a badge, we can get Cut access and make it through
            if dungeon_at_entrance["Route 2-NE to Diglett's Cave Route 2"] in safe_connecting_interior_dungeons:
                return False

            # If dungeon at Seafoam Islands does not require a badge, we can get Surf access and make it through
            if dungeon_at_entrance["Route 20-IE to Seafoam Islands 1F"] in safe_connecting_interior_dungeons:
                return False

            # No apparent way to proceed, reshuffle
            return True

        # Also check for a very specific situation where Brock or vending machines are needed to access
        # Cerulean City, but they are placed in Cerulean City
        def cerulean_city_problem():
            rock_tunnel_dungeon = dungeon_at_entrance["Route 10-N to Rock Tunnel 1F-NE 1"]
            if (gyms[0] == placed_gyms[1]  # Pewter Gym in Cerulean City
                    and interiors[0] in connecting_interiors[13:17]  # Saffron Gate at Underground Path North South
                    and interiors[13] in connecting_interiors[13:17]  # Saffron Gate at Route 5 Saffron Gate
                    and multi_purpose_dungeons[0] == rock_tunnel_dungeon  # Mansion is not traversable backwards
                    and (not world.options.tea)
                    and world.options.route_3_condition == "defeat_brock"
                    and world.fly_map != "Cerulean City"
                    and world.town_map_fly_map != "Cerulean City"):
                return True
            return False

        while celadon_gym_problem() or cerulean_city_problem():
            world.random.shuffle(placed_gyms)

        connect_interiors(placed_gyms, gym_entrances)

        world.random.shuffle(placed_single_entrance_dungeons)
        while dungeons[4] == placed_single_entrance_dungeons[0]:  # Pokémon Tower at Silph Co
            world.random.shuffle(placed_single_entrance_dungeons)
        connect_interiors(placed_single_entrance_dungeons, single_entrance_dungeon_entrances)

        remaining_entrances = [entrance for entrance in entrances if outdoor_map(entrance.parent_region.name)]
        world.random.shuffle(remaining_entrances)
        remaining_interiors = [entrance for entrance in entrances if entrance not in remaining_entrances]
        for entrance_a, entrance_b in zip(remaining_entrances, remaining_interiors):
            entrance_a.connect(entrance_b)
            entrance_b.connect(entrance_a)
    elif world.options.door_shuffle:
        mapped_shuffleable_warps = []
        mapped_region_groups = []

        def search_for_exit(entrance, region, checked_regions):
            checked_regions.add(region)
            for exit_candidate in region.exits:
                if ((not exit_candidate.connected_region)
                        and exit_candidate in entrances and exit_candidate is not entrance):
                    return exit_candidate
            for entrance_candidate in region.entrances:
                if entrance_candidate.parent_region not in checked_regions:
                    found_exit = search_for_exit(entrance, entrance_candidate.parent_region, checked_regions)
                    if found_exit is not None:
                        return found_exit
            return None

        if world.options.door_shuffle in full_interior_pool_modes:
            if world.options.door_shuffle == "full":
                world.random.shuffle(full_interiors)

                while True:
                    for entrance_a in full_interiors:
                        if search_for_exit(entrance_a, entrance_a.parent_region, set()) is None:
                            for entrance_b in full_interiors:
                                if search_for_exit(entrance_b, entrance_b.parent_region, set()):
                                    entrance_a.connect(entrance_b)
                                    entrance_b.connect(entrance_a)
                                    # Yes, it removes from full_interiors while iterating through it, but it
                                    # immediately breaks out, from both loops.
                                    full_interiors.remove(entrance_a)
                                    full_interiors.remove(entrance_b)
                                    break
                            else:
                                raise DoorShuffleException(
                                    f"No non-dead end interior sections found in {world.game} door shuffle."
                                )
                            break
                    else:
                        break

                for entrance_a, entrance_b in zip(full_interiors[:len(full_interiors) // 2],
                                                  full_interiors[len(full_interiors) // 2:]):
                    entrance_a.connect(entrance_b)
                    entrance_b.connect(entrance_a)

            else:
                mapped_shuffleable_warps = full_interiors.copy()
                for exterior_warp in mapped_exterior_warps:
                    if exterior_warp.connected_region is None:
                        continue
                    replacement_warp = find_mapped_warp_by_region_and_id(
                        mapped_interior_warps, exterior_warp.connected_region, exterior_warp.target)
                    if replacement_warp is not None and replacement_warp not in mapped_shuffleable_warps:
                        mapped_shuffleable_warps.append(replacement_warp)
                region_groups = discover_mapped_region_groups(
                    multiworld, player, mapped_shuffleable_warps, mapped_blocked_warps,
                    include_outdoor_regions=False)
                mapped_region_groups = region_groups

            loop_out_interiors = []
            if world.options.door_shuffle != "mapped":
                world.random.shuffle(entrances)
                for entrance in reversed(entrances):
                    if loop_out_interiors and entrance in loop_out_interiors[0]:
                        continue
                    if not outdoor_map(entrance.parent_region.name):
                        found_exit = search_for_exit(entrance, entrance.parent_region, set())
                        if found_exit is None or (loop_out_interiors and (found_exit in loop_out_interiors[0]
                                                                          or entrance in loop_out_interiors[0])):
                            continue
                        loop_out_interiors.append([found_exit, entrance])
                        entrances.remove(entrance)

                        if len(loop_out_interiors) == 2:
                            break

        elif world.options.door_shuffle == "interiors":
            loop_out_interiors = [[multiworld.get_entrance(e[0], player), multiworld.get_entrance(e[1], player)] for e
                                  in world.random.sample(unsafe_connecting_interior_dungeons
                                                         + safe_connecting_interior_dungeons, 2)]
            entrances.remove(loop_out_interiors[0][1])
            entrances.remove(loop_out_interiors[1][1])
        if not world.options.badgesanity:
            world.random.shuffle(badges)
            while badges[3].name == "Cascade Badge" and world.options.badges_needed_for_hm_moves:
                world.random.shuffle(badges)
            for badge, loc in zip(badges, badge_locs):
                loc.place_locked_item(badge)

        state = multiworld.state.copy()
        state.allow_partial_entrances = True
        for item, data in item_table.items():
            if ((data.id or item in poke_data.pokemon_data)
                    and ItemClassification.progression in data.classification
                    and ("Badge" not in item or world.options.badgesanity)):
                state.collect(world.create_item(item))

        world.random.shuffle(entrances)
        reachable_entrances = []

        relevant_events = [
            "Boulder Badge",
            "Cascade Badge",
            "Thunder Badge",
            "Rainbow Badge",
            "Soul Badge",
            "Marsh Badge",
            "Volcano Badge",
            "Earth Badge",
            "Seafoam Exit Boulder",
            "Victory Road Boulder",
            "Silph Co Liberated",
        ]
        if world.options.door_shuffle in mapped_region_group_modes:
            relevant_events += [
                "Buy Poke Doll",
                "Game Corner",
                "Mt Moon Fossils",
                "Cinnabar Island",
                "Cinnabar Lab",
                "Fuji Saved",
                "Seafoam Boss Boulders",
            ]
        if world.options.robbed_house_officer:
            relevant_events.append("Help Bill")
        if not world.options.tea:
            relevant_events.append("Vending Machine Drinks")
        if world.options.route_3_condition == "defeat_brock":
            relevant_events.append("Defeat Brock")
        elif world.options.route_3_condition == "defeat_any_gym":
            relevant_events += [
                "Defeat Brock",
                "Defeat Misty",
                "Defeat Lt. Surge",
                "Defeat Erika",
                "Defeat Koga",
                "Defeat Sabrina",
                "Defeat Blaine",
                "Defeat Viridian Gym Giovanni",
            ]

        event_locations = multiworld.get_filled_locations(player)

        def adds_reachable_entrances(item):

            state_copy = state.copy()
            state_copy.collect(item, True)
            state_copy.sweep_for_advancements(locations=event_locations)
            new_reachable_entrances = len([entrance for entrance in entrances if entrance in reachable_entrances or
                                           entrance.parent_region.can_reach(state_copy)])
            return new_reachable_entrances > len(reachable_entrances)

        def dead_end(e):
            if e.can_reach(state):
                return True
            elif world.options.door_shuffle == "decoupled":
                # Any unreachable exit in decoupled is not a dead end
                return False
            region = e.parent_region
            check_warps = set()
            checked_regions = {region}
            check_warps.update(region.exits)
            check_warps.remove(e)
            for location in region.locations:
                if location.item and location.item.name in relevant_events and \
                                 adds_reachable_entrances(location.item):
                    return False
            while check_warps:
                warp = check_warps.pop()
                warp = warp
                if warp not in reachable_entrances:
                    # confirm warp is in entrances list to ensure it's not a loop-out interior
                    if warp.connected_region is None and warp in entrances:
                        return False
                    elif isinstance(warp, PokemonRBWarp) or warp.access_rule(state):
                        if warp.connected_region and warp.connected_region not in checked_regions:
                            checked_regions.add(warp.connected_region)
                            check_warps.update(warp.connected_region.exits)
                            for location in warp.connected_region.locations:
                                if (location.item and location.item.name in relevant_events and
                                        adds_reachable_entrances(location.item)):
                                    return False
            return True

        if world.options.door_shuffle == "mapped":
            connect_mapped_door_shuffle_region_groups(
                world, mapped_region_groups, mapped_shuffleable_warps, all_warps,
                mapped_exterior_warps, state, event_locations, relevant_events)
            entrances.clear()
            full_interiors.clear()

        starting_entrances = len(entrances)

        insanity_mapped_region_groups = []
        insanity_mapped_group_buckets = {}
        insanity_mapped_shuffleable_warps = []
        if world.options.door_shuffle == "insanity_mapped":
            insanity_mapped_shuffleable_warps = entrances.copy()
            insanity_mapped_region_groups = discover_mapped_region_groups(
                multiworld, player, entrances, insanity_mapped_blocked_warps, include_outdoor_regions=True)
            insanity_mapped_group_buckets = bucket_region_groups_by_warp_count(insanity_mapped_region_groups)
            validate_mapped_region_groups(insanity_mapped_region_groups, entrances, insanity_mapped_group_buckets)
            connect_mapped_door_shuffle_region_groups(
                world, insanity_mapped_region_groups, insanity_mapped_shuffleable_warps, all_warps,
                [], state, event_locations, relevant_events, allow_reachable_source_warps_as_entries=True)
            entrances.clear()
            full_interiors.clear()

        while entrances:
            state.update_reachable_regions(player)
            state.sweep_for_advancements(locations=event_locations)

            world.random.shuffle(entrances)

            if world.options.door_shuffle == "decoupled":
                world.random.shuffle(dc_destinations)
            else:
                entrances.sort(key=lambda e: e.name not in entrance_only)

            reachable_entrances = [entrance for entrance in entrances if entrance in reachable_entrances or
                                   entrance.parent_region.can_reach(state)]

            entrances.sort(key=lambda e: e in reachable_entrances)

            if not reachable_entrances:
                raise DoorShuffleException(f"Ran out of reachable entrances in {world.game}  door shuffle")

            entrance_a = reachable_entrances.pop(0)
            entrances.remove(entrance_a)

            is_outdoor_map = outdoor_map(entrance_a.parent_region.name)

            if world.options.door_shuffle in interior_style_fill_modes or len(entrances) != len(reachable_entrances):

                find_dead_end = False
                if (len(reachable_entrances) >
                        (1 if world.options.door_shuffle in all_warps_pool_modes else 8) and len(entrances)
                        <= (starting_entrances - 3)):
                    find_dead_end = True

                if (world.options.door_shuffle in interior_style_fill_modes and len(entrances) < 48
                        and not is_outdoor_map):
                    # Try to prevent a situation where the only remaining outdoor entrances are ones that cannot be
                    # reached except by connecting directly to it.
                    entrances.sort(key=lambda e: e.name not in unreachable_outdoor_entrances)
                    if entrances[0].name in unreachable_outdoor_entrances and len([entrance for entrance
                            in reachable_entrances if not outdoor_map(entrance.parent_region.name)]) > 1:
                        find_dead_end = True

                if world.options.door_shuffle == "decoupled":
                    destinations = dc_destinations
                elif world.options.door_shuffle in interior_style_fill_modes:
                    destinations = [entrance for entrance in entrances if outdoor_map(entrance.parent_region.name) is
                                    not is_outdoor_map]
                    if not destinations:
                        raise DoorShuffleException(f"Ran out of connectable destinations in {world.game}  door shuffle")
                else:
                    destinations = entrances

                destinations.sort(key=lambda e: e == entrance_a)
                for entrance in destinations:
                    if (dead_end(entrance) is find_dead_end and (world.options.door_shuffle != "decoupled"
                                                                 or entrance.parent_region.name.split("-")[0] !=
                                                                 entrance_a.parent_region.name.split("-")[0])):
                        entrance_b = entrance
                        destinations.remove(entrance)
                        break
                else:
                    entrance_b = destinations.pop(0)

                if world.options.door_shuffle in interior_style_fill_modes:
                    # on Interiors/Full, the destinations variable does not point to the entrances list, so we need to
                    # remove from that list here.
                    entrances.remove(entrance_b)
            else:
                # Everything is reachable. Just start connecting the rest of the doors at random.
                if world.options.door_shuffle == "decoupled":
                    entrance_b = dc_destinations.pop(0)
                else:
                    entrance_b = entrances.pop(0)

            entrance_a.connect(entrance_b)
            if world.options.door_shuffle != "decoupled":
                entrance_b.connect(entrance_a)

        if world.options.door_shuffle == "insanity_mapped":
            validate_mapped_region_groups(
                insanity_mapped_region_groups, insanity_mapped_shuffleable_warps,
                insanity_mapped_group_buckets, require_connected=True)
            world.mapped_door_shuffle_spoiler.sort()

        if world.options.door_shuffle in interior_style_fill_modes:
            for pair in loop_out_interiors:
                pair[1].connected_region = pair[0].connected_region
                pair[1].parent_region.entrances.append(pair[0])
                pair[1].target = pair[0].target

        if world.options.door_shuffle in mapped_region_group_modes:
            validate_mapped_door_shuffle_accessibility(multiworld, player)

    if world.options.door_shuffle:
        for region in multiworld.get_regions(player):
            checked_regions = {region}

            def check_region(region_to_check):
                if "Safari Zone" not in region_to_check.name and outdoor_map(region_to_check.name):
                    return True
                for entrance in region_to_check.entrances:
                    if entrance.parent_region not in checked_regions:
                        checked_regions.add(entrance.parent_region)
                        x = check_region(entrance.parent_region)
                        if x is True:
                            return entrance.name.split(" to ")[1].split("-")[0]
                        elif x is not None:
                            return x
                return None

            if region.name.split("-")[0] not in map_ids or ("Safari Zone" not in region.name and
                                                            outdoor_map(region.name)):
                region.entrance_hint = None
            else:
                region.entrance_hint = check_region(region)


def connect(multiworld: MultiWorld, player: int, source: str, target: str, rule: callable = lambda state: True,
            one_way=False, name=None, group_for_mapping=True):
    source_region = multiworld.get_region(source, player)
    target_region = multiworld.get_region(target, player)

    if name is None:
        name = source + " to " + target

    connection = Entrance(
        player,
        name,
        source_region
    )

    connection.access_rule = rule
    connection.group_for_mapping = group_for_mapping

    source_region.exits.append(connection)
    connection.connect(target_region)
    if not one_way:
        connect(multiworld, player, target, source, rule, True, group_for_mapping=group_for_mapping)


class PokemonRBWarp(Entrance):
    def __init__(self, player, name, parent, warp_id, address, flags):
        super().__init__(player, name, parent)
        self.warp_id = warp_id
        self.address = address
        self.flags = flags
        self.addresses = None
        self.target = None
        self.mapped_slot_destination = None

    def connect(self, entrance):
        super().connect(entrance.parent_region)
        self.addresses = None
        self.target = entrance.warp_id

    def access_rule(self, state):
        if self.connected_region is None:
            return False
        if "Elevator" in self.parent_region.name and (
                (state.multiworld.worlds[self.player].options.all_elevators_locked
                 or "Rocket Hideout" in self.parent_region.name)
                and not state.has("Lift Key", self.player)):
            return False
        return True


class DoorShuffleException(Exception):
    pass


MAPPED_DOOR_SHUFFLE_WORK_LIMIT = 5000


class MappedDoorShuffleSearchExhausted(DoorShuffleException):
    pass


class PokemonRBRegion(Region):
    def __init__(self, name, player, multiworld):
        super().__init__(name, player, multiworld)
        self.distance = None
