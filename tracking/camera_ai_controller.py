from .base import Tracker


class CameraAIController(Tracker):
    def start(self) -> None:
        raise NotImplementedError("CameraAIController is not implemented yet.")

    def stop(self) -> None:
        raise NotImplementedError("CameraAIController is not implemented yet.")


