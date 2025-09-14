# notion_api.py
"""Notion API客户端，封装Pages、Databases和Data Sources端点操作"""
import json
from typing import Dict, Any, Optional, List, Union, Generator
from page import Page
from database import Database
from data_source import DataSource
from block import Block
from filter import Filter
from notion_database_api import NotionDatabaseAPI
from notion_page_api import NotionPageAPI
from notion_data_source_api import NotionDataSourceAPI
from notion_search_api import NotionSearchAPI, SearchFilter
from notion_block_api import NotionBlockAPI
from notion_auth_api import NotionAuthAPI, TokenResponse, IntrospectResponse, RefreshResponse
from notion_api_client import NotionAPIClient

class NotionAPI:
    """Notion API客户端"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.api_key = api_key
        self.notion_version = notion_version
        self.base_url = "https://api.notion.com/v1"
        # 组合页面API、数据库API、数据源API、搜索API、块API和认证API
        self._page_api = NotionPageAPI(api_key, notion_version)
        self._database_api = NotionDatabaseAPI(api_key, notion_version)
        self._data_source_api = NotionDataSourceAPI(api_key, notion_version)
        self._search_api = NotionSearchAPI(api_key, notion_version)
        self._block_api = NotionBlockAPI(api_key, notion_version)
        # 创建基础客户端用于直接请求
        self._client = NotionAPIClient(api_key, notion_version)
        
    def _get_headers(self) -> Dict[str, str]:
        """获取请求头"""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Notion-Version": self.notion_version
        }
    
    # Pages API methods (委托给NotionPageAPI)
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
        return self._page_api.create_page(parent, properties, children, icon, cover)
    
    def retrieve_page(self, page_id: str) -> Page:
        """获取页面信息
        
        Args:
            page_id (str): 页面ID
            
        Returns:
            Page: 页面对象
            
        示例:
            page = client.retrieve_page("page_id")
        """
        return self._page_api.retrieve_page(page_id)
    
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
        return self._page_api.retrieve_page_property(page_id, property_id)
    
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
        return self._page_api.update_page_properties(page_id, properties, archived, icon, cover)
    
    def archive_page(self, page_id: str) -> Page:
        """归档页面
        
        Args:
            page_id (str): 页面ID
            
        Returns:
            Page: 归档后的页面对象
            
        示例:
            page = client.archive_page("page_id")
        """
        return self._page_api.archive_page(page_id)
    
    def restore_page(self, page_id: str) -> Page:
        """恢复页面
        
        Args:
            page_id (str): 页面ID
            
        Returns:
            Page: 恢复后的页面对象
            
        示例:
            page = client.restore_page("page_id")
        """
        return self._page_api.restore_page(page_id)
    
    # Databases API methods (委托给NotionDatabaseAPI)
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
        return self._database_api.create_database(
            parent, title, properties, icon, cover, is_inline
        )
    
    def retrieve_database(self, database_id: str) -> Database:
        """获取数据库信息
        
        Args:
            database_id (str): 数据库ID
            
        Returns:
            Database: 数据库对象
            
        示例:
            database = client.retrieve_database("database_id")
        """
        return self._database_api.retrieve_database(database_id)
    
    def update_database(self, database_id: str,
                       title: Optional[List[Dict[str, Any]]] = None,
                       description: Optional[List[Dict[str, Any]]] = None,
                       icon: Optional[Dict[str, Any]] = None,
                       cover: Optional[Dict[str, Any]] = None,
                       properties: Optional[Dict[str, Any]] = None,
                       is_archived: Optional[bool] = None) -> Database:
        """更新数据库属性
        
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
                }]
            )
        """
        return self._database_api.update_database(
            database_id, title, description, icon, cover, properties, is_archived
        )
    
    # Data Sources API methods (委托给NotionDataSourceAPI)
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
        return self._data_source_api.create_data_source(database_id, name, properties)
    
    def retrieve_data_source(self, data_source_id: str) -> DataSource:
        """获取数据源信息
        
        Args:
            data_source_id (str): 数据源ID
            
        Returns:
            DataSource: 数据源对象
            
        示例:
            data_source = client.retrieve_data_source("data_source_id")
        """
        return self._data_source_api.retrieve_data_source(data_source_id)
    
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
        return self._data_source_api.update_data_source(
            data_source_id, name, description, properties, is_archived, parent, icon)
    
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
        return self._data_source_api.update_data_source_properties(data_source_id, properties)
    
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
        return self._data_source_api.query_data_source(
            data_source_id, filter, sorts, start_cursor, page_size, filter_properties)
    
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
        return self._data_source_api.query_all_data_source_pages(
            data_source_id, filter, sorts, page_size, filter_properties)
    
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
        return self._data_source_api.query_all_data_source_page_objects(
            data_source_id, filter, sorts, page_size, filter_properties)
    
    # Search API methods (委托给NotionSearchAPI)
    def search(self, query: Optional[str] = None,
              filter: Optional[SearchFilter] = None,
              sort: Optional[Dict[str, str]] = None,
              start_cursor: Optional[str] = None,
              page_size: Optional[int] = None) -> Dict[str, Any]:
        """搜索页面和数据库
        
        Args:
            query (Optional[str]): 搜索查询字符串，匹配标题中包含该字符串的页面或数据库
            filter (Optional[SearchFilter]): 过滤器，限制搜索结果为页面或数据库
            sort (Optional[Dict[str, str]]): 排序参数
            start_cursor (Optional[str]): 起始游标（用于分页）
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            
        Returns:
            Dict[str, Any]: 搜索结果，包含以下字段：
                - object: 始终为"list"
                - results: 搜索结果列表，包含页面和数据库对象
                - next_cursor: 下一页的游标，如果没有更多结果则为None
                - has_more: 是否还有更多结果
                - type: 始终为"object"
                - object: 空对象
                
        示例:
            # 搜索所有共享的页面和数据库
            result = client.search()
            
            # 搜索标题中包含"购物"的页面和数据库
            result = client.search(query="购物")
            
            # 只搜索页面
            result = client.search(filter=SearchFilter(value="page"))
            
            # 只搜索数据库
            result = client.search(filter=SearchFilter(value="database"))
            
            # 分页搜索
            result = client.search(page_size=50)
            while result["has_more"]:
                result = client.search(
                    start_cursor=result["next_cursor"],
                    page_size=50
                )
        """
        return self._search_api.search(query, filter, sort, start_cursor, page_size)
    
    def search_all(self, query: Optional[str] = None,
                  filter: Optional[SearchFilter] = None,
                  sort: Optional[Dict[str, str]] = None,
                  page_size: Optional[int] = None) -> Generator[Dict[str, Any], None, None]:
        """搜索所有页面和数据库（自动处理分页）
        
        Args:
            query (Optional[str]): 搜索查询字符串，匹配标题中包含该字符串的页面或数据库
            filter (Optional[SearchFilter]): 过滤器，限制搜索结果为页面或数据库
            sort (Optional[Dict[str, str]]): 排序参数
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            
        Yields:
            Dict[str, Any]: 搜索结果中的单个对象（页面或数据库）
            
        示例:
            # 获取所有搜索结果
            for result in client.search_all(query="购物"):
                print(result["id"], result["title"])
                
            # 只获取页面
            for result in client.search_all(filter=SearchFilter(value="page")):
                print(result["id"], result["url"])
        """
        return self._search_api.search_all(query, filter, sort, page_size)
    
    # Block API methods (委托给NotionBlockAPI)
    def retrieve_block(self, block_id: str) -> Block:
        """获取块信息
        
        Args:
            block_id (str): 块ID
            
        Returns:
            Block: 块对象
            
        示例:
            block = client.retrieve_block("block_id")
        """
        return self._block_api.retrieve_block(block_id)
    
    def update_block(self, block_id: str, **kwargs) -> Block:
        """更新块内容
        
        Args:
            block_id (str): 块ID
            **kwargs: 块特定类型的更新字段
            
        Returns:
            Block: 更新后的块对象
            
        示例:
            # 更新段落块文本
            block = client.update_block(
                block_id="block_id",
                paragraph={
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Updated content"
                            }
                        }
                    ]
                }
            )
            
            # 更新待办事项块
            block = client.update_block(
                block_id="block_id",
                to_do={
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Updated to-do item"
                            }
                        }
                    ],
                    "checked": True
                }
            )
            
            # 更新标题块（可切换）
            block = client.update_block(
                block_id="block_id",
                heading_1={
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Updated heading"
                            }
                        }
                    ]
                },
                is_toggleable=True
            )
        """
        return self._block_api.update_block(block_id, **kwargs)
    
    def delete_block(self, block_id: str) -> Block:
        """删除块（将其移至回收站）
        
        Args:
            block_id (str): 块ID
            
        Returns:
            Block: 已删除的块对象
            
        示例:
            block = client.delete_block("block_id")
        """
        return self._block_api.delete_block(block_id)
    
    def retrieve_block_children(self, block_id: str,
                               start_cursor: Optional[str] = None,
                               page_size: Optional[int] = None) -> Dict[str, Any]:
        """获取块的子块
        
        Args:
            block_id (str): 块ID
            start_cursor (Optional[str]): 起始游标（用于分页）
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            
        Returns:
            Dict[str, Any]: 子块列表，包含以下字段：
                - object: 始终为"list"
                - results: 子块对象列表
                - next_cursor: 下一页的游标，如果没有更多页面则为None
                - has_more: 是否还有更多页面
                
        分页示例:
            # 第一次获取子块
            result = client.retrieve_block_children("block_id", page_size=50)
            
            # 如果有更多子块，使用next_cursor继续获取
            while result["has_more"]:
                result = client.retrieve_block_children(
                    "block_id",
                    start_cursor=result["next_cursor"],
                    page_size=50
                )
                # 处理当前页的结果
                for block in result["results"]:
                    print(block)
        """
        return self._block_api.retrieve_block_children(block_id, start_cursor, page_size)
    
    def retrieve_all_block_children(self, block_id: str,
                                   page_size: Optional[int] = None) -> Generator[Block, None, None]:
        """获取块的所有子块（自动处理分页，返回Block对象生成器）
        
        Args:
            block_id (str): 块ID
            page_size (Optional[int]): 页面大小，最大值为100，默认值为100
            
        Yields:
            Block: 子块对象
            
        示例:
            # 获取块的所有子块
            for block in client.retrieve_all_block_children("block_id"):
                print(block.id, block.type)
        """
        return self._block_api.retrieve_all_block_children(block_id, page_size)
    
    def append_block_children(self, block_id: str, 
                             children: List[Dict[str, Any]],
                             after: Optional[str] = None) -> Dict[str, Any]:
        """向块追加子块
        
        Args:
            block_id (str): 父块ID
            children (List[Dict[str, Any]]): 要追加的子块列表，最多100个
            after (Optional[str]): 新块将被追加到此块ID之后
            
        Returns:
            Dict[str, Any]: 新创建的子块列表，包含以下字段：
                - object: 始终为"list"
                - results: 新创建的子块对象列表
                - next_cursor: 下一页的游标，如果没有更多页面则为None
                - has_more: 是否还有更多页面
                
        示例:
            # 追加子块
            result = client.append_block_children(
                block_id="block_id",
                children=[
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": "This is a paragraph block."
                                    }
                                }
                            ]
                        }
                    },
                    {
                        "object": "block",
                        "type": "heading_2",
                        "heading_2": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": "This is a heading block."
                                    }
                                }
                            ]
                        }
                    }
                ]
            )
            
            # 在指定块之后追加子块
            result = client.append_block_children(
                block_id="block_id",
                children=[
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [
                                {
                                    "type": "text",
                                    "text": {
                                        "content": "This block will be inserted after the specified block."
                                    }
                                }
                            ]
                        }
                    }
                ],
                after="previous_block_id"
            )
        """
        return self._block_api.append_block_children(block_id, children, after)
    
    # Authentication API methods
    def init_auth_api(self, client_id: str, client_secret: str, redirect_uri: Optional[str] = None) -> None:
        """初始化认证API
        
        Args:
            client_id (str): 集成的客户端ID
            client_secret (str): 集成的客户端密钥
            redirect_uri (Optional[str]): 重定向URI
        """
        self._auth_api = NotionAuthAPI(client_id, client_secret, redirect_uri)
    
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
        if not hasattr(self, '_auth_api'):
            raise RuntimeError("Authentication API not initialized. Call init_auth_api first.")
        return self._auth_api.create_token(code, redirect_uri)
    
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
        if not hasattr(self, '_auth_api'):
            raise RuntimeError("Authentication API not initialized. Call init_auth_api first.")
        return self._auth_api.introspect_token(token)
    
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
        if not hasattr(self, '_auth_api'):
            raise RuntimeError("Authentication API not initialized. Call init_auth_api first.")
        return self._auth_api.revoke_token(token)
    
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
        if not hasattr(self, '_auth_api'):
            raise RuntimeError("Authentication API not initialized. Call init_auth_api first.")
        return self._auth_api.refresh_token(refresh_token)