# kbb_scraper/config/vehicles.py
"""
Vehicle brands and models dictionary for KBB scraping.
Year range: 2000 - 2024
"""

# Year range for scraping
YEAR_START = 2000
YEAR_END = 2024
YEARS = list(range(YEAR_START, YEAR_END + 1))

# Full dictionary of well-known car brands and their popular models
VEHICLES = {
    # American Brands
    "Ford": [
        "F-150", "Mustang", "Explorer", "Escape", "Edge", "Expedition",
        "Ranger", "Bronco", "Focus", "Fusion", "Taurus", "Fiesta",
        "F-250", "F-350", "Flex", "Transit", "EcoSport", "Maverick"
    ],
    "Chevrolet": [
        "Silverado-1500", "Camaro", "Corvette", "Equinox", "Tahoe",
        "Suburban", "Traverse", "Malibu", "Impala", "Cruze", "Colorado",
        "Blazer", "Trax", "Spark", "Sonic", "Bolt-EV", "Trailblazer"
    ],
    "GMC": [
        "Sierra-1500", "Yukon", "Acadia", "Terrain", "Canyon",
        "Sierra-2500HD", "Yukon-XL", "Savana"
    ],
    "Dodge": [
        "Charger", "Challenger", "Durango", "Ram-1500", "Grand-Caravan",
        "Journey", "Dart", "Nitro", "Avenger", "Magnum"
    ],
    "Jeep": [
        "Wrangler", "Grand-Cherokee", "Cherokee", "Compass", "Renegade",
        "Gladiator", "Liberty", "Patriot", "Commander", "Wagoneer"
    ],
    "Chrysler": [
        "300", "Pacifica", "Town-and-Country", "Sebring", "200", "PT-Cruiser"
    ],
    "Tesla": [
        "Model-3", "Model-Y", "Model-S", "Model-X", "Cybertruck"
    ],
    "Cadillac": [
        "Escalade", "XT5", "XT4", "CT5", "CT4", "XT6", "CTS", "ATS",
        "SRX", "DTS", "XTS", "Lyriq"
    ],
    "Lincoln": [
        "Navigator", "Aviator", "Corsair", "Nautilus", "MKZ", "MKC",
        "MKX", "Continental", "Town-Car"
    ],
    "Buick": [
        "Enclave", "Encore", "Envision", "LaCrosse", "Regal", "Verano"
    ],

    # Japanese Brands
    "Toyota": [
        "Camry", "Corolla", "RAV4", "Highlander", "Tacoma", "Tundra",
        "4Runner", "Prius", "Sienna", "Avalon", "Land-Cruiser", "Sequoia",
        "C-HR", "Venza", "Supra", "86", "Yaris", "Matrix", "FJ-Cruiser",
        "Crown", "GR86", "Corolla-Cross", "Grand-Highlander", "bZ4X"
    ],
    "Honda": [
        "Civic", "Accord", "CR-V", "Pilot", "Odyssey", "HR-V", "Passport",
        "Ridgeline", "Fit", "Insight", "Element", "S2000", "Crosstour",
        "Prologue", "CR-Z"
    ],
    "Nissan": [
        "Altima", "Sentra", "Rogue", "Pathfinder", "Murano", "Maxima",
        "Frontier", "Titan", "Armada", "370Z", "350Z", "Versa", "Kicks",
        "Juke", "Leaf", "GT-R", "Quest", "Xterra", "Z"
    ],
    "Mazda": [
        "Mazda3", "Mazda6", "CX-5", "CX-9", "CX-30", "MX-5-Miata",
        "CX-3", "CX-50", "RX-8", "Tribute", "CX-7"
    ],
    "Subaru": [
        "Outback", "Forester", "Crosstrek", "Impreza", "Legacy", "Ascent",
        "WRX", "BRZ", "Tribeca", "Baja", "Solterra"
    ],
    "Lexus": [
        "RX", "ES", "NX", "GX", "IS", "LS", "LX", "UX", "RC", "LC",
        "RX-350", "ES-350", "NX-300", "GS", "CT", "RZ"
    ],
    "Infiniti": [
        "Q50", "Q60", "QX50", "QX60", "QX80", "G35", "G37", "FX35",
        "QX55", "QX70", "M35", "M37", "JX35"
    ],
    "Acura": [
        "MDX", "RDX", "TLX", "ILX", "NSX", "TSX", "TL", "RL", "ZDX",
        "Integra", "RSX"
    ],
    "Mitsubishi": [
        "Outlander", "Eclipse-Cross", "Outlander-Sport", "Mirage",
        "Lancer", "Eclipse", "Galant", "Endeavor", "Montero"
    ],

    # German Brands
    "BMW": [
        "3-Series", "5-Series", "X3", "X5", "7-Series", "X1", "X7",
        "4-Series", "2-Series", "6-Series", "X4", "X6", "i3", "i4",
        "iX", "M3", "M4", "M5", "Z4", "8-Series"
    ],
    "Mercedes-Benz": [
        "C-Class", "E-Class", "S-Class", "GLC", "GLE", "GLS", "A-Class",
        "CLA", "GLB", "G-Class", "CLS", "SL", "AMG-GT", "EQS", "EQE",
        "GLA", "GLK", "ML", "GL", "SLK", "CLK"
    ],
    "Audi": [
        "A4", "A6", "Q5", "Q7", "A3", "Q3", "A5", "A8", "Q8", "e-tron",
        "TT", "R8", "S4", "S5", "RS5", "A7", "Q4-e-tron", "SQ5"
    ],
    "Volkswagen": [
        "Jetta", "Passat", "Tiguan", "Atlas", "Golf", "GTI", "Beetle",
        "Arteon", "ID.4", "Taos", "CC", "Touareg", "Rabbit", "Eos"
    ],
    "Porsche": [
        "911", "Cayenne", "Macan", "Panamera", "Taycan", "718-Cayman",
        "718-Boxster", "Boxster", "Cayman"
    ],

    # Korean Brands
    "Hyundai": [
        "Elantra", "Sonata", "Tucson", "Santa-Fe", "Palisade", "Kona",
        "Venue", "Ioniq", "Accent", "Veloster", "Genesis", "Azera",
        "Santa-Cruz", "Ioniq-5", "Ioniq-6"
    ],
    "Kia": [
        "Optima", "Sorento", "Sportage", "Telluride", "Forte", "Soul",
        "Seltos", "K5", "Carnival", "Stinger", "Niro", "Rio", "Cadenza",
        "EV6", "Sedona"
    ],
    "Genesis": [
        "G70", "G80", "G90", "GV70", "GV80", "GV60"
    ],

    # British Brands
    "Land-Rover": [
        "Range-Rover", "Range-Rover-Sport", "Discovery", "Defender",
        "Range-Rover-Velar", "Range-Rover-Evoque", "Discovery-Sport",
        "LR2", "LR3", "LR4", "Freelander"
    ],
    "Jaguar": [
        "F-Pace", "E-Pace", "XF", "XE", "F-Type", "XJ", "XK", "I-Pace",
        "S-Type", "X-Type"
    ],
    "Mini": [
        "Cooper", "Countryman", "Clubman", "Convertible", "Hardtop",
        "Paceman", "Coupe", "Roadster"
    ],

    # Italian Brands
    "Alfa-Romeo": [
        "Giulia", "Stelvio", "4C", "Tonale"
    ],
    "Maserati": [
        "Ghibli", "Levante", "Quattroporte", "GranTurismo", "MC20"
    ],
    "Fiat": [
        "500", "500X", "500L", "124-Spider"
    ],

    # Swedish Brands
    "Volvo": [
        "XC90", "XC60", "XC40", "S60", "S90", "V60", "V90", "C40",
        "S40", "C30", "C70", "V50"
    ],

    # Other Brands
    "Ram": [
        "1500", "2500", "3500", "ProMaster", "ProMaster-City"
    ],
    "Rivian": [
        "R1T", "R1S"
    ],
    "Lucid": [
        "Air"
    ],
    "Polestar": [
        "2", "1"
    ]
}

# Smaller test dictionary for quick testing
VEHICLES_TEST = {
    "Toyota": ["Camry", "Corolla", "RAV4"],
    "Honda": ["Civic", "Accord", "CR-V"],
    "Ford": ["F-150", "Mustang", "Explorer"],
    "BMW": ["3-Series", "5-Series", "X5"],
    "Audi": ["A3", "A4", "Q5"]
}

# Test years - smaller range for testing
YEARS_TEST = [2017, 2020, 2023]


def get_all_vehicles(test_mode: bool = False) -> dict:
    """Get vehicle dictionary based on mode."""
    return VEHICLES_TEST if test_mode else VEHICLES


def get_years(test_mode: bool = False) -> list:
    """Get years list based on mode."""
    return YEARS_TEST if test_mode else YEARS


def get_scrape_combinations(test_mode: bool = False) -> list:
    """
    Generate all (make, model, year) combinations for scraping.

    Returns:
        List of tuples: [(make, model, year), ...]
    """
    vehicles = get_all_vehicles(test_mode)
    years = get_years(test_mode)

    combinations = []
    for make, models in vehicles.items():
        for model in models:
            for year in years:
                combinations.append((make, model, str(year)))

    return combinations


# Statistics
def get_stats(test_mode: bool = False) -> dict:
    """Get statistics about the vehicle dictionary."""
    vehicles = get_all_vehicles(test_mode)
    years = get_years(test_mode)

    total_models = sum(len(models) for models in vehicles.values())
    total_combinations = total_models * len(years)

    return {
        "brands": len(vehicles),
        "total_models": total_models,
        "years": len(years),
        "year_range": f"{min(years)}-{max(years)}",
        "total_combinations": total_combinations
    }


if __name__ == "__main__":
    # Print stats for both modes
    print("=== Full Vehicle Dictionary ===")
    stats = get_stats(test_mode=False)
    for key, value in stats.items():
        print(f"  {key}: {value}")

    print("\n=== Test Vehicle Dictionary ===")
    stats_test = get_stats(test_mode=True)
    for key, value in stats_test.items():
        print(f"  {key}: {value}")

    print("\n=== Sample Test Combinations ===")
    combos = get_scrape_combinations(test_mode=True)
    for combo in combos[:10]:
        print(f"  {combo}")
    print(f"  ... and {len(combos) - 10} more")

#   python -m kbb_scraper --test --no-headless
#   python -m kbb_scraper --test --export-db
#   python -m kbb_scraper --test --export-db --no-headless