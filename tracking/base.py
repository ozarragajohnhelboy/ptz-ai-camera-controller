from abc import ABC, abstractmethod


class Tracker(ABC):
    def __init__(self, ptz_client, cfg):
        self.ptz = ptz_client
        self.cfg = cfg

    @abstractmethod
    def start(self) -> None:
        ...

    @abstractmethod
    def stop(self) -> None:
        ...


