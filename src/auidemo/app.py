from __future__ import annotations
from typing import Optional
from auicore.runtime.core import App, AppContext  # aui-core Installed or editable
from aui_tk.flows import menu, confirm, say_wait
from aui_tk.prompts import say_and_get_number

class DemoApp(App):
    def __init__(self) -> None:
        self._ctx: Optional[AppContext] = None

    def init(self, ctx: AppContext) -> None:
        self._ctx = ctx

    async def start(self) -> None:
        assert self._ctx
        ctx = self._ctx

        await say_wait(ctx, "Willkommen im A U I Demo Plugin.")

        choice = await menu(
            ctx,
            title="Hauptmenü.",
            items=[("1", "Echo"), ("2", "Bestätigen"), ("3", "Nummer eingeben")],
            timeout=10.0
        )

        if choice == "1":
            d = await say_and_get_number(ctx, "Bitte gib eine Zahl ein, beende mit Raute.", max_len=8, timeout=15.0)
            if d:
                await say_wait(ctx, f"Du hast {', '.join(d)} eingegeben.")
            else:
                await say_wait(ctx, "Keine Eingabe.")
        elif choice == "2":
            ok = await confirm(ctx, "Möchtest du fortfahren?")
            await say_wait(ctx, "Okay." if ok else "Abgebrochen." if ok is not None else "Unklar.")
        elif choice == "3":
            num = await say_and_get_number(ctx, "Bitte gib deine PIN ein.", max_len=4, timeout=10.0)
            await say_wait(ctx, f"PIN empfangen: {num}" if num else "Keine PIN empfangen.")
        else:
            await say_wait(ctx, "Ungültige Auswahl oder Zeitüberschreitung.")

    async def stop(self) -> None:
        pass

def factory() -> App:
    return DemoApp()
