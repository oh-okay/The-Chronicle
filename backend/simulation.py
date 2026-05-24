"""
World simulation engine for The Chronicle.
Handles entity generation, event simulation, and world state progression.
"""
import random
from typing import List, Dict, Any, Optional
from datetime import datetime
from dataclasses import dataclass


@dataclass
class SimulationContext:
    """Context for the current simulation tick."""
    tick: int
    year: int
    season: str
    random_seed: int


class WorldSimulation:
    """Main simulation engine for the fantasy world."""
    
    def __init__(self, seed: int = 42, initial_year: int = 1000):
        self.seed = seed
        self.initial_year = initial_year
        self.tick = 0
        self.year = initial_year
        self.season = "spring"
        random.seed(seed)
    
    def generate_initial_world(self) -> Dict[str, Any]:
        """Generate the initial world state with factions, rulers, and cities."""
        return {
            "factions": self._generate_factions(),
            "tick": self.tick,
            "year": self.year,
            "season": self.season,
        }
    
    def _generate_factions(self) -> List[Dict[str, Any]]:
        """Generate initial factions."""
        faction_templates = [
            {
                "name": "The Crimson Throne",
                "government_type": "monarchy",
                "color": "#8B0000",
                "religion": "The Eternal Light",
                "description": "An ancient kingdom built on military tradition and divine right.",
            },
            {
                "name": "The Merchant Confederacy",
                "government_type": "republic",
                "color": "#FFD700",
                "religion": "The Coin's Blessing",
                "description": "A loose alliance of wealthy trading cities and merchant guilds.",
            },
            {
                "name": "The Verdant Realm",
                "government_type": "theocracy",
                "color": "#228B22",
                "religion": "The Green Mother",
                "description": "A nature-worshipping civilization hidden in vast forests.",
            },
            {
                "name": "The Iron Dominion",
                "government_type": "monarchy",
                "color": "#696969",
                "religion": "The Forge God",
                "description": "A militaristic empire focused on industry and conquest.",
            },
            {
                "name": "The Twilight Syndicate",
                "government_type": "oligarchy",
                "color": "#4B0082",
                "religion": "The Shadow Pact",
                "description": "A secretive organization of nobles and dark practitioners.",
            },
        ]
        
        factions = []
        for template in faction_templates:
            faction = {
                **template,
                "stability": random.uniform(0.4, 0.8),
                "military_strength": random.uniform(0.3, 0.9),
                "economic_power": random.uniform(0.3, 0.9),
                "population": random.randint(50000, 500000),
                "treasury": random.uniform(20000, 100000),
            }
            factions.append(faction)
        
        return factions
    
    def advance_tick(self, db_session=None) -> Dict[str, Any]:
        """Advance the world by one tick and generate events."""
        self.tick += 1
        
        # Update year and season every 4 ticks (seasons)
        self.season = ["spring", "summer", "autumn", "winter"][self.tick % 4]
        if self.tick % 4 == 0:
            self.year += 1
        
        context = SimulationContext(
            tick=self.tick,
            year=self.year,
            season=self.season,
            random_seed=self.seed + self.tick,
        )
        
        # Generate events for this tick
        events = self._generate_events(context)
        
        return {
            "tick": self.tick,
            "year": self.year,
            "season": self.season,
            "events": events,
        }
    
    def _generate_events(self, context: SimulationContext) -> List[Dict[str, Any]]:
        """Generate random events for the current tick."""
        events = []
        
        # Event probabilities
        event_chances = {
            "ruler_death": 0.05,
            "war_declaration": 0.08,
            "plague": 0.03,
            "trade_collapse": 0.06,
            "election": 0.04,
            "assassination": 0.04,
            "alliance_formed": 0.07,
            "economic_boom": 0.05,
            "crop_failure": 0.04,
            "discovery": 0.03,
            "rebellion": 0.04,
            "religious_schism": 0.02,
        }
        
        for event_type, probability in event_chances.items():
            if random.random() < probability:
                event = self._generate_event(event_type, context)
                if event:
                    events.append(event)
        
        return events
    
    def _generate_event(self, event_type: str, context: SimulationContext) -> Optional[Dict[str, Any]]:
        """Generate a specific event."""
        generators = {
            "ruler_death": self._generate_ruler_death,
            "war_declaration": self._generate_war_declaration,
            "plague": self._generate_plague,
            "trade_collapse": self._generate_trade_collapse,
            "election": self._generate_election,
            "assassination": self._generate_assassination,
            "alliance_formed": self._generate_alliance,
            "economic_boom": self._generate_economic_boom,
            "crop_failure": self._generate_crop_failure,
            "discovery": self._generate_discovery,
            "rebellion": self._generate_rebellion,
            "religious_schism": self._generate_religious_schism,
        }
        
        generator = generators.get(event_type)
        if generator:
            return generator(context)
        return None
    
    def _generate_ruler_death(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a ruler death event."""
        causes = [
            "natural causes",
            "assassination",
            "battle wounds",
            "plague",
            "mysterious illness",
            "accident",
        ]
        return {
            "type": "ruler_death",
            "cause": random.choice(causes),
            "severity": 0.7,
            "description": "A ruler has passed from this world.",
            "impact": {"stability": -0.15, "military": -0.1},
        }
    
    def _generate_war_declaration(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a war declaration event."""
        reasons = [
            "territorial dispute",
            "resource competition",
            "religious conflict",
            "dynastic claim",
            "revenge",
            "economic rivalry",
        ]
        return {
            "type": "war_declaration",
            "reason": random.choice(reasons),
            "severity": 0.8,
            "description": "War has been declared between rival powers.",
            "impact": {"stability": -0.2, "military": 0.1, "economy": -0.15},
        }
    
    def _generate_plague(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a plague event."""
        return {
            "type": "plague",
            "severity": random.uniform(0.3, 0.9),
            "description": "A mysterious illness spreads through the land.",
            "impact": {"population": -0.1, "stability": -0.1, "economy": -0.05},
        }
    
    def _generate_trade_collapse(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a trade route collapse."""
        return {
            "type": "trade_collapse",
            "severity": 0.6,
            "description": "A major trade route has been disrupted.",
            "impact": {"economy": -0.2},
        }
    
    def _generate_election(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate an election event."""
        return {
            "type": "election",
            "severity": 0.4,
            "description": "A new leader has been elected.",
            "impact": {"stability": 0.1},
        }
    
    def _generate_assassination(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate an assassination event."""
        return {
            "type": "assassination",
            "severity": 0.7,
            "description": "A high-ranking official has been assassinated.",
            "impact": {"stability": -0.15, "military": -0.05},
        }
    
    def _generate_alliance(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate an alliance formation."""
        return {
            "type": "alliance_formed",
            "severity": 0.5,
            "description": "Two factions have formed a strategic alliance.",
            "impact": {"stability": 0.1, "military": 0.1},
        }
    
    def _generate_economic_boom(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate an economic boom."""
        return {
            "type": "economic_boom",
            "severity": 0.6,
            "description": "Economic prosperity spreads across the realm.",
            "impact": {"economy": 0.2, "population": 0.05},
        }
    
    def _generate_crop_failure(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a crop failure."""
        return {
            "type": "crop_failure",
            "severity": 0.5,
            "description": "Crops have failed due to poor weather.",
            "impact": {"economy": -0.1, "population": -0.05, "stability": -0.1},
        }
    
    def _generate_discovery(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a discovery event."""
        discoveries = [
            "ancient ruins",
            "magical artifact",
            "new trade route",
            "mineral deposit",
            "lost knowledge",
        ]
        return {
            "type": "discovery",
            "discovery": random.choice(discoveries),
            "severity": 0.4,
            "description": "An important discovery has been made.",
            "impact": {"economy": 0.1},
        }
    
    def _generate_rebellion(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a rebellion event."""
        return {
            "type": "rebellion",
            "severity": 0.7,
            "description": "A rebellion has erupted against the ruling authority.",
            "impact": {"stability": -0.2, "military": -0.1},
        }
    
    def _generate_religious_schism(self, context: SimulationContext) -> Dict[str, Any]:
        """Generate a religious schism."""
        return {
            "type": "religious_schism",
            "severity": 0.5,
            "description": "A religious schism has divided the faithful.",
            "impact": {"stability": -0.15},
        }
