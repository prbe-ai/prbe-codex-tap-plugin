"""prbe-codex-tap-plugin tap daemon.

Tails the active Codex rollout transcript, batches new lines, and ships them
to api.knowledge.prbe.ai/webhooks/codex. State and lifecycle are owned by
Codex's session hook — the daemon exits when the session ends.
"""

__version__ = "0.1.1"
