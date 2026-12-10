from model.world.galaxy import Galaxy
from model.politics.nation import Nation
from model.world.calendar import Calendar


class GameModel:
    def __init__(self):
        # --- Core Game Attributes ---
        self.calendar = Calendar(self)
        self.game_paused = False

        # --- Major Game Entities ---
        self.galaxy = None
        self.nations = []
        self.player_nation = None
        # Future class to log units, tech, star systems, etc.?

        # --- Player and AI ---
        self.player_nation = None
        self.selected_object = None
        self.current_solar_system = None

        # --- Configuration/Rules? (can be loaded from data files) ---
        # self.game_rules = data.load_game_rules() # Example: difficulty, game length, resource types

    def initialize_new_game(self):
        print("Initializing new game...")
        self.galaxy = Galaxy()
        self.calendar.add_regular_observer(self.galaxy)
        # 1. Pick a random unowned solar system
        #TODO: later add a way to ensure starting systems are spread out sufficiently.
        system = self.galaxy.pick_unowned_system()
        # 2. Pick a planet in that system
        planet = system.pick_homeworld_candidate()
        # 3. Create the player nation
        nation = Nation("Player Nation")
        # 4. Assign the planet as the capital
        nation.setup_capital(planet)
        # 5. Mark system and planet as owned
        system.owner = nation
        nation.solar_systems.append(system)
        # 6. Add to model
        self.player_nation = nation
        self.nations.append(nation)
        # 7. Register to calendar
        for nation in self.nations:
            self.calendar.add_daily_observer(nation)
            self.calendar.add_monthly_observer(nation)

    # the two below are currently deprecated in favor of nation-level and object-level updates
    def on_monthly_update(self):
        """The monthly update loop for the game model."""
        for nation in self.nations:
            nation.on_monthly_update()

    def on_daily_update(self):
        """The daily update loop for the game model."""
        for nation in self.nations:
            nation.on_daily_update()
