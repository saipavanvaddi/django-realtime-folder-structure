class BackendError(Exception):
    """Base exception for backend errors."""


class IntegrationError(BackendError):
    """Raised when an external integration fails."""


class WebhookError(BackendError):
    """Raised when webhook processing fails."""
