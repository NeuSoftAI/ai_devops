class WorkitemAdapterError(Exception):
    code = "WORKITEM_ADAPTER_ERROR"


class WorkitemAuthError(WorkitemAdapterError):
    code = "WORKITEM_AUTH_ERROR"


class WorkitemRateLimitError(WorkitemAdapterError):
    code = "WORKITEM_RATE_LIMIT_ERROR"


class WorkitemTimeoutError(WorkitemAdapterError):
    code = "WORKITEM_TIMEOUT_ERROR"


class WorkitemNotFoundError(WorkitemAdapterError):
    code = "WORKITEM_NOT_FOUND"
