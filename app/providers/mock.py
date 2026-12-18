class MockTrendProvider:
    def fetch_candidates(self, limit: int = 30) -> list[dict]:
        return [
            {
                "topic": "How AI coding agents are changing software development",
                "source_url": "https://news.ycombinator.com/",
                "source_name": "Hacker News",
            }
        ][:limit]


class MockScriptProvider:
    def create_script(self, topic: str, sources: list[str]) -> dict:
        return {
            "hook": f"What developers should know about: {topic}",
            "scenes": [
                {"narration": "A short, source-grounded explanation."},
                {"narration": "Why it matters and what to watch next."},
            ],
            "sources": sources,
            "requires_fact_review": True,
        }


class DisabledPublisher:
    def publish_reel(self, media_url: str, caption: str) -> dict:
        raise RuntimeError("Publishing is disabled until the official Meta API is configured.")
