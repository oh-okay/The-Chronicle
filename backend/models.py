"""
SQLAlchemy database models for The Chronicle world simulation.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class Faction(Base):
    """Represents a kingdom, empire, or major faction."""
    __tablename__ = "factions"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), unique=True, nullable=False)
    description = Column(Text)
    color = Column(String(7))  # Hex color
    government_type = Column(String(50))  # monarchy, republic, theocracy, etc.
    stability = Column(Float, default=0.5)  # 0.0 to 1.0
    military_strength = Column(Float, default=0.5)
    economic_power = Column(Float, default=0.5)
    population = Column(Integer, default=100000)
    treasury = Column(Float, default=50000.0)
    religion = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    rulers = relationship("Ruler", back_populates="faction")
    cities = relationship("City", back_populates="faction")
    armies = relationship("Army", back_populates="faction")
    trade_routes = relationship("TradeRoute", foreign_keys="TradeRoute.faction_a_id", back_populates="faction_a")
    events = relationship("WorldEvent", back_populates="faction")


class Ruler(Base):
    """Represents a ruler of a faction."""
    __tablename__ = "rulers"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    faction_id = Column(Integer, ForeignKey("factions.id"), nullable=False)
    title = Column(String(100))  # King, Queen, Emperor, etc.
    age = Column(Integer)
    personality = Column(JSON)  # Traits like {aggressive: 0.7, diplomatic: 0.3}
    health = Column(Float, default=1.0)  # 0.0 to 1.0
    popularity = Column(Float, default=0.5)  # 0.0 to 1.0
    reign_start = Column(DateTime, default=datetime.utcnow)
    is_alive = Column(Boolean, default=True)
    death_date = Column(DateTime, nullable=True)
    death_cause = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    faction = relationship("Faction", back_populates="rulers")
    events = relationship("WorldEvent", foreign_keys="WorldEvent.ruler_id", back_populates="ruler")


class City(Base):
    """Represents a city or settlement."""
    __tablename__ = "cities"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    faction_id = Column(Integer, ForeignKey("factions.id"), nullable=False)
    population = Column(Integer, default=10000)
    wealth = Column(Float, default=5000.0)
    stability = Column(Float, default=0.5)
    trade_value = Column(Float, default=1000.0)
    is_capital = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    faction = relationship("Faction", back_populates="cities")
    events = relationship("WorldEvent", foreign_keys="WorldEvent.city_id", back_populates="city")


class Army(Base):
    """Represents a military force."""
    __tablename__ = "armies"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    faction_id = Column(Integer, ForeignKey("factions.id"), nullable=False)
    size = Column(Integer, default=5000)
    strength = Column(Float, default=0.5)  # 0.0 to 1.0
    morale = Column(Float, default=0.7)  # 0.0 to 1.0
    location = Column(String(255))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    faction = relationship("Faction", back_populates="armies")
    events = relationship("WorldEvent", foreign_keys="WorldEvent.army_id", back_populates="army")


class TradeRoute(Base):
    """Represents trade relationships between factions."""
    __tablename__ = "trade_routes"
    
    id = Column(Integer, primary_key=True)
    faction_a_id = Column(Integer, ForeignKey("factions.id"), nullable=False)
    faction_b_id = Column(Integer, ForeignKey("factions.id"), nullable=False)
    value = Column(Float, default=1000.0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    faction_a = relationship("Faction", foreign_keys=[faction_a_id], back_populates="trade_routes")


class WorldEvent(Base):
    """Represents a simulated event in the world."""
    __tablename__ = "world_events"
    
    id = Column(Integer, primary_key=True)
    event_type = Column(String(50), nullable=False)  # war, death, election, plague, etc.
    faction_id = Column(Integer, ForeignKey("factions.id"), nullable=True)
    ruler_id = Column(Integer, ForeignKey("rulers.id"), nullable=True)
    city_id = Column(Integer, ForeignKey("cities.id"), nullable=True)
    army_id = Column(Integer, ForeignKey("armies.id"), nullable=True)
    description = Column(Text)
    impact = Column(JSON)  # {stability: -0.1, military: +0.2, etc.}
    severity = Column(Float, default=0.5)  # 0.0 to 1.0
    tick = Column(Integer)  # World tick number
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    faction = relationship("Faction", back_populates="events")
    ruler = relationship("Ruler", foreign_keys=[ruler_id], back_populates="events")
    city = relationship("City", back_populates="events")
    army = relationship("Army", back_populates="events")


class Article(Base):
    """Represents a published news article."""
    __tablename__ = "articles"
    
    id = Column(Integer, primary_key=True)
    title = Column(String(500), nullable=False)
    headline = Column(String(255))
    content = Column(Text, nullable=False)
    category = Column(String(50))  # politics, war, economy, disaster, etc.
    faction_bias = Column(String(255), nullable=True)  # Which faction published this
    author = Column(String(255))  # Journalist name
    featured_image = Column(String(500), nullable=True)
    world_event_id = Column(Integer, ForeignKey("world_events.id"), nullable=True)
    tick = Column(Integer)
    is_featured = Column(Boolean, default=False)
    views = Column(Integer, default=0)
    published_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    world_event = relationship("WorldEvent")


class WorldState(Base):
    """Tracks the current state of the world simulation."""
    __tablename__ = "world_state"
    
    id = Column(Integer, primary_key=True)
    current_tick = Column(Integer, default=0)
    current_year = Column(Integer, default=1000)
    current_season = Column(String(20))  # spring, summer, autumn, winter
    last_tick_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
