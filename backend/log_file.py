from datetime import datetime
from pathlib import Path

class LogFile:
    def __init__(self, folder):
        self._folder = Path(folder)
        self._file = None
        self._writer = None

    def open(self):
        self.close()
        self._folder.mkdir(exist_ok=True)
        path = self._folder / f"{datetime.now():%Y-%m-%d_%H%M%S}_log_file.txt"
        self._file = open(path, "a", encoding="utf-8")
        self._file.write(f"# Log started {datetime.now():%Y-%m-%d %H:%M:%S}\n")
        return path

    def write(self, kind, text):
        stamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        line = f"[{stamp}] {kind}: {text}"
        if self._file:
            try:
                self._file.write(line + "\n")
                self._file.flush()
            except OSError:
                self._file = None
        return line

    def close(self):
        if self._file:
            try:
                self._file.write(f"# Log ended {datetime.now():%Y-%m-%d %H:%M:%s}\n")
                self._file.close()
            except OSError:
                pass
            self._file = None
