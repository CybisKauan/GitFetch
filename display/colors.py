from rich.console import Console
from rich.theme import Theme

theme = Theme({
    "orange": "#FF6B35",
    "primary": "#F1F1F1",
    "secondary": "#858585",
    "success": "#55D187",
    "error": "#FF5555",
    "highlight": "#FF9F43"
})

console = Console(theme=theme)