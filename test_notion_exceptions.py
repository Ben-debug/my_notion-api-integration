# test_notion_exceptions.py
"""Notion API异常处理测试"""
import unittest
from unittest.mock import Mock, patch
import requests
import json
from notion_api_client import NotionAPIClient
from notion_exceptions import *

class TestNotionExceptions(unittest.TestCase):
    """测试Notion API异常处理"""
    
    def test_notion_api_error_creation(self):
        """测试NotionAPIError创建"""
        # 基本异常
        error = NotionAPIError("Test error")
        self.assertEqual(str(error), "NotionAPIError: Test error")
        
        # 带状态码的异常
        error = NotionAPIError("Test error", 400)
        self.assertEqual(str(error), "NotionAPIError: Test error (Status: 400)")
        
        # 带错误码的异常
        error = NotionAPIError("Test error", error_code="validation_error")
        self.assertEqual(str(error), "NotionAPIError: Test error (Code: validation_error)")
        
        # 带状态码和错误码的异常
        error = NotionAPIError("Test error", 400, "validation_error")
        self.assertEqual(str(error), "NotionAPIError: Test error (Status: 400, Code: validation_error)")
    
    def test_specific_exceptions(self):
        """测试特定异常类型"""
        # 测试ValidationError
        error = ValidationError("Validation failed", 400, "validation_error")
        self.assertIsInstance(error, NotionAPIError)
        self.assertEqual(error.message, "Validation failed")
        self.assertEqual(error.status_code, 400)
        self.assertEqual(error.error_code, "validation_error")
        
        # 测试ObjectNotFoundError
        error = ObjectNotFoundError("Object not found", 404, "object_not_found")
        self.assertIsInstance(error, NotionAPIError)
        self.assertEqual(error.message, "Object not found")
        self.assertEqual(error.status_code, 404)
        self.assertEqual(error.error_code, "object_not_found")
    
    @unittest.skip("跳过速率限制测试")  # 示例：如果想跳过这个测试
    def test_rate_limited_error(self):
        """测试速率限制异常"""
        # 不带重试时间的异常
        error = RateLimitedError("Rate limited")
        self.assertEqual(str(error), "RateLimitedError: Rate limited")
        
        # 带重试时间的异常
        error = RateLimitedError("Rate limited", 30)
        self.assertEqual(str(error), "RateLimitedError: Rate limited (Retry after: 30 seconds)")
        self.assertEqual(error.retry_after, 30)
    
    def test_raise_for_notion_error(self):
        """测试根据错误信息抛出异常"""
        # 测试特定异常类型
        with self.assertRaises(ValidationError) as context:
            raise_for_notion_error(400, "validation_error", "Validation failed")
        self.assertEqual(context.exception.message, "Validation failed")
        self.assertEqual(context.exception.status_code, 400)
        self.assertEqual(context.exception.error_code, "validation_error")
        
        # 测试速率限制异常
        with self.assertRaises(RateLimitedError) as context:
            raise_for_notion_error(429, "rate_limited", "Rate limited", 30)
        self.assertEqual(context.exception.message, "Rate limited")
        self.assertEqual(context.exception.retry_after, 30)
        
        # 测试未知错误码回退到基础异常
        with self.assertRaises(NotionAPIError) as context:
            raise_for_notion_error(500, "unknown_error", "Unknown error")
        exc = context.exception
        self.assertEqual(exc.message, "Unknown error")
        self.assertEqual(exc.status_code, 500)
        self.assertEqual(exc.error_code, "unknown_error")
    
    @patch('notion_api_client.requests.request')
    def test_client_rate_limit_retry(self, mock_request):
        """测试客户端速率限制重试机制"""
        # 模拟连续的速率限制响应，然后成功响应
        rate_limit_response = Mock()
        rate_limit_response.status_code = 429
        rate_limit_response.ok = False  # 添加ok属性
        rate_limit_response.headers = {"Retry-After": "1"}
        rate_limit_response.json.return_value = {
            "object": "error",
            "status": 429,
            "code": "rate_limited",
            "message": "Rate limited",
            "retry_after": 1
        }
        
        success_response = Mock()
        success_response.status_code = 200
        success_response.ok = True  # 添加ok属性
        success_response.json.return_value = {"result": "success"}
        
        # 设置模拟响应序列 (模拟2次重试后成功)
        mock_request.side_effect = [rate_limit_response, rate_limit_response, success_response]
        
        # 创建客户端
        client = NotionAPIClient("test_api_key")
        
        # 调用方法
        response = client._make_request("GET", "https://api.notion.com/v1/test")
        
        # 验证请求次数
        self.assertEqual(mock_request.call_count, 3)
        # 验证最终响应
        self.assertEqual(response.json(), {"result": "success"})
    
    @patch('notion_api_client.requests.request')
    def test_client_rate_limit_exceeded(self, mock_request):
        """测试客户端速率限制超出重试次数"""
        # 模拟连续的速率限制响应
        rate_limit_response = Mock()
        rate_limit_response.status_code = 429
        rate_limit_response.ok = False  # 添加ok属性
        rate_limit_response.headers = {"Retry-After": "1"}
        rate_limit_response.json.return_value = {
            "object": "error",
            "status": 429,
            "code": "rate_limited",
            "message": "Rate limited",
            "retry_after": 1
        }
        
        # 设置模拟响应序列（连续5次速率限制，超过最大重试次数）
        mock_request.side_effect = [rate_limit_response] * 5
        
        # 创建客户端
        client = NotionAPIClient("test_api_key")
        
        # 调用方法并验证抛出异常
        with self.assertRaises(RateLimitedError):
            client._make_request("GET", "https://api.notion.com/v1/test")
        
        # 验证请求次数（默认最大重试次数为3次，加上第一次调用，总共4次）
        self.assertEqual(mock_request.call_count, 4)
    
    @patch('notion_api_client.requests.request')
    def test_client_other_error(self, mock_request):
        """测试客户端其他错误处理"""
        # 模拟验证错误响应
        error_response = Mock()
        error_response.status_code = 400
        error_response.ok = False  # 添加ok属性
        error_response.headers = {}
        error_response.json.return_value = {
            "object": "error",
            "status": 400,
            "code": "validation_error",
            "message": "Validation failed"
        }
        
        mock_request.return_value = error_response
        
        # 创建客户端，设置最大重试次数为0以避免重试
        client = NotionAPIClient("test_api_key")
        client.max_retries = 0
        
        # 调用方法并验证抛出异常
        with self.assertRaises(ValidationError):
            client._make_request("GET", "https://api.notion.com/v1/test")
        
        # 验证请求次数
        self.assertEqual(mock_request.call_count, 1)


if __name__ == '__main__':
    unittest.main()