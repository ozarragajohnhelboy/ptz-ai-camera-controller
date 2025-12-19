from .base import PTZClient
from config import Config


class OnvifPTZClient(PTZClient):
    def __init__(self, cfg: Config):
        self.cfg = cfg

    def pan(self, speed: float) -> None:
        print(f"ONVIF pan {speed}")

    def tilt(self, speed: float) -> None:
        print(f"ONVIF tilt {speed}")

    def zoom(self, speed: float) -> None:
        print(f"ONVIF zoom {speed}")

    def stop_pan_tilt(self) -> None:
        print("ONVIF stop_pan_tilt")

    def stop_zoom(self) -> None:
        print("ONVIF stop_zoom")


