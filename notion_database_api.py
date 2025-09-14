# notion_database_api.py
"""Notion Database API客户端，封装Databases端点操作"""
from typing import Dict, Any, Optional, List
import json
from database import Database
from notion_api_client import NotionAPIClient

class NotionDatabaseAPI:
    """Notion Database API客户端"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion Database API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.client = NotionAPIClient(api_key, notion_version)
    
    def create_database(self, parent: Dict[str, Any], title: List[Dict[str, Any]],
                       properties: Dict[str, Any], 
                       icon: Optional[Dict[str, Any]] = None,
                       cover: Optional[Dict[str, Any]] = None,
                       is_inline: Optional[bool] = None) -> Database:
        """创建数据库
        
        Args:
            parent (Dict[str, Any]): 数据库的父级对象，必须是page_id类型
            title (List[Dict[str, Any]]): 数据库标题，富文本对象数组
            properties (Dict[str, Any]): 数据库属性模式
            icon (Optional[Dict[str, Any]]): 数据库图标
            cover (Optional[Dict[str, Any]]): 数据库封面
            is_inline (Optional[bool]): 是否以内联方式显示数据库
            
        Returns:
            Database: 创建的数据库对象
            
        示例:
            database = client.create_database(
                parent={"type": "page_id", "page_id": "parent_page_id"},
                title=[{
                    "type": "text",
                    "text": {
                        "content": "Grocery List"
                    }
                }],
                properties={
                    "Name": {
                        "title": {}
                    },
                    "Description": {
                        "rich_text": {}
                    },
                    "In stock": {
                        "checkbox": {}
                    }
                }
            )
        """
        # 构建请求数据
        data = {
            "parent": parent,
            "title": title,
            "properties": properties
        }
        
        if icon is not None:
            data["icon"] = icon
            
        if cover is not None:
            data["cover"] = cover
            
        if is_inline is not None:
            data["is_inline"] = is_inline
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            f"{self.client.base_url}/databases",
            data=json.dumps(data)
        )
        return Database.from_dict(response.json())
    
    def retrieve_database(self, database_id: str) -> Database:
        """获取数据库信息
        
        Args:
            database_id (str): 数据库ID
            
        Returns:
            Database: 数据库对象
            
        示例:
            database = client.retrieve_database("database_id")
        """
        # 发送GET请求
        response = self.client._make_request(
            "GET",
            f"{self.client.base_url}/databases/{database_id}"
        )
        return Database.from_dict(response.json())
    
    def update_database(self, database_id: str, 
                       title: Optional[List[Dict[str, Any]]] = None,
                       description: Optional[List[Dict[str, Any]]] = None,
                       icon: Optional[Dict[str, Any]] = None,
                       cover: Optional[Dict[str, Any]] = None,
                       properties: Optional[Dict[str, Any]] = None,
                       is_archived: Optional[bool] = None) -> Database:
        """更新数据库
        
        Args:
            database_id (str): 数据库ID
            title (Optional[List[Dict[str, Any]]]): 数据库标题
            description (Optional[List[Dict[str, Any]]]): 数据库描述
            icon (Optional[Dict[str, Any]]): 数据库图标
            cover (Optional[Dict[str, Any]]): 数据库封面
            properties (Optional[Dict[str, Any]]): 数据库属性（注意：要更新数据源属性，请使用Update a data source API）
            is_archived (Optional[bool]): 是否归档数据库
            
        Returns:
            Database: 更新后的数据库对象
            
        示例:
            database = client.update_database(
                database_id="database_id",
                title=[{
                    "type": "text",
                    "text": {
                        "content": "Updated Grocery List"
                    }
                }],
                properties={
                    "Store availability": {
                        "multi_select": {
                            "options": [
                                {
                                    "name": "Duc Loi Market",
                                    "color": "blue"
                                },
                                {
                                    "name": "Gus's Community Market",
                                    "color": "yellow"
                                }
                            ]
                        }
                    },
                    "Price": {
                        "number": {
                            "format": "euro"
                        }
                    }
                },
                icon={
                    "type": "emoji",
                    "emoji": "✅"
                }
            )
        """
        # 构建请求数据
        data = {}
        
        if title is not None:
            data["title"] = title
            
        if description is not None:
            data["description"] = description
            
        if icon is not None:
            data["icon"] = icon
            
        if cover is not None:
            data["cover"] = cover
            
        if properties is not None:
            data["properties"] = properties
            
        if is_archived is not None:
            data["is_archived"] = is_archived
            
        # 发送PATCH请求
        response = self.client._make_request(
            "PATCH",
            f"{self.client.base_url}/databases/{database_id}",
            data=json.dumps(data)
        )
        return Database.from_dict(response.json())