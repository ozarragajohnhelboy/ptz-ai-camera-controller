from abc import ABC, abstractmethod


class PTZClient(ABC):
    @abstractmethod
    def pan(self, speed: float) -> None:
        ...

    @abstractmethod
    def tilt(self, speed: float) -> None:
        ...

    @abstractmethod
    def zoom(self, speed: float) -> None:
        ...

    @abstractmethod
    def stop_pan_tilt(self) -> None:
        ...

    @abstractmethod
    def stop_zoom(self) -> None:
        ...

    def go_to_preset(self, preset_id: int) -> None:
        raise NotImplementedError("Presets are not implemented for this client.")


