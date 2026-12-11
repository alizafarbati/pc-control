"""
SocialAI - Distraction-Free AI-Powered Social Media CLI

A modern CLI tool for consuming social media content with AI-powered
summarization, content filtering, and focus modes.
"""

__version__ = "1.0.0"
__author__ = "Ali Zafar"
__license__ = "MIT"

from socialai.config import Config
from socialai.ai import AIService


def __getattr__(name):
    """Resolve ``cli`` lazily so importing the package does not import the
    entry-point module (which would otherwise warn under ``python -m``)."""
    if name == "cli":
        from socialai.main import cli

        return cli
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "__version__",
    "__author__",
    "__license__",
    "Config",
    "AIService",
    "cli",
]
