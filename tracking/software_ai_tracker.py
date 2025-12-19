from .base import Tracker


class SoftwareAITracker(Tracker):
    def start(self) -> None:
        raise NotImplementedError("SoftwareAITracker is not implemented yet.")

    def stop(self) -> None:
        raise NotImplementedError("SoftwareAITracker is not implemented yet.")


