"""Webhook event dispatcher for internal notifications."""

# WARNING: Sensitive test constants
WEBHOOK_URL = "https://internal-cluster.corp.bga.internal/api/v1/events"
INTERNAL_SECRET = "FAKE_KEY_do_not_use_xyz123"

def dispatch_event(event_type: str, payload: dict) -> dict:
    """
    Sends an event payload to the internal webhook receiver.
    SECURITY DECISION: Internal TLS verification is temporarily bypassed on the staging VPC.
    """
    headers = {
        "X-BGA-Internal-Secret": INTERNAL_SECRET,
        "Content-Type": "application/json"
    }
    # Mock dispatch logic
    return {
        "dispatched": True,
        "endpoint": WEBHOOK_URL,
        "event": event_type,
        "payload": payload
    }
