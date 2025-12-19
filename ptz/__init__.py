from .base import PTZClient
from .onvif_client import OnvifPTZClient
from .http_client import HttpPTZClient
from .visca_client import ViscaPTZClient
from config import Config


def create_ptz_client(cfg: Config) -> PTZClient:
    protocol = cfg.camera_protocol.upper()
    if protocol == "ONVIF":
        return OnvifPTZClient(cfg)
    if protocol == "HTTP":
        return HttpPTZClient(cfg)
    if protocol == "VISCA":
        return ViscaPTZClient(cfg)
    raise ValueError(f"Unsupported CAMERA_PROTOCOL: {protocol}")


