import time
import json
import requests
from typing import Dict, Any, Optional, List, Union
from page import Page
from notion_exceptions import raise_for_notion_error, RateLimitedError

class NotionAPIClient:
    """Notion API客户端基础类"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.api_key = api_key
        self.notion_version = notion_version
        self.base_url = "https://api.notion.com/v1"
        # 重试相关配置
        self.max_retries = 3
        self.retry_delay = 1  # 基础重试延迟（秒）
        
    def _get_headers(self) -> Dict[str, str]:
        """获取请求头"""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Notion-Version": self.notion_version
        }
    
    def _make_request(self, method: str, url: str, **kwargs) -> requests.Response:
        """发送HTTP请求并处理重试逻辑
        
        Args:
            method (str): HTTP方法（GET, POST, PATCH, DELETE等）
            url (str): 请求URL
            **kwargs: 其他请求参数
            
        Returns:
            requests.Response: HTTP响应对象
            
        Raises:
            RateLimitedError: 当请求被速率限制且重试次数用尽时
            Exception: 其他Notion API错误
        """
        # 添加默认请求头
        if 'headers' not in kwargs:
            kwargs['headers'] = {}
        kwargs['headers'].update(self._get_headers())
        
        last_exception = None
        
        # 重试逻辑
        for attempt in range(self.max_retries + 1):
            try:
                response = requests.request(method, url, **kwargs)
                
                # 检查是否是速率限制错误
                if response.status_code == 429:
                    # 获取重试等待时间
                    retry_after = None
                    if 'Retry-After' in response.headers:
                        try:
                            retry_after = int(response.headers['Retry-After'])
                        except (ValueError, TypeError):
                            retry_after = None
                    
                    # 如果不是最后一次重试，等待后继续重试
                    if attempt < self.max_retries:
                        # 使用Retry-After头指定的时间，如果没有则使用指数退避
                        wait_time = retry_after if retry_after is not None else (self.retry_delay * (2 ** attempt))
                        time.sleep(wait_time)
                        continue
                    else:
                        # 最后一次重试仍然被限制，抛出异常
                        error_data = response.json() if response.content else {}
                        message = error_data.get("message", "Rate limit exceeded")
                        raise RateLimitedError(message, retry_after)
                
                # 检查其他错误状态码
                if not response.ok:
                    # 尝试解析错误响应
                    try:
                        error_data = response.json()
                        error_code = error_data.get("code")
                        message = error_data.get("message", f"HTTP {response.status_code}")
                        raise_for_notion_error(response.status_code, error_code, message)
                    except (json.JSONDecodeError, KeyError):
                        # 如果无法解析错误响应，抛出通用异常
                        response.raise_for_status()
                
                # 成功响应
                return response
                
            except RateLimitedError:
                # 直接重新抛出速率限制异常
                raise
            except Exception as e:
                last_exception = e
                # 如果不是最后一次重试，等待后继续
                if attempt < self.max_retries:
                    time.sleep(self.retry_delay * (2 ** attempt))
                    continue
                else:
                    # 最后一次重试仍然失败，抛出异常
                    raise
        
        # 如果循环结束仍未返回，抛出最后一个异常
        if last_exception:
            raise last_exception
        
        # 理论上不会到达这里
        raise Exception("Unexpected error in request processing")
    
    def create_page(self, parent: Dict[str, Any], properties: Dict[str, Any], 
                   children: Optional[List[Dict[str, Any]]] = None, 
                   icon: Optional[Dict[str, Any]] = None,
                   cover: Optional[Dict[str, Any]] = None) -> Page:
        """创建新页面（包含错误处理和重试机制）"""
        # 构建请求数据
        data = {
            "parent": parent,
            "properties": properties
        }
        
        if children is not None:
            data["children"] = children
            
        if icon is not None:
            data["icon"] = icon
            
        if cover is not None:
            data["cover"] = cover
            
        # 使用通用请求方法
        response = self._make_request("POST", f"{self.base_url}/pages", 
                                   data=json.dumps(data))
        return Page.from_dict(response.json())
    
    def retrieve_page(self, page_id: str) -> Page:
        """获取页面信息（包含错误处理和重试机制）"""
        response = self._make_request("GET", f"{self.base_url}/pages/{page_id}")
        return Page.from_dict(response.json())
    
    def retrieve_page_property(self, page_id: str, property_id: str) -> Dict[str, Any]:
        """获取页面属性项（包含错误处理和重试机制）"""
        response = self._make_request("GET", 
                                   f"{self.base_url}/pages/{page_id}/properties/{property_id}")
        return response.json()
    
    def update_page_properties(self, page_id: str, properties: Dict[str, Any],
                              archived: Optional[bool] = None,
                              icon: Optional[Dict[str, Any]] = None,
                              cover: Optional[Dict[str, Any]] = None) -> Page:
        """更新页面属性（包含错误处理和重试机制）"""
        # 构建请求数据
        data = {}
        
        if properties:
            data["properties"] = properties
            
        if archived is not None:
            data["archived"] = archived
            
        if icon is not None:
            data["icon"] = icon
            
        if cover is not None:
            data["cover"] = cover
            
        response = self._make_request("PATCH", 
                                   f"{self.base_url}/pages/{page_id}",
                                   data=json.dumps(data))
        return Page.from_dict(response.json())
    
    def archive_page(self, page_id: str) -> Page:
        """归档页面
        
        Args:
            page_id (str): 页面ID
            
        Returns:
            Page: 归档后的页面对象
            
        示例:
            page = client.archive_page("page_id")
        """
        return self.update_page_properties(page_id, {}, archived=True)
    
    def restore_page(self, page_id: str) -> Page:
        """恢复页面
        
        Args:
            page_id (str): 页面ID
            
        Returns:
            Page: 恢复后的页面对象
            
        示例:
            page = client.restore_page("page_id")
        """
        return self.update_page_properties(page_id, {}, archived=False)