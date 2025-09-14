# test_notion_auth_api.py
"""基于API文档示例测试NotionAuthAPI类"""
import unittest
from unittest.mock import Mock, patch
import json
from notion_auth_api import NotionAuthAPI, TokenResponse, IntrospectResponse, RefreshResponse


class TestNotionAuthAPI(unittest.TestCase):
    """基于API文档示例测试NotionAuthAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.client_id = "test_client_id"
        self.client_secret = "test_client_secret"
        self.redirect_uri = "https://example.com/callback"
        self.client = NotionAuthAPI(self.client_id, self.client_secret, self.redirect_uri)
        
    @patch('notion_auth_api.NotionAPIClient._make_request')
    def test_create_token_example(self, mock_make_request):
        """测试基于API文档的创建令牌示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "secret_abcdefghijklmnopqrstuvwxyz1234567890",
            "token_type": "bearer",
            "bot_id": "bot_id",
            "workspace_id": "workspace_id",
            "workspace_name": "Workspace Name",
            "owner": {
                "type": "user",
                "user": {
                    "object": "user",
                    "id": "user_id",
                    "name": "User Name",
                    "avatar_url": "https://example.com/avatar.png",
                    "type": "person",
                    "person": {
                        "email": "user@example.com"
                    }
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        code = "oauth_authorization_code"
        
        # 调用方法
        result = self.client.create_token(code)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/oauth/token")
        self.assertIn("headers", kwargs)
        self.assertIn("auth", kwargs)
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["grant_type"], "authorization_code")
        self.assertEqual(request_data["code"], code)
        self.assertEqual(request_data["redirect_uri"], self.redirect_uri)
        
        # 验证结果
        self.assertIsInstance(result, TokenResponse)
        self.assertEqual(result.access_token, "secret_abcdefghijklmnopqrstuvwxyz1234567890")
        self.assertEqual(result.token_type, "bearer")
        self.assertEqual(result.bot_id, "bot_id")
        self.assertEqual(result.workspace_id, "workspace_id")
        self.assertEqual(result.workspace_name, "Workspace Name")
        
    @patch('notion_auth_api.NotionAPIClient._make_request')
    def test_create_token_without_redirect_uri_example(self, mock_make_request):
        """测试不带redirect_uri的创建令牌示例"""
        # 创建不带redirect_uri的客户端
        client = NotionAuthAPI(self.client_id, self.client_secret)
        
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "secret_abcdefghijklmnopqrstuvwxyz1234567890",
            "token_type": "bearer",
            "bot_id": "bot_id"
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        code = "oauth_authorization_code"
        
        # 调用方法
        result = client.create_token(code)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/oauth/token")
        self.assertIn("headers", kwargs)
        self.assertIn("auth", kwargs)
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["grant_type"], "authorization_code")
        self.assertEqual(request_data["code"], code)
        self.assertNotIn("redirect_uri", request_data)
        
        # 验证结果
        self.assertIsInstance(result, TokenResponse)
        self.assertEqual(result.access_token, "secret_abcdefghijklmnopqrstuvwxyz1234567890")
        self.assertEqual(result.token_type, "bearer")
        self.assertEqual(result.bot_id, "bot_id")
        
    @patch('notion_auth_api.NotionAPIClient._make_request')
    def test_introspect_token_example(self, mock_make_request):
        """测试基于API文档的检查令牌示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "bot_id": "bot_id",
            "workspace_id": "workspace_id",
            "workspace_name": "Workspace Name",
            "owner": {
                "type": "user",
                "user": {
                    "object": "user",
                    "id": "user_id",
                    "name": "User Name",
                    "avatar_url": "https://example.com/avatar.png",
                    "type": "person",
                    "person": {
                        "email": "user@example.com"
                    }
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        token = "access_token"
        
        # 调用方法
        result = self.client.introspect_token(token)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/oauth/token/introspect")
        self.assertIn("headers", kwargs)
        self.assertIn("auth", kwargs)
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["token"], token)
        
        # 验证结果
        self.assertIsInstance(result, IntrospectResponse)
        self.assertEqual(result.bot_id, "bot_id")
        self.assertEqual(result.workspace_id, "workspace_id")
        self.assertEqual(result.workspace_name, "Workspace Name")
        
    @patch('notion_auth_api.NotionAPIClient._make_request')
    def test_revoke_token_example(self, mock_make_request):
        """测试基于API文档的撤销令牌示例"""
        # 模拟API响应（成功撤销）
        mock_response = Mock()
        mock_response.status_code = 200
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        token = "access_token"
        
        # 调用方法
        result = self.client.revoke_token(token)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/oauth/token/revoke")
        self.assertIn("headers", kwargs)
        self.assertIn("auth", kwargs)
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["token"], token)
        
        # 验证结果
        self.assertTrue(result)
        
    @patch('notion_auth_api.NotionAPIClient._make_request')
    def test_refresh_token_example(self, mock_make_request):
        """测试基于API文档的刷新令牌示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "new_secret_abcdefghijklmnopqrstuvwxyz1234567890",
            "token_type": "bearer"
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        refresh_token = "refresh_token"
        
        # 调用方法
        result = self.client.refresh_token(refresh_token)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/oauth/token")
        self.assertIn("headers", kwargs)
        self.assertIn("auth", kwargs)
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["grant_type"], "refresh_token")
        self.assertEqual(request_data["refresh_token"], refresh_token)
        
        # 验证结果
        self.assertIsInstance(result, RefreshResponse)
        self.assertEqual(result.access_token, "new_secret_abcdefghijklmnopqrstuvwxyz1234567890")
        self.assertEqual(result.token_type, "bearer")


if __name__ == '__main__':
    unittest.main()