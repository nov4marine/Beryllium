import arcade.color
from model.economy.colony import Colony
from model.economy.market import Market


class Nation:
    def __init__(self, name):
        self.name = name
        self.color = arcade.color.BLUE
        self.population = 1200000 # 1.2 million initial population, buildings each 10k, for 120 buildings
        self.gdp = 0
        self.gdp_per_capita = 0

        self.colonies = []  # List of all colonies on planets
        self.solar_systems = []  # List of all owned solar systems
        self.capital = None

        self.treasury = 10000

        self.national_market = Market()

    def setup_capital(self, planet):
        colony = Colony(planet, self, planet.name)
        colony.setup_capital()
        self.colonies.append(colony)
        self.capital = colony

    def update_economy(self):
        for colony in self.colonies:
                colony.on_monthly_update()

    def colonize(self, planet):
        colony = Colony(planet, self, planet.name)
        planet.colony = colony
        self.colonies.append(colony)

    def become_owner_of_solar_system(self, solar_system):
        """
        simply recognizes that a given solar system is now owned by this country. Actual construction logic
        will be handled by construction ship
        """
        self.solar_systems.append(solar_system)

    def on_monthly_update(self):
        """The monthly update loop for the nation."""
        pass
        self.update_economy()
        self.gdp_per_capita = self.gdp / self.population if self.population > 0 else 0

    def on_daily_update(self):
        """The daily update loop for the nation."""
        pass
