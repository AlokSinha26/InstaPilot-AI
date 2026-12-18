from typing import Protocol


class TrendProvider(Protocol):
    def fetch_candidates(self, limit: int = 30) -> list[dict]: ...


class ScriptProvider(Protocol):
    def create_script(self, topic: str, sources: list[str]) -> dict: ...


class MediaProvider(Protocol):
    def render_reel(self, script: dict) -> dict: ...


class Publisher(Protocol):
    def publish_reel(self, media_url: str, caption: str) -> dict: ...
