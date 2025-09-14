# notion_search_api.py
"""Notion Search API客户端，封装Search端点操作"""
from typing import Dict, Any, Optional, List, Union, Generator
import json
from page import Page
from database import Database
from notion_api_client import NotionAPIClient


class SearchFilter:
    """搜索过滤器"""
    
    def __init__(self, value: str, property: str = "object"):
        """初始化搜索过滤器
        
        Args:
            value (str): 过滤值，"page" 或 "database"
            property (str): 过滤属性，默认为"object"
        """
        if value not in ["page", "database"]:
            raise ValueError("Filter value must be 'page' or 'database'")
        if property != "object":
            raise ValueError("Filter property must be 'object'")
            
        self.value = value
        self.property = property
    
    def to_dict(self) -> Dict[str, str]:
        """转换为字典格式
        
        Returns:
            Dict[str, str]: 过滤器字典
        """
        return {
            "value": self.value,
            "property": self.property
        }


class NotionSearchAPI:
    """Notion Search API客户端"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion Search API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.client = NotionAPIClient(api_key, notion_version)
    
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
        # 构建请求数据
        data = {}
        
        if query is not None:
            data["query"] = query
            
        if filter is not None:
            data["filter"] = filter.to_dict()
            
        if sort is not None:
            data["sort"] = sort
            
        if start_cursor is not None:
            data["start_cursor"] = start_cursor
            
        if page_size is not None:
            data["page_size"] = page_size
            
        # 发送POST请求
        response = self.client._make_request(
            "POST",
            f"{self.client.base_url}/search",
            data=json.dumps(data)
        )
        return response.json()
    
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
        start_cursor = None
        
        while True:
            # 查询一页数据
            result = self.search(
                query=query,
                filter=filter,
                sort=sort,
                start_cursor=start_cursor,
                page_size=page_size
            )
            
            # 逐个返回当前页的结果
            for item in result["results"]:
                yield item
            
            # 如果没有更多结果，则退出循环
            if not result["has_more"]:
                break
                
            # 设置下一页的游标
            start_cursor = result["next_cursor"]