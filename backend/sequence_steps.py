from backend.states import ARMED, FIRE, LOADED, LOADING, PURGE, UNARMED
from backend.step import Step

BURN_SECONDS = 15
PURGE_SECONDS = 5

START = ("IDLE", "#808080")
ABORTING = ("ABORTING", "#CC0000")

MAIN = [
    Step("ARMED", "arm", expect=(ARMED,), button="ARM", color="#FFA500"),
    Step("LOADING", "load", expect=(LOADING, LOADED), button="LOAD", color="#1E6FD9"),
    Step("LOADED", "loaded", expect=(LOADED,), button="LOADED", color="#8E44AD"),
    Step("FIRING", "fire",   expect=(FIRE,), button="FIRE", color="#CC0000", resync=False),
    Step("PURGING", "purge",  expect=(PURGE,), delay=BURN_SECONDS, color="#00A8A8"),
    Step("COMPLETE", "disarm", expect=(UNARMED,), delay=PURGE_SECONDS, color="#2E9E4F"),
]

ABORT = [
    Step("ABORT: PURGING", "purge",  expect=(PURGE,),    skip_when=(UNARMED,), color="#CC0000"),
    Step("ABORTED",        "disarm", expect=(UNARMED,),  delay=PURGE_SECONDS,  color="#CC0000"),
]