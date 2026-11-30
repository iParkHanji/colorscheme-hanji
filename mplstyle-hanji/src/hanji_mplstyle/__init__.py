"""Hanji color palette for matplotlib.

Usage:
    import hanji_mplstyle
    hanji_mplstyle.use("light")   # or "dark"

    # Or directly:
    import matplotlib.pyplot as plt
    plt.style.use(hanji_mplstyle.style_path("light"))
"""

from importlib.resources import files


def style_path(theme: str = "light") -> str:
    """Return the absolute path to a hanji .mplstyle file."""
    name = f"hanji-{theme}.mplstyle"
    return str(files("hanji_mplstyle").joinpath(name))


def use(theme: str = "light") -> None:
    """Apply the hanji matplotlib style."""
    import matplotlib.pyplot as plt
    plt.style.use(style_path(theme))
