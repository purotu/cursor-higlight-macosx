#!/usr/bin/env python3
"""
Kursorinkorostin macOS:lle
---------------------------
Piirtää läpikuultavan värillisen renkaan hiiren osoittimen ympärille,
niin että kursori on helpompi huomata ruudulla (esim. esityksissä,
etäopetuksessa tai kuvaruutunauhoituksissa).

Ohjelma näkyy valikkopalkissa punaisena pallo-kuvakkeena (🔴), josta
voi vaihtaa väriä ja kokoa, piilottaa renkaan väliaikaisesti tai
sulkea koko ohjelman.

Käyttö:
    python3 cursor_highlight.py

Riippuvuudet (asenna ensin Terminaalissa):
    pip3 install --user rumps pyobjc

Katso mukana tuleva OHJEET.md tarkempia ohjeita varten.
"""

import rumps
from AppKit import (
    NSApp,
    NSApplicationActivationPolicyAccessory,
    NSBackingStoreBuffered,
    NSBezierPath,
    NSColor,
    NSEvent,
    NSView,
    NSWindow,
    NSWindowCollectionBehaviorCanJoinAllSpaces,
    NSWindowCollectionBehaviorFullScreenAuxiliary,
    NSWindowCollectionBehaviorIgnoresCycle,
    NSWindowCollectionBehaviorStationary,
    NSWindowStyleMaskBorderless,
)
from Foundation import NSMakeRect, NSRunLoop, NSRunLoopCommonModes, NSTimer
from Quartz import CGWindowLevelForKey, kCGMaximumWindowLevelKey

# Renkaan väriviaihtoehdot (R, G, B, läpinäkyvyys)
COLORS = {
    "Punainen": NSColor.colorWithCalibratedRed_green_blue_alpha_(1.0, 0.15, 0.15, 0.9),
    "Keltainen": NSColor.colorWithCalibratedRed_green_blue_alpha_(1.0, 0.85, 0.0, 0.9),
    "Vihreä": NSColor.colorWithCalibratedRed_green_blue_alpha_(0.15, 0.85, 0.2, 0.9),
    "Sininen": NSColor.colorWithCalibratedRed_green_blue_alpha_(0.15, 0.45, 1.0, 0.9),
}

# Renkaan kokovaihtoehdot (halkaisija pikseleinä)
SIZES = {
    "Pieni": 28,
    "Keskikoko": 44,
    "Iso": 64,
}

DEFAULT_COLOR = "Punainen"
DEFAULT_SIZE = "Iso"
RING_LINE_WIDTH = 4.0
UPDATE_INTERVAL = 0.016  # ~60 kertaa sekunnissa


class RingView(NSView):
    """Piirtää yhden värillisen renkaan koko näkymän alueelle."""

    color = COLORS[DEFAULT_COLOR]

    def drawRect_(self, rect):
        NSColor.clearColor().set()
        NSBezierPath.bezierPathWithRect_(rect).fill()

        inset = RING_LINE_WIDTH
        ring_rect = NSMakeRect(
            inset, inset, rect.size.width - inset * 2, rect.size.height - inset * 2
        )
        path = NSBezierPath.bezierPathWithOvalInRect_(ring_rect)
        path.setLineWidth_(RING_LINE_WIDTH)
        self.color.set()
        path.stroke()


class CursorHighlightApp(rumps.App):
    def __init__(self):
        super().__init__("🔴", quit_button=None)

        self.diameter = SIZES[DEFAULT_SIZE]
        self.color_name = DEFAULT_COLOR
        self.visible = True

        self.window = self._make_window()
        self.view = RingView.alloc().initWithFrame_(
            NSMakeRect(0, 0, self.diameter, self.diameter)
        )
        self.view.color = COLORS[self.color_name]
        self.window.setContentView_(self.view)
        self.window.orderFront_(None)

        self.toggle_item = rumps.MenuItem("Piilota", callback=self.toggle_visible)

        self.menu = [
            self.toggle_item,
            rumps.separator,
            (
                "Väri",
                [
                    rumps.MenuItem(name, callback=self.make_color_setter(name))
                    for name in COLORS
                ],
            ),
            (
                "Koko",
                [
                    rumps.MenuItem(name, callback=self.make_size_setter(name))
                    for name in SIZES
                ],
            ),
            rumps.separator,
            rumps.MenuItem("Lopeta", callback=rumps.quit_application),
        ]

        # Ohjelma näkyy vain valikkopalkissa, ei Dockissa tai sovellusten vaihtajassa.
        NSApp.setActivationPolicy_(NSApplicationActivationPolicyAccessory)

        # Ajastin, joka päivittää renkaan sijainnin kursorin mukaan.
        # Lisätään "common modes" -tilaan, jotta se pyörii myös silloin
        # kun valikko on auki.
        self.timer = NSTimer.timerWithTimeInterval_repeats_block_(
            UPDATE_INTERVAL, True, lambda t: self.follow_cursor()
        )
        NSRunLoop.currentRunLoop().addTimer_forMode_(self.timer, NSRunLoopCommonModes)

    def _make_window(self):
        rect = NSMakeRect(0, 0, self.diameter, self.diameter)
        window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
            rect, NSWindowStyleMaskBorderless, NSBackingStoreBuffered, False
        )
        window.setOpaque_(False)
        window.setBackgroundColor_(NSColor.clearColor())
        window.setIgnoresMouseEvents_(True)  # ei estä klikkauksia alla olevaan ikkunaan
        window.setHasShadow_(False)
        window.setLevel_(CGWindowLevelForKey(kCGMaximumWindowLevelKey))
        window.setCollectionBehavior_(
            NSWindowCollectionBehaviorCanJoinAllSpaces
            | NSWindowCollectionBehaviorStationary
            | NSWindowCollectionBehaviorIgnoresCycle
            | NSWindowCollectionBehaviorFullScreenAuxiliary
        )
        return window

    def follow_cursor(self):
        if not self.visible:
            return
        loc = NSEvent.mouseLocation()
        r = self.diameter / 2.0
        self.window.setFrameOrigin_((loc.x - r, loc.y - r))

    def toggle_visible(self, sender):
        self.visible = not self.visible
        if self.visible:
            self.window.orderFront_(None)
            sender.title = "Piilota"
        else:
            self.window.orderOut_(None)
            sender.title = "Näytä"

    def make_color_setter(self, name):
        def setter(_sender):
            self.color_name = name
            self.view.color = COLORS[name]
            self.view.setNeedsDisplay_(True)

        return setter

    def make_size_setter(self, name):
        def setter(_sender):
            old_diameter = self.diameter
            self.diameter = SIZES[name]
            frame = self.window.frame()
            cx = frame.origin.x + old_diameter / 2.0
            cy = frame.origin.y + old_diameter / 2.0
            new_rect = NSMakeRect(
                cx - self.diameter / 2.0,
                cy - self.diameter / 2.0,
                self.diameter,
                self.diameter,
            )
            self.window.setFrame_display_(new_rect, True)
            self.view.setFrame_(NSMakeRect(0, 0, self.diameter, self.diameter))
            self.view.setNeedsDisplay_(True)

        return setter


if __name__ == "__main__":
    CursorHighlightApp().run()
