from dataclasses import dataclass
from dotenv import load_dotenv
import os


load_dotenv()


@dataclass
class Config:
    camera_ip: str
    camera_http_port: int
    camera_rtsp_port: int
    camera_rtsp_path: str
    camera_username: str
    camera_password: str
    camera_protocol: str
    rtsp_url: str
    default_control_mode: str
    pan_speed: float
    tilt_speed: float
    zoom_speed: float


def load_config() -> Config:
    return Config(
        camera_ip=os.getenv("CAMERA_IP", "127.0.0.1"),
        camera_http_port=int(os.getenv("CAMERA_HTTP_PORT", "80")),
        camera_rtsp_port=int(os.getenv("CAMERA_RTSP_PORT", "554")),
        camera_rtsp_path=os.getenv("CAMERA_RTSP_PATH", "/stream1"),
        camera_username=os.getenv("CAMERA_USERNAME", ""),
        camera_password=os.getenv("CAMERA_PASSWORD", ""),
        camera_protocol=os.getenv("CAMERA_PROTOCOL", "ONVIF").upper(),
        rtsp_url=os.getenv("RTSP_URL", ""),
        default_control_mode=os.getenv("DEFAULT_CONTROL_MODE", "MANUAL").upper(),
        pan_speed=float(os.getenv("PAN_SPEED", "0.5")),
        tilt_speed=float(os.getenv("TILT_SPEED", "0.5")),
        zoom_speed=float(os.getenv("ZOOM_SPEED", "0.5")),
    )

