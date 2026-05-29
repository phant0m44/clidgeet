from textual.app import App, ComposeResult
from textual.widgets import Static, Footer, Header
from textual.containers import ScrollableContainer

class Settings(Static):
    def compose(self) -> ComposeResult:
        yield Static("Settings")

class Clidgeet(App):
    """ A simple all in one cli widgets(weather, crypto, time, equalizer and more ...) app in your terminal based on textual"""

    BINDINGS = [ # keys for footer
        ("q", "quit", "Quit"),
        ("s", "settings", "Settings"),
        ("e", "edit", "Edit layout"),
        ("h", "hide", "Hide header") ]
    
    def compose(self) -> ComposeResult:
        yield Static("Hello, Clidgeet!")
        yield Footer()
        yield Header()

    # Footer actions
    def action_quit(self) -> None:
        self.exit()
    
    def action_settings(self) -> None:
        self.push_screen(Settings())

    def action_hide(self) -> None:
        header = self.query_one(Header)
        header.visible = not header.visible

if __name__ == "__main__":
    app = Clidgeet()
    app.run()