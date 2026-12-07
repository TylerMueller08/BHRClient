from backend.channel import Input, Output
from backend.states import GOOD_BAD, SYSTEM_STATES

CHANNELS = [
    Input("pt", "Pressure", "pressure", "psi", column=0, min=0, max=2500, color="#004F98"),
    Input("tank", "Tank", "force", "lbs", column=1, min=0, max=50,   color="#00984F", decimals=2),
    Input("engine", "Engine", "force", "lbs", column=2, min=0, max=120,  color="#D97706"),
    Input("cont1", "Launch Pyro", "continuity", column=3, states=GOOD_BAD),
    Input("cont2", "Spare Pyro", "continuity", column=4, states=GOOD_BAD),
    Input("state", "System State", "state", column=5, states=SYSTEM_STATES),

    Output("disarm", "DISARM", code=0, color="#4A4F57"),
    Output("arm", "ARM", code=1, color="#A86A00", confirm=True),
    Output("load", "LOAD", code=2, color="#1E6FD9", confirm=True),
    Output("loaded", "LOADED", code=3, color="#8E44AD"),
    Output("fire", "FIRE", code=4, color="#CC0000", confirm=True),
    Output("purge", "PURGE", code=5, color="#00807F"),
    Output("purged", "PURGED", code=6, color="#2E7D32"),
    Output("completed", "COMPLETED", code=7, color="#3B9B5A"),
    Output("aborted", "ABORTED", code=8, color="#8B0000")
]
