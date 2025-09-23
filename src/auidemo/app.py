from __future__ import annotations
from typing import Optional

from auicore.runtime.core import App, AppContext

# auitk
from auitk.widgets.inputlabel import InputLabel
from auitk.widgets.label import Label
from auitk.widgets.menu import Menu
from auitk.core.config import set_double_key_window

class DemoApp(App):
    def __init__(self) -> None:
        self._ctx: Optional[AppContext] = None

    def init(self, ctx: AppContext) -> None:
        self._ctx = ctx

    async def start(self) -> None:
        assert self._ctx is not None
        ctx = self._ctx

        # Globale Doppel-Tasten-Zeit (** / ##) auf 500 ms setzen
        set_double_key_window(0.50)

        # Begrüßung
        label = Label("Willkommen beim A U I Demo")
        await label.render(ctx)
        menu_items=[]
        for i in range(1, 25):
            menu_items.append(str(f'Eintrag {i}'))
        main_menu = Menu(title="Hauptmenü", items=menu_items)
        
        entry = await main_menu.render(ctx)
        if entry is None:
            await ctx.say("Auswahl abgebrochen")
        else:
            await ctx.say(f"Sie haben dein Eintrag mit Index {entry} ausgewählt.")
        await ctx.say("Anwendung beendet.", wait=True)

    async def stop(self) -> None:
        pass


def factory() -> App:
    return DemoApp()
