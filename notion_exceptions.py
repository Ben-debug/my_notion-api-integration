# notion_exceptions.py
"""Notion API异常类定义"""
from typing import Optional


class NotionAPIError(Exception):
    """Notion API基础异常类"""
    
    def __init__(self, message: str, status_code: Optional[int] = None, error_code: Optional[str] = None):
        """初始化异常
        
        Args:
            message (str): 错误消息
            status_code (Optional[int]): HTTP状态码
            error_code (Optional[str]): Notion错误码
        """
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(self.message)
        
    def __str__(self):
        if self.status_code and self.error_code:
            return f"NotionAPIError: {self.message} (Status: {self.status_code}, Code: {self.error_code})"
        elif self.status_code:
            return f"NotionAPIError: {self.message} (Status: {self.status_code})"
        elif self.error_code:
            return f"NotionAPIError: {self.message} (Code: {self.error_code})"
        else:
            return f"NotionAPIError: {self.message}"


class InvalidJsonError(NotionAPIError):
    """无效JSON异常"""
    pass


class InvalidRequestUrlError(NotionAPIError):
    """无效请求URL异常"""
    pass


class InvalidRequestError(NotionAPIError):
    """无效请求异常"""
    pass


class InvalidGrantError(NotionAPIError):
    """无效授权异常"""
    pass


class ValidationError(NotionAPIError):
    """验证错误异常"""
    pass


class MissingVersionError(NotionAPIError):
    """缺少版本异常"""
    pass


class UnauthorizedError(NotionAPIError):
    """未授权异常"""
    pass


class RestrictedResourceError(NotionAPIError):
    """受限资源异常"""
    pass


class ObjectNotFoundError(NotionAPIError):
    """对象未找到异常"""
    pass


class ConflictError(NotionAPIError):
    """冲突错误异常"""
    pass


class RateLimitedError(NotionAPIError):
    """速率限制异常"""
    def __init__(self, message: str, retry_after: Optional[int] = None):
        """初始化速率限制异常
        
        Args:
            message (str): 错误消息
            retry_after (Optional[int]): 重试等待时间（秒）
        """
        self.retry_after = retry_after
        super().__init__(message, 429, "rate_limited")
        
    def __str__(self):
        if self.retry_after:
            return f"RateLimitedError: {self.message} (Retry after: {self.retry_after} seconds)"
        else:
            return f"RateLimitedError: {self.message}"


class InternalServerError(NotionAPIError):
    """内部服务器错误异常"""
    pass


class BadGatewayError(NotionAPIError):
    """网关错误异常"""
    pass


class ServiceUnavailableError(NotionAPIError):
    """服务不可用异常"""
    pass


class GatewayTimeoutError(NotionAPIError):
    """网关超时异常"""
    pass


# 错误码到异常类的映射
ERROR_CODE_TO_EXCEPTION = {
    "invalid_json": InvalidJsonError,
    "invalid_request_url": InvalidRequestUrlError,
    "invalid_request": InvalidRequestError,
    "invalid_grant": InvalidGrantError,
    "validation_error": ValidationError,
    "missing_version": MissingVersionError,
    "unauthorized": UnauthorizedError,
    "restricted_resource": RestrictedResourceError,
    "object_not_found": ObjectNotFoundError,
    "conflict_error": ConflictError,
    "rate_limited": RateLimitedError,
    "internal_server_error": InternalServerError,
    "bad_gateway": BadGatewayError,
    "service_unavailable": ServiceUnavailableError,
    "database_connection_unavailable": ServiceUnavailableError,
    "gateway_timeout": GatewayTimeoutError
}


def raise_for_notion_error(status_code: int, error_code: str, message: str, retry_after: Optional[int] = None):
    """根据Notion API错误信息抛出相应异常
    
    Args:
        status_code (int): HTTP状态码
        error_code (str): Notion错误码
        message (str): 错误消息
        retry_after (Optional[int]): 重试等待时间（秒），用于速率限制错误
    """
    # 特殊处理速率限制错误，因为它包含retry_after信息
    if error_code == "rate_limited":
        raise RateLimitedError(message, retry_after)
    
    # 根据错误码查找对应的异常类
    exception_class = ERROR_CODE_TO_EXCEPTION.get(error_code, NotionAPIError)
    raise exception_class(message, status_code, error_code)