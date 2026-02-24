from abc import ABC, abstractmethod


class BasePredictor(ABC):
    """
    Abstract base class for all ML predictors.
    Ensures a consistent interface so real models can be plugged in seamlessly.
    """

    version: str = "base-v0.0"

    @abstractmethod
    def predict(self, **kwargs) -> dict:
        """Run inference and return a prediction dict."""
        ...
