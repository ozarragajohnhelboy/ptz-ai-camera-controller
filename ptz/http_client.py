from .base import PTZClient
from config import Config


class HttpPTZClient(PTZClient):
    def __init__(self, cfg: Config):
        self.cfg = cfg

    def pan(self, speed: float) -> None:
        print(f"HTTP pan {speed}")

    def tilt(self, speed: float) -> None:
        print(f"HTTP tilt {speed}")

    def zoom(self, speed: float) -> None:
        print(f"HTTP zoom {speed}")

    def stop_pan_tilt(self) -> None:
        print("HTTP stop_pan_tilt")

    def stop_zoom(self) -> None:
        print("HTTP stop_zoom")


