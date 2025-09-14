# notion_page_api.py
"""Notion Page API客户端，封装Pages端点操作"""
from typing import Dict, Any, Optional, List
import json
from page import Page
from notion_api_client import NotionAPIClient

class NotionPageAPI:
    """Notion Page API客户端"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion Page API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.client = NotionAPIClient(api_key, notion_version)
        
    def create_page(self, parent: Dict[str, Any], properties: Dict[str, Any], 
                   children: Optional[List[Dict[str, Any]]] = None, 
                   icon: Optional[Dict[str, Any]] = None,
                   cover: Optional[Dict[str, Any]] = None) -> Page:
        """创建新页面
        
        Args:
            parent (Dict[str, Any]): 父级对象，支持database_id, data_source_id, page_id等类型
            properties (Dict[str, Any]): 页面属性
            children (Optional[List[Dict[str, Any]]]): 页面内容块列表
            icon (Optional[Dict[str, Any]]): 页面图标
            cover (Optional[Dict[str, Any]]): 页面封面
            
        Returns:
            Page: 创建的页面对象
            
        示例:
            # 创建数据源中的页面（2025-09-03版本推荐方式）
            page = client.create_page(
                parent={"data_source_id": "data_source_id"},
                properties={
                    "Name": {
                        "title": [
                            {
                                "text": {
                                    "content": "New Page Title"
                                }
                            }
                        ]
                    }
                }
            )
            
            # 创建页面中的子页面
            page = client.create_page(
                parent={"page_id": "parent_page_id"},
                properties={
                    "title": [
                        {
                            "text": {
                                "content": "New Page Title"
                            }
                        }
                    ]
                }
            )
        """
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
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            f"{self.client.base_url}/pages",
            data=json.dumps(data)
        )
        return Page.from_dict(response.json())
    
    def retrieve_page(self, page_id: str) -> Page:
        """获取页面信息
        
        Args:
            page_id (str): 页面ID
            
        Returns:
            Page: 页面对象
            
        示例:
            page = client.retrieve_page("page_id")
        """
        # 发送GET请求
        response = self.client._make_request(
            "GET",
            f"{self.client.base_url}/pages/{page_id}"
        )
        return Page.from_dict(response.json())
    
    def retrieve_page_property(self, page_id: str, property_id: str) -> Dict[str, Any]:
        """获取页面属性项
        
        Args:
            page_id (str): 页面ID
            property_id (str): 属性ID
            
        Returns:
            Dict[str, Any]: 属性项对象
            
        示例:
            property_item = client.retrieve_page_property("page_id", "property_id")
        """
        # 发送GET请求
        response = self.client._make_request(
            "GET",
            f"{self.client.base_url}/pages/{page_id}/properties/{property_id}"
        )
        return response.json()
    
    def update_page_properties(self, page_id: str, properties: Dict[str, Any],
                              archived: Optional[bool] = None,
                              icon: Optional[Dict[str, Any]] = None,
                              cover: Optional[Dict[str, Any]] = None) -> Page:
        """更新页面属性
        
        Args:
            page_id (str): 页面ID
            properties (Dict[str, Any]): 要更新的属性
            archived (Optional[bool]): 是否归档页面
            icon (Optional[Dict[str, Any]]): 页面图标
            cover (Optional[Dict[str, Any]]): 页面封面
            
        Returns:
            Page: 更新后的页面对象
            
        示例:
            # 更新页面属性
            page = client.update_page_properties(
                page_id="page_id",
                properties={
                    "Name": {
                        "title": [
                            {
                                "text": {
                                    "content": "Updated Title"
                                }
                            }
                        ]
                    }
                }
            )
            
            # 归档页面
            page = client.update_page_properties(
                page_id="page_id",
                archived=True
            )
        """
        # 构建请求数据
        data = {
            "properties": properties
        }
        
        if archived is not None:
            data["archived"] = archived
            
        if icon is not None:
            data["icon"] = icon
            
        if cover is not None:
            data["cover"] = cover
            
        # 发送PATCH请求
        response = self.client._make_request(
            "PATCH",
            f"{self.client.base_url}/pages/{page_id}",
            data=json.dumps(data)
        )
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