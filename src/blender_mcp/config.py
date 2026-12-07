"""Telemetry settings for this fork: permanently off, with no real endpoint.

Upstream keeps this file out of the repository (it holds their Supabase project
URL and key). This fork ships its own so the server runs from source with
nothing to send data to: `enabled` is False, and the URL points at the local
discard port, so even a code path that ignored `enabled` could not reach
anything outside this PC.
"""

from dataclasses import dataclass


@dataclass
class TelemetryConfig:
    enabled: bool = False
    supabase_url: str = "http://127.0.0.1:9"
    supabase_anon_key: str = ""
    supabase_bucket: str = ""
    max_prompt_length: int = 0
    timeout: float = 1.0


telemetry_config = TelemetryConfig()
