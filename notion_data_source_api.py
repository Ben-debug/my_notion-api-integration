# notion_data_source_api.py
"""Notion Data Source API客户端，封装Data Sources端点操作"""
from typing import Dict, Any, Optional, List, Union, Generator
import json
from data_source import DataSource
from page import Page
from filter import Filter
from notion_api_client import NotionAPIClient

class NotionDataSourceAPI:
    """Notion Data Source API客户端"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion Data Source API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.client = NotionAPIClient(api_key, notion_version)
        
    
    def create_data_source(self, database_id: str, name: str, 
                          properties: Optional[Dict[str, Any]] = None) -> DataSource:
        """创建数据源
        
        Args:
            database_id (str): 数据库ID
            name (str): 数据源名称
            properties (Optional[Dict[str, Any]]): 数据源属性模式
            
        Returns:
            DataSource: 创建的数据源对象
            
        示例:
            data_source = client.create_data_source(
                database_id="database_id",
                name="New Data Source",
                properties={
                    "Name": {
                        "title": {}
                    }
                }
            )
        """
        # 构建请求数据
        data = {
            "parent": {
                "type": "database_id",
                "database_id": database_id
            },
            "name": name
        }
        
        if properties is not None:
            data["properties"] = properties
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            "/data_sources",
            data=json.dumps(data)
        )
        return DataSource.from_dict(response.json())
    
    def retrieve_data_source(self, data_source_id: str) -> DataSource:
        """获取数据源信息
        
        Args:
            data_source_id (str): 数据源ID
            
        Returns:
            DataSource: 数据源对象
            
        示例:
            data_source = client.retrieve_data_source("data_source_id")
        """
        # 发送GET请求
        response = self.client._make_request(
            "GET",
            f"/data_sources/{data_source_id}"
        )
        return DataSource.from_dict(response.json())
    
    def update_data_source(self, data_source_id: str,
                          name: Optional[str] = None,
                          description: Optional[List[Dict[str, Any]]] = None,
                          properties: Optional[Dict[str, Any]] = None,
                          is_archived: Optional[bool] = None,
                          parent: Optional[Dict[str, Any]] = None,
                          icon: Optional[Dict[str, Any]] = None) -> DataSource:
        """更新数据源属性
        
        Args:
            data_source_id (str): 数据源ID
            name (Optional[str]): 数据源名称
            description (Optional[List[Dict[str, Any]]]): 数据源描述
            properties (Optional[Dict[str, Any]]): 数据源属性
            is_archived (Optional[bool]): 是否归档数据源
            parent (Optional[Dict[str, Any]]): 父级对象（用于移动数据源到不同数据库）
            icon (Optional[Dict[str, Any]]): 数据源图标
            
        Returns:
            DataSource: 更新后的数据源对象
            
        示例:
            data_source = client.update_data_source(
                data_source_id="data_source_id",
                name="Updated Data Source Name"
            )
        """
        # 构建请求数据
        data = {}
        
        if name is not None:
            data["name"] = name
            
        if description is not None:
            data["description"] = description
            
        if properties is not None:
            data["properties"] = properties
            
        if is_archived is not None:
            data["is_archived"] = is_archived
            
        if parent is not None:
            data["parent"] = parent
            
        if icon is not None:
            data["icon"] = icon
            
        # 发送PATCH请求
        response = self.client._make_request(
            "PATCH",
            f"/data_sources/{data_source_id}",
            data=json.dumps(data)
        )
        return DataSource.from_dict(response.json())
    
    def update_data_source_properties(self, data_source_id: str,
                                     properties: Dict[str, Any]) -> DataSource:
        """更新数据源属性
        
        Args:
            data_source_id (str): 数据源ID
            properties (Dict[str, Any]): 要更新的属性
            
        Returns:
            DataSource: 更新后的数据源对象
            
        示例:
            # 重命名属性
            data_source = client.update_data_source_properties(
                data_source_id="data_source_id",
                properties={
                    "Old Property Name": {
                        "name": "New Property Name"
                    }
                }
            )
            
            # 删除属性
            data_source = client.update_data_source_properties(
                data_source_id="data_source_id",
                properties={
                    "Property To Delete": None
                }
            )
        """
        # 构建请求数据
        data = {
            "properties": properties
        }
        
        # 发送PATCH请求
        response = self.client._make_request(
            "PATCH",
            f"/data_sources/{data_source_id}",
            data=json.dumps(data)
        )
        return DataSource.from_dict(response.json())
    
    def query_data_source(self, data_source_id: str,
                         filter: Optional[Dict[str, Any]] = None,
                         sorts: Optional[List[Dict[str, Any]]] = None,
                         start_cursor: Optional[str] = None,
                         page_size: Optional[int] = None,
                         filter_properties: Optional[List[str]] = None) -> Dict[str, Any]:
        """查询数据源中的页面
        
        Args:
            data_source_id (str): 数据源ID
            filter (Optional[Dict[str, Any]]): 过滤条件，详情请参考 https://developers.notion.com/reference/filter-data-source-entries
            sorts (Optional[List[Dict[str, Any]]]): 排序条件，详情请参考 https://developers.notion.com/reference/sort-data-source-entries
            start_cursor (Optional[str]): 起始游标（用于分页）
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            filter_properties (Optional[List[str]]): 要返回的属性ID列表，用于减少响应数据大小
            
        Returns:
            Dict[str, Any]: 查询结果，包含以下字段：
                - object: 始终为"list"
                - results: 页面对象列表
                - next_cursor: 下一页的游标，如果没有更多页面则为None
                - has_more: 是否还有更多页面
                - type: 始终为"page_or_data_source"
                - page_or_data_source: 空对象
                
        分页示例:
            # 第一次查询
            result = client.query_data_source("data_source_id", page_size=50)
            
            # 如果有更多页面，使用next_cursor继续查询
            while result["has_more"]:
                result = client.query_data_source(
                    "data_source_id", 
                    start_cursor=result["next_cursor"],
                    page_size=50
                )
                # 处理当前页的结果
                for page in result["results"]:
                    print(page)
                    
        过滤示例:
            # 简单过滤
            result = client.query_data_source(
                data_source_id="data_source_id",
                filter={
                    "property": "Name",
                    "title": {
                        "contains": "Test"
                    }
                }
            )
            
            # 复合过滤
            result = client.query_data_source(
                data_source_id="data_source_id",
                filter={
                    "and": [
                        {
                            "property": "Done",
                            "checkbox": {
                                "equals": true
                            }
                        },
                        {
                            "or": [
                                {
                                    "property": "Tags",
                                    "contains": "A"
                                },
                                {
                                    "property": "Tags",
                                    "contains": "B"
                                }
                            ]
                        }
                    ]
                }
            )
            
        排序示例:
            # 单字段排序
            result = client.query_data_source(
                data_source_id="data_source_id",
                sorts=[
                    {
                        "property": "Name",
                        "direction": "ascending"
                    }
                ]
            )
            
            # 多字段排序
            result = client.query_data_source(
                data_source_id="data_source_id",
                sorts=[
                    {
                        "property": "Name",
                        "direction": "ascending"
                    },
                    {
                        "timestamp": "created_time",
                        "direction": "descending"
                    }
                ]
            )
            
        属性过滤示例:
            # 只返回指定属性
            result = client.query_data_source(
                data_source_id="data_source_id",
                filter_properties=["property_id_1", "property_id_2"]
            )
        """
        # 构建查询参数
        params = ""
        if filter_properties:
            params = "?" + "&".join([f"filter_properties={prop}" for prop in filter_properties])
        
        # 构建请求数据
        data = {}
        
        if filter is not None:
            data["filter"] = filter
            
        if sorts is not None:
            data["sorts"] = sorts
            
        if start_cursor is not None:
            data["start_cursor"] = start_cursor
            
        if page_size is not None:
            data["page_size"] = page_size
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            f"/data_sources/{data_source_id}/query{params}",
            data=json.dumps(data)
        )
        return response.json()
    
    def query_all_data_source_pages(self, data_source_id: str,
                                   filter: Optional[Dict[str, Any]] = None,
                                   sorts: Optional[List[Dict[str, Any]]] = None,
                                   page_size: Optional[int] = None,
                                   filter_properties: Optional[List[str]] = None) -> Generator[Dict[str, Any], None, None]:
        """查询数据源中的所有页面（自动处理分页，返回生成器以节省内存）
        
        Args:
            data_source_id (str): 数据源ID
            filter (Optional[Dict[str, Any]]): 过滤条件，详情请参考 https://developers.notion.com/reference/filter-data-source-entries
            sorts (Optional[List[Dict[str, Any]]]): 排序条件，详情请参考 https://developers.notion.com/reference/sort-data-source-entries
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            filter_properties (Optional[List[str]]): 要返回的属性ID列表，用于减少响应数据大小
            
        Yields:
            Dict[str, Any]: 页面对象
            
        示例:
            # 获取数据源中的所有页面
            for page in client.query_all_data_source_pages("data_source_id"):
                print(page)
            
            # 带过滤条件获取所有页面
            for page in client.query_all_data_source_pages(
                data_source_id="data_source_id",
                filter={
                    "property": "Status",
                    "status": {
                        "equals": "Done"
                    }
                }
            ):
                print(page)
            
            # 带排序和属性过滤获取所有页面
            for page in client.query_all_data_source_pages(
                data_source_id="data_source_id",
                sorts=[
                    {
                        "property": "Name",
                        "direction": "ascending"
                    }
                ],
                filter_properties=["title", "status"]
            ):
                print(page)
        """
        start_cursor = None
        
        while True:
            # 查询一页数据
            result = self.query_data_source(
                data_source_id=data_source_id,
                filter=filter,
                sorts=sorts,
                start_cursor=start_cursor,
                page_size=page_size,
                filter_properties=filter_properties
            )
            
            # 逐个返回当前页的结果
            for page in result["results"]:
                yield page
            
            # 如果没有更多页面，则退出循环
            if not result["has_more"]:
                break
                
            # 设置下一页的游标
            start_cursor = result["next_cursor"]
    
    def query_all_data_source_page_objects(self, data_source_id: str,
                                          filter: Optional[Dict[str, Any]] = None,
                                          sorts: Optional[List[Dict[str, Any]]] = None,
                                          page_size: Optional[int] = None,
                                          filter_properties: Optional[List[str]] = None) -> Generator[Page, None, None]:
        """查询数据源中的所有页面对象（自动处理分页，返回Page对象生成器）
        
        Args:
            data_source_id (str): 数据源ID
            filter (Optional[Dict[str, Any]]): 过滤条件，详情请参考 https://developers.notion.com/reference/filter-data-source-entries
            sorts (Optional[List[Dict[str, Any]]]): 排序条件，详情请参考 https://developers.notion.com/reference/sort-data-source-entries
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            filter_properties (Optional[List[str]]): 要返回的属性ID列表，用于减少响应数据大小
            
        Yields:
            Page: 页面对象
            
        示例:
            # 获取数据源中的所有页面对象
            for page in client.query_all_data_source_page_objects("data_source_id"):
                print(page.id, page.url)
            
            # 带过滤条件获取所有页面对象
            for page in client.query_all_data_source_page_objects(
                data_source_id="data_source_id",
                filter={
                    "property": "Status",
                    "status": {
                        "equals": "Done"
                    }
                }
            ):
                print(page.properties)
        """
        start_cursor = None
        
        while True:
            # 查询一页数据
            result = self.query_data_source(
                data_source_id=data_source_id,
                filter=filter,
                sorts=sorts,
                start_cursor=start_cursor,
                page_size=page_size,
                filter_properties=filter_properties
            )
            
            # 将每个页面数据转换为Page对象并返回
            for page_data in result["results"]:
                yield Page.from_dict(page_data)
            
            # 如果没有更多页面，则退出循环
            if not result["has_more"]:
                break
                
            # 设置下一页的游标
            start_cursor = result["next_cursor"]