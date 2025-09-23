from __future__ import annotations
from typing import Optional

from auicore.runtime.core import App, AppContext

# auitk
from auitk.widgets.inputlabel import InputLabel
from auitk.widgets.label import Label
from auitk.core.input import read_input_event
from auitk.core.types import AuiEventConfig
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

        pin = await InputLabel(
            text="Bitte gib deine vierstellige Pin ein.",
            max_len=4,
            enforce_exact_length=True,
            auto_submit_on_full=True,
            show_help=True,
            timeout=15.0,
            wait=True,
        ).render(ctx)

        if pin is not None:
            await ctx.say(f"Pin empfangen: {pin}", wait=True)
        else:
            await ctx.say("Keine gültige Pin empfangen.", wait=True)

        # --- Beispiel 2: beliebig lange Zahl, Abschluss mit ## oder Inaktivität ---
        number = await InputLabel(
            text="Bitte gib eine beliebig lange Zahl ein und bestätige mit Doppel-Raute.",
            max_len=0,                     # 0 = unbegrenzt
            submit_on_inactivity=5.0,      # nach 5 s Pause automatisch abschließen
            show_help=True,
            timeout=20.0,
            wait=True,
        ).render(ctx)

        if number is not None:
            await ctx.say(f"Zahl empfangen: {number}", wait=True)
        else:
            await ctx.say("Keine Zahl empfangen.", wait=True)

        await ctx.say("Anwendung beendet.", wait=True)

    async def stop(self) -> None:
        pass


def factory() -> App:
    return DemoApp()
