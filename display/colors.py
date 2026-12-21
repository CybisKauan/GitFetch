from rich.console import Console
from rich.theme import Theme

theme = Theme({
    "orange": "#FF6B35",
    "primary": "#F5F5F5",
    "secondary": "#888888",
    "success": "#55D187",
    "error": "#FF5555"
})

console = Console(theme=theme)