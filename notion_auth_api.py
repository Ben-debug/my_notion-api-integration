# notion_auth_api.py
"""Notion Authentication API客户端，封装Authentication端点操作"""
from typing import Dict, Any, Optional
import json
import urllib.parse
import requests
from dataclasses import dataclass
from notion_api_client import NotionAPIClient

@dataclass
class TokenResponse:
    """令牌响应对象"""
    access_token: str
    token_type: str
    bot_id: str
    workspace_id: Optional[str] = None
    workspace_name: Optional[str] = None
    owner: Optional[Dict[str, Any]] = None
    duplicated_template_id: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TokenResponse':
        """从字典创建TokenResponse对象
        
        Args:
            data (Dict[str, Any]): 令牌响应数据
            
        Returns:
            TokenResponse: 令牌响应对象
        """
        return cls(
            access_token=data["access_token"],
            token_type=data["token_type"],
            bot_id=data["bot_id"],
            workspace_id=data.get("workspace_id"),
            workspace_name=data.get("workspace_name"),
            owner=data.get("owner"),
            duplicated_template_id=data.get("duplicated_template_id")
        )


@dataclass
class IntrospectResponse:
    """令牌检查响应对象"""
    bot_id: str
    owner: Dict[str, Any]
    workspace_id: Optional[str] = None
    workspace_name: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'IntrospectResponse':
        """从字典创建IntrospectResponse对象
        
        Args:
            data (Dict[str, Any]): 令牌检查响应数据
            
        Returns:
            IntrospectResponse: 令牌检查响应对象
        """
        return cls(
            bot_id=data["bot_id"],
            owner=data["owner"],
            workspace_id=data.get("workspace_id"),
            workspace_name=data.get("workspace_name")
        )


@dataclass
class RefreshResponse:
    """令牌刷新响应对象"""
    access_token: str
    token_type: str
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RefreshResponse':
        """从字典创建RefreshResponse对象
        
        Args:
            data (Dict[str, Any]): 令牌刷新响应数据
            
        Returns:
            RefreshResponse: 令牌刷新响应对象
        """
        return cls(
            access_token=data["access_token"],
            token_type=data["token_type"]
        )


class NotionAuthAPI:
    """Notion Authentication API客户端"""
    
    def __init__(self, client_id: str, client_secret: str, redirect_uri: Optional[str] = None, 
                 notion_version: str = "2025-09-03"):
        """初始化Notion Authentication API客户端
        
        Args:
            client_id (str): Notion集成的客户端ID
            client_secret (str): Notion集成的客户端密钥
            redirect_uri (Optional[str]): 重定向URI
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.client_id = client_id
        self.client_secret = client_secret
        self.redirect_uri = redirect_uri
        self.client = NotionAPIClient("", notion_version)  # 认证不需要API密钥
        
    def _get_auth_headers(self) -> Dict[str, str]:
        """获取认证请求头"""
        return {
            "Content-Type": "application/json"
        }
    
    def _get_basic_auth(self) -> requests.auth.HTTPBasicAuth:
        """获取基本认证信息"""
        return requests.auth.HTTPBasicAuth(self.client_id, self.client_secret)
    
    def create_token(self, code: str, redirect_uri: Optional[str] = None) -> TokenResponse:
        """创建访问令牌
        
        Args:
            code (str): OAuth授权码
            redirect_uri (Optional[str]): 重定向URI
            
        Returns:
            TokenResponse: 令牌响应对象
            
        示例:
            # 创建访问令牌
            token_response = client.create_token(
                code="oauth_authorization_code"
            )
        """
        # 构建请求数据
        data = {
            "grant_type": "authorization_code",
            "code": code
        }
        
        # 如果提供了redirect_uri或者初始化时设置了redirect_uri，则添加到请求数据中
        final_redirect_uri = redirect_uri or self.redirect_uri
        if final_redirect_uri:
            data["redirect_uri"] = final_redirect_uri
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            "/oauth/token",
            headers=self._get_auth_headers(),
            auth=self._get_basic_auth(),
            data=json.dumps(data)
        )
        return TokenResponse.from_dict(response.json())
    
    def introspect_token(self, token: str) -> IntrospectResponse:
        """检查令牌
        
        Args:
            token (str): 要检查的令牌
            
        Returns:
            IntrospectResponse: 令牌检查响应对象
            
        示例:
            # 检查令牌
            introspect_response = client.introspect_token(
                token="access_token"
            )
        """
        # 构建请求数据
        data = {
            "token": token
        }
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            "/oauth/token/introspect",
            headers=self._get_auth_headers(),
            auth=self._get_basic_auth(),
            data=json.dumps(data)
        )
        return IntrospectResponse.from_dict(response.json())
    
    def revoke_token(self, token: str) -> bool:
        """撤销令牌
        
        Args:
            token (str): 要撤销的令牌
            
        Returns:
            bool: 撤销成功返回True，否则返回False
            
        示例:
            # 撤销令牌
            success = client.revoke_token(
                token="access_token"
            )
        """
        # 构建请求数据
        data = {
            "token": token
        }
            
        # 发送POST请求
        try:
            response = self.client._make_request(
                "POST",
                "/oauth/token/revoke",
                headers=self._get_auth_headers(),
                auth=self._get_basic_auth(),
                data=json.dumps(data)
            )
            
            # 撤销令牌成功时返回200状态码
            return response.status_code == 200
        except Exception:
            # 如果出现异常，返回False
            return False
    
    def refresh_token(self, refresh_token: str) -> RefreshResponse:
        """刷新令牌
        
        Args:
            refresh_token (str): 刷新令牌
            
        Returns:
            RefreshResponse: 令牌刷新响应对象
            
        示例:
            # 刷新令牌
            refresh_response = client.refresh_token(
                refresh_token="refresh_token"
            )
        """
        # 构建请求数据
        data = {
            "grant_type": "refresh_token",
            "refresh_token": refresh_token
        }
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            "/oauth/token",
            headers=self._get_auth_headers(),
            auth=self._get_basic_auth(),
            data=json.dumps(data)
        )
        return RefreshResponse.from_dict(response.json())