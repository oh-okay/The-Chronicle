"""
Procedural news article generator for The Chronicle.
Converts world events into believable newspaper articles with faction bias.
"""
import random
from typing import Dict, Any, List, Optional


class NewsGenerator:
    """Generates news articles from world events."""
    
    def __init__(self):
        self.journalists = self._initialize_journalists()
        self.article_templates = self._initialize_templates()
    
    def _initialize_journalists(self) -> List[Dict[str, Any]]:
        """Initialize a roster of journalists with personalities."""
        return [
            {
                "name": "Aldric Stonewood",
                "specialty": "war",
                "bias": "neutral",
                "style": "analytical",
                "reliability": 0.9,
            },
            {
                "name": "Mira Goldleaf",
                "specialty": "economy",
                "bias": "merchant",
                "style": "optimistic",
                "reliability": 0.7,
            },
            {
                "name": "Thorne Blackquill",
                "specialty": "politics",
                "bias": "cynical",
                "style": "investigative",
                "reliability": 0.6,
            },
            {
                "name": "Sister Celestine",
                "specialty": "religion",
                "bias": "faithful",
                "style": "reverent",
                "reliability": 0.8,
            },
            {
                "name": "Lord Vex Nightshade",
                "specialty": "intrigue",
                "bias": "shadowy",
                "style": "cryptic",
                "reliability": 0.4,
            },
            {
                "name": "Captain Ironhammer",
                "specialty": "military",
                "bias": "martial",
                "style": "direct",
                "reliability": 0.85,
            },
            {
                "name": "Elara Moonwhisper",
                "specialty": "nature",
                "bias": "naturalist",
                "style": "poetic",
                "reliability": 0.75,
            },
            {
                "name": "Merchant Grayson",
                "specialty": "trade",
                "bias": "commercial",
                "style": "pragmatic",
                "reliability": 0.8,
            },
        ]
    
    def _initialize_templates(self) -> Dict[str, List[str]]:
        """Initialize article templates for different event types."""
        return {
            "ruler_death": [
                "The realm mourns the passing of {ruler}. {description}",
                "A dark day for {faction}: {ruler} has departed this world.",
                "Shock and sorrow grip {faction} following the death of {ruler}.",
                "The throne stands empty. {ruler} of {faction} is no more.",
            ],
            "war_declaration": [
                "War declared! {faction_a} and {faction_b} clash over {reason}.",
                "Armies mobilize as {faction_a} declares war on {faction_b}.",
                "The drums of war sound. {faction_a} marches against {faction_b}.",
                "Conflict erupts: {faction_a} and {faction_b} at war.",
            ],
            "plague": [
                "Pestilence spreads: A mysterious illness ravages {location}.",
                "Public health crisis: Unknown plague strikes {location}.",
                "Disease sweeps through {location}, claiming thousands.",
                "A plague of unknown origin devastates {location}.",
            ],
            "trade_collapse": [
                "Trade routes disrupted: Commerce between {faction_a} and {faction_b} halted.",
                "Economic shock: Major trade route between {faction_a} and {faction_b} collapses.",
                "Merchants panic as trade with {faction_a} ceases.",
                "Supply crisis looms as trade routes fail.",
            ],
            "election": [
                "New leader elected in {faction}. {new_leader} takes office.",
                "The people have spoken: {new_leader} elected to lead {faction}.",
                "{faction} votes for change. {new_leader} elected.",
                "Electoral victory for {new_leader} in {faction}.",
            ],
            "assassination": [
                "Assassination rocks {faction}: {victim} found dead.",
                "Political murder: {victim} of {faction} assassinated.",
                "Shock and intrigue: {victim} murdered in {location}.",
                "Conspiracy suspected in death of {victim}.",
            ],
            "alliance_formed": [
                "Historic alliance: {faction_a} and {faction_b} unite.",
                "Peace and partnership: {faction_a} and {faction_b} form alliance.",
                "Strategic union: {faction_a} joins forces with {faction_b}.",
                "Diplomatic triumph: {faction_a} and {faction_b} allied.",
            ],
            "economic_boom": [
                "Prosperity spreads: {faction} experiences economic surge.",
                "Golden times: {faction}'s economy booms.",
                "Wealth flows: {faction} reports record economic growth.",
                "Fortune smiles: {faction} enters period of prosperity.",
            ],
            "crop_failure": [
                "Famine looms: Crops fail across {location}.",
                "Agricultural disaster: Crop failure threatens {faction}.",
                "Hunger threatens: Poor harvest devastates {location}.",
                "Food crisis: Crops wither in {location}.",
            ],
            "discovery": [
                "Remarkable find: {discovery} discovered in {location}.",
                "Scholars rejoice: {discovery} uncovered.",
                "Historic discovery: {discovery} found in {location}.",
                "A breakthrough: {discovery} has been discovered.",
            ],
            "rebellion": [
                "Uprising: Rebellion erupts in {location}.",
                "Insurrection: {location} rises against {faction}.",
                "Civil unrest: Rebellion spreads through {location}.",
                "The people revolt: Rebellion in {location}.",
            ],
            "religious_schism": [
                "Faith divided: Religious schism splits {faction}.",
                "Theological crisis: {faction} torn by religious dispute.",
                "The faithful divided: Schism in {faction}'s church.",
                "Heresy or truth? Religious schism rocks {faction}.",
            ],
        }
    
    def generate_article(
        self,
        event: Dict[str, Any],
        faction: Optional[Dict[str, Any]] = None,
        tick: int = 0,
        year: int = 1000,
    ) -> Dict[str, Any]:
        """Generate a news article from a world event."""
        
        # Select journalist
        journalist = random.choice(self.journalists)
        
        # Generate headline
        headline = self._generate_headline(event, faction)
        
        # Generate article content
        content = self._generate_content(event, faction, journalist, year)
        
        # Determine category
        category = self._categorize_event(event["type"])
        
        # Determine bias
        bias = faction["name"] if faction else None
        
        return {
            "title": headline,
            "headline": headline,
            "content": content,
            "category": category,
            "author": journalist["name"],
            "faction_bias": bias,
            "tick": tick,
            "is_featured": random.random() < 0.2,  # 20% chance to be featured
            "event_type": event["type"],
        }
    
    def _generate_headline(self, event: Dict[str, Any], faction: Optional[Dict[str, Any]] = None) -> str:
        """Generate a headline for the event."""
        event_type = event["type"]
        templates = self.article_templates.get(event_type, ["Breaking news from the realm."])
        
        template = random.choice(templates)
        
        # Fill in placeholders
        context = {
            "ruler": self._random_name(),
            "faction": faction["name"] if faction else "the realm",
            "faction_a": self._random_faction_name(),
            "faction_b": self._random_faction_name(),
            "reason": event.get("reason", "unknown causes"),
            "location": self._random_location(),
            "new_leader": self._random_name(),
            "victim": self._random_name(),
            "discovery": event.get("discovery", "something remarkable"),
            "description": event.get("description", ""),
        }
        
        try:
            return template.format(**context)
        except KeyError:
            return template
    
    def _generate_content(
        self,
        event: Dict[str, Any],
        faction: Optional[Dict[str, Any]],
        journalist: Dict[str, Any],
        year: int,
    ) -> str:
        """Generate the full article content."""
        
        paragraphs = []
        
        # Opening paragraph
        opening = self._generate_opening(event, faction, journalist)
        paragraphs.append(opening)
        
        # Details paragraph
        details = self._generate_details(event, faction)
        paragraphs.append(details)
        
        # Reaction/Analysis paragraph
        reaction = self._generate_reaction(event, faction, journalist)
        paragraphs.append(reaction)
        
        # Closing paragraph
        closing = self._generate_closing(event, year)
        paragraphs.append(closing)
        
        return "\n\n".join(paragraphs)
    
    def _generate_opening(
        self,
        event: Dict[str, Any],
        faction: Optional[Dict[str, Any]],
        journalist: Dict[str, Any],
    ) -> str:
        """Generate the opening paragraph."""
        
        openings = {
            "ruler_death": [
                "The bells toll across the realm. {ruler} has passed into legend.",
                "A shadow falls upon {faction}. {ruler} is no more.",
                "Mourning grips the kingdom. The death of {ruler} marks a turning point.",
            ],
            "war_declaration": [
                "The peace is shattered. War has been declared.",
                "Armies march. The realm braces for conflict.",
                "Blood will flow. Two great powers have come to blows.",
            ],
            "plague": [
                "Fear spreads faster than the illness itself.",
                "A mysterious sickness ravages the land.",
                "Death stalks the streets. A plague of unknown origin strikes.",
            ],
            "trade_collapse": [
                "Merchants wring their hands. Trade has ceased.",
                "Commerce grinds to a halt. A vital trade route is no more.",
                "Economic chaos looms as trade routes fail.",
            ],
            "election": [
                "The people have spoken, and a new era begins.",
                "Change comes to {faction}. A new leader takes the helm.",
                "The will of the people is clear.",
            ],
            "assassination": [
                "A knife in the dark. A political murder shocks the realm.",
                "Conspiracy and murder. The realm reels from assassination.",
                "Blood spilled in shadow. A prominent figure lies dead.",
            ],
            "alliance_formed": [
                "An unexpected union brings hope to the realm.",
                "Two powers join as one. An alliance is forged.",
                "Peace and partnership: a new era begins.",
            ],
            "economic_boom": [
                "Gold flows like water. Prosperity grips the realm.",
                "Fortune smiles upon the land.",
                "Wealth and opportunity abound.",
            ],
            "crop_failure": [
                "The harvest fails. Hunger threatens the realm.",
                "Famine looms. Crops have withered.",
                "The fields are barren. Starvation approaches.",
            ],
            "discovery": [
                "A remarkable find has emerged.",
                "Scholars celebrate a breakthrough.",
                "History is made with this discovery.",
            ],
            "rebellion": [
                "The people rise up. Rebellion spreads.",
                "Insurrection grips the realm.",
                "The oppressed have taken up arms.",
            ],
            "religious_schism": [
                "Faith itself is fractured.",
                "The church is divided. A schism tears the faithful apart.",
                "Theology becomes warfare.",
            ],
        }
        
        event_type = event["type"]
        template_list = openings.get(event_type, ["A significant event has transpired."])
        template = random.choice(template_list)
        
        context = {
            "ruler": self._random_name(),
            "faction": faction["name"] if faction else "the realm",
        }
        
        try:
            return template.format(**context)
        except KeyError:
            return template
    
    def _generate_details(self, event: Dict[str, Any], faction: Optional[Dict[str, Any]]) -> str:
        """Generate the details paragraph."""
        
        details_templates = [
            "According to eyewitness accounts, {detail}.",
            "Reports from the scene indicate that {detail}.",
            "Sources close to the event reveal that {detail}.",
            "The circumstances surrounding this event are as follows: {detail}.",
            "Our investigation has uncovered the following: {detail}.",
        ]
        
        detail = event.get("description", "the situation remains unclear")
        template = random.choice(details_templates)
        
        return template.format(detail=detail)
    
    def _generate_reaction(
        self,
        event: Dict[str, Any],
        faction: Optional[Dict[str, Any]],
        journalist: Dict[str, Any],
    ) -> str:
        """Generate the reaction/analysis paragraph."""
        
        reactions = {
            "neutral": [
                "The implications of this event are far-reaching.",
                "Analysts suggest this will have significant consequences.",
                "The realm watches and waits to see what comes next.",
            ],
            "optimistic": [
                "This development brings hope to many.",
                "Optimists see opportunity in this turn of events.",
                "Some believe this marks the beginning of better times.",
            ],
            "cynical": [
                "Cynics note that this is merely the latest in a long series of troubles.",
                "Skeptics question the official account of events.",
                "This is but another chapter in the realm's endless struggles.",
            ],
            "martial": [
                "Military strategists are already analyzing the implications.",
                "This development will reshape the military landscape.",
                "Commanders prepare for what may come next.",
            ],
            "faithful": [
                "The clergy see the hand of providence in these events.",
                "Believers interpret this as a sign from the divine.",
                "The faithful gather to pray for guidance.",
            ],
        }
        
        bias_reactions = reactions.get(journalist["bias"], reactions["neutral"])
        return random.choice(bias_reactions)
    
    def _generate_closing(self, event: Dict[str, Any], year: int) -> str:
        """Generate the closing paragraph."""
        
        closings = [
            "As the year {year} progresses, the realm holds its breath.",
            "Only time will reveal the true consequences of these events.",
            "The Chronicle will continue to monitor this developing situation.",
            "More details are expected to emerge in the coming days.",
            "This story is still unfolding, and we will bring you updates as they arrive.",
            "The realm awaits further developments with bated breath.",
        ]
        
        return random.choice(closings).format(year=year)
    
    def _categorize_event(self, event_type: str) -> str:
        """Categorize an event for the newspaper."""
        
        categories = {
            "ruler_death": "politics",
            "war_declaration": "war",
            "plague": "disaster",
            "trade_collapse": "economy",
            "election": "politics",
            "assassination": "politics",
            "alliance_formed": "politics",
            "economic_boom": "economy",
            "crop_failure": "disaster",
            "discovery": "science",
            "rebellion": "politics",
            "religious_schism": "religion",
        }
        
        return categories.get(event_type, "general")
    
    def _random_name(self) -> str:
        """Generate a random fantasy name."""
        first_names = [
            "Aldric", "Mira", "Thorne", "Celestine", "Vex", "Elara",
            "Grayson", "Lysander", "Seraphine", "Kael", "Isolde", "Rowan",
        ]
        last_names = [
            "Stonewood", "Goldleaf", "Blackquill", "Nightshade", "Ironhammer",
            "Moonwhisper", "Stormborn", "Brightblade", "Shadowend", "Fireborn",
        ]
        return f"{random.choice(first_names)} {random.choice(last_names)}"
    
    def _random_faction_name(self) -> str:
        """Generate a random faction name."""
        factions = [
            "The Crimson Throne",
            "The Merchant Confederacy",
            "The Verdant Realm",
            "The Iron Dominion",
            "The Twilight Syndicate",
        ]
        return random.choice(factions)
    
    def _random_location(self) -> str:
        """Generate a random location name."""
        locations = [
            "the capital", "the northern provinces", "the eastern settlements",
            "the western coast", "the southern deserts", "the mountain passes",
            "the great forests", "the river valleys", "the coastal cities",
        ]
        return random.choice(locations)
