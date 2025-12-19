from .base import PTZClient
from config import Config


class ViscaPTZClient(PTZClient):
    def __init__(self, cfg: Config):
        self.cfg = cfg

    def pan(self, speed: float) -> None:
        print(f"VISCA pan {speed}")

    def tilt(self, speed: float) -> None:
        print(f"VISCA tilt {speed}")

    def zoom(self, speed: float) -> None:
        print(f"VISCA zoom {speed}")

    def stop_pan_tilt(self) -> None:
        print("VISCA stop_pan_tilt")

    def stop_zoom(self) -> None:
        print("VISCA stop_zoom")


