from __future__ import annotations
from typing import Optional

from auicore.runtime.core import App, AppContext  # aui-core installed or editable

# auitk minimal input stack
from auitk.core.types import AuiEventConfig, AuiEvent, InputKind
from auitk.core.loop import InputLoop
from auitk.widgets.label import Label

class DemoApp(App):
    def __init__(self) -> None:
        self._ctx: Optional[AppContext] = None

    def init(self, ctx: AppContext) -> None:
        self._ctx = ctx

    async def start(self) -> None:
        assert self._ctx is not None
        ctx = self._ctx

        # Configure navigation semantics:
        # *  -> BACK,  #  -> NEXT,  ** -> CANCEL,  ## -> SUBMIT
        cfg = AuiEventConfig(
            enable_back=True,
            enable_next=True,
            enable_cancel=True,
            enable_submit=True,
            inter_event_window=0.35,  # seconds for double-key "**" / "##"
        )

        label = Label("Willkommen beim A U I Demo")
        await label.render(ctx)
        label.text=(
            "Eingabe-Demo: "
            "Ziffern werden gesammelt. Stern entspricht zurück, Raute entspricht weiter. "
            "Doppel-Stern entspricht Abbrechen, Doppel-Raute entspricht Eingabe."
        )
        label.wait = False
        await label.render(ctx)
        # Minimal event loop: read input events and act on them.
        loop = InputLoop(ctx, cfg)
        collected: list[str] = []

        async for ev in loop.run(per_key_timeout=60.0):
            if ev.kind is InputKind.NAV:
                # Handle navigation events
                if ev.value is AuiEvent.BACK:
                    # Remove last collected digit, if any
                    if collected:
                        removed = collected.pop()
                        await ctx.say(f"Zurück. Letzte Ziffer gelöscht: {removed}.", wait=False)
                    else:
                        await ctx.say("Zurück. Keine Ziffer vorhanden.", wait=False)

                elif ev.value is AuiEvent.NEXT:
                    # Simple feedback; adjust to your flow needs
                    await ctx.say("Weiter.", wait=False)

                elif ev.value is AuiEvent.CANCEL:
                    await ctx.say("Abbrechen. Beende die Eingabe.", wait=True)
                    loop.stop()

                elif ev.value is AuiEvent.SUBMIT:
                    if collected:
                        number = "".join(collected)
                        await ctx.say(f"Eingabe: {', '.join(collected)}. Wert: {number}.", wait=True)
                        collected.clear()
                        await ctx.say("Du kannst erneut Ziffern eingeben.", wait=False)
                    else:
                        await ctx.say("Keine Eingabe vorhanden.", wait=False)

            else:
                # RAW input (digits "0".."9"; "*" / "#" appear only if their events are disabled)
                key = ev.value  # type: ignore[assignment]
                if isinstance(key, str) and key.isdigit():
                    collected.append(key)
                    await ctx.say(f"Ziffer {key}.", wait=False)
                else:
                    # In this minimal demo, ignore other raw inputs
                    await ctx.say("Unbekannte Eingabe.", wait=False)

        await ctx.say("Anwendung beendet.", wait=True)

    async def stop(self) -> None:
        # No special teardown required in this minimal demo
        pass


def factory() -> App:
    return DemoApp()
