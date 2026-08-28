"""
py2app-pakettausskripti KursoriKorostin-sovellukselle.

Käyttö (Terminaalissa, samassa kansiossa tämän tiedoston kanssa):

    python3 setup.py py2app

Tuloksena syntyy dist/KursoriKorostin.app, joka voidaan siirtää esim.
Ohjelmat-kansioon ja käynnistää tuplaklikkaamalla ilman Terminaalia.

Katso PY2APP_OHJEET.md tarkemmat vaiheittaiset ohjeet.
"""

from setuptools import setup

APP = ["cursor_highlight.py"]
DATA_FILES = []

OPTIONS = {
    # Sovellus ei tarvitse Finderista raahattavia tiedostoja käynnistyessään.
    "argv_emulation": False,
    # Varmistetaan, että py2app löytää nämä PyObjC-kehykset ja rumps-paketin.
    "packages": ["rumps"],
    "includes": ["objc", "Foundation", "AppKit", "Quartz"],
    "plist": {
        # LSUIElement = True piilottaa sovelluksen Dockista ja
        # sovellustenvaihtajasta - se näkyy vain valikkopalkissa.
        "LSUIElement": True,
        "CFBundleName": "KursoriKorostin",
        "CFBundleDisplayName": "KursoriKorostin",
        "CFBundleIdentifier": "fi.esedu.kursorikorostin",
        "CFBundleShortVersionString": "1.0.0",
        "CFBundleVersion": "1.0.0",
        "NSHumanReadableCopyright": "",
        "NSHighResolutionCapable": True,
    },
    # Jos teet oman .icns-kuvakkeen myöhemmin, poista kommentti ja aseta polku:
    # "iconfile": "AppIcon.icns",
}

setup(
    name="KursoriKorostin",
    app=APP,
    data_files=DATA_FILES,
    options={"py2app": OPTIONS},
    setup_requires=["py2app"],
)
