from abc import ABC, abstractmethod


class BaseConnector(ABC):

    @property
    @abstractmethod
    def source_name(self):
        pass

    @abstractmethod
    def fetch_events(self):
        pass