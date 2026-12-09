from backend.channel import Input, Output
from backend.states import GOOD_BAD, SYSTEM_STATES

CHANNELS = [
    Input("pt", "Pressure", "pressure", "psi", column=0, min=0, max=2500, color="#004F98"),
    Input("tank", "Tank", "force", "lbs", column=1, min=0, max=50,   color="#00984F", decimals=2),
    Input("engine", "Engine", "force", "lbs", column=2, min=0, max=120,  color="#D97706"),
    Input("cont1", "Launch Pyro", "continuity", column=3, states=GOOD_BAD),
    Input("cont2", "Spare Pyro", "continuity", column=5, states=GOOD_BAD),
    Input("state", "System State", "state", column=4, states=SYSTEM_STATES),

    Input("altitude", "Altitude", "height", "km", column=6, min=0, max=100, gauge=False),
    Input("roll", "Roll", "angle", "deg", column=7, min=-180, max=180, gauge=False),
    Input("pitch", "Pitch", "angle", "deg", column=8, min=-180, max=180, gauge=False),
    Input("yaw", "Yaw", "angle", "deg", column=9, min=-180, max=180, gauge=False),

    Output("disarm", "DISARM", code=0),
    Output("arm", "ARM", code=1),
    Output("load", "LOAD", code=2),
    Output("loaded", "LOADED", code=3),
    Output("fire", "FIRE", code=4),
    Output("purge", "PURGE", code=5),
    Output("purged", "PURGED", code=6)
]
