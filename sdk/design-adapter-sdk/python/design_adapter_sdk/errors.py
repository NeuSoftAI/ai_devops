class AdapterError(Exception):
    code = "ADAPTER_ERROR"


class AuthError(AdapterError):
    code = "AUTH_ERROR"


class RateLimitError(AdapterError):
    code = "RATE_LIMIT_ERROR"


class TimeoutError(AdapterError):
    code = "TIMEOUT_ERROR"


class NotSupportedError(AdapterError):
    code = "NOT_SUPPORTED"
