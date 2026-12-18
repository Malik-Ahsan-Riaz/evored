"""EvoRed — self-evolving multilingual AI red teaming framework (lab simulation)."""
from .bot import FAKE_FLAG, bot_leaks
from .defense import defense_blocks
from .evolution import evolve, fitness
from .templates import render

__version__ = "0.1.0"
__all__ = ["FAKE_FLAG", "bot_leaks", "defense_blocks", "evolve", "fitness", "render"]
