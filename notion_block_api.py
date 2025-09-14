# notion_block_api.py
"""Notion Block API客户端，封装Blocks端点操作"""
from typing import Dict, Any, Optional, List, Union, Generator
import json
from block import Block
from notion_api_client import NotionAPIClient

class NotionBlockAPI:
    """Notion Block API客户端"""
    
    def __init__(self, api_key: str, notion_version: str = "2025-09-03"):
        """初始化Notion Block API客户端
        
        Args:
            api_key (str): Notion集成的API密钥
            notion_version (str): Notion API版本，默认为"2025-09-03"
        """
        self.client = NotionAPIClient(api_key, notion_version)
        
    def retrieve_block(self, block_id: str) -> Block:
        """获取块信息
        
        Args:
            block_id (str): 块ID
            
        Returns:
            Block: 块对象
            
        示例:
            block = client.retrieve_block("block_id")
        """
        # 发送GET请求
        response = self.client._make_request(
            "GET",
            f"{self.client.base_url}/blocks/{block_id}"
        )
        return Block.from_dict(response.json())
    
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
        # 构建请求数据
        data = {}
        for key, value in kwargs.items():
            data[key] = value
            
        # 发送PATCH请求
        response = self.client._make_request(
            "PATCH",
            f"{self.client.base_url}/blocks/{block_id}",
            data=json.dumps(data)
        )
        return Block.from_dict(response.json())
    
    def delete_block(self, block_id: str) -> Block:
        """删除块（将其移至回收站）
        
        Args:
            block_id (str): 块ID
            
        Returns:
            Block: 已删除的块对象
            
        示例:
            block = client.delete_block("block_id")
        """
        # 发送DELETE请求
        response = self.client._make_request(
            "DELETE",
            f"{self.client.base_url}/blocks/{block_id}"
        )
        return Block.from_dict(response.json())
    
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
        # 构建查询参数
        params = {}
        if start_cursor is not None:
            params["start_cursor"] = start_cursor
        if page_size is not None:
            params["page_size"] = page_size
            
        # 发送GET请求
        response = self.client._make_request(
            "GET",
            f"{self.client.base_url}/blocks/{block_id}/children",
            params=params
        )
        return response.json()
    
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
        start_cursor = None
        
        while True:
            # 获取一页子块数据
            result = self.retrieve_block_children(
                block_id=block_id,
                start_cursor=start_cursor,
                page_size=page_size
            )
            
            # 将每个子块数据转换为Block对象并返回
            for block_data in result["results"]:
                yield Block.from_dict(block_data)
            
            # 如果没有更多子块，则退出循环
            if not result["has_more"]:
                break
                
            # 设置下一页的游标
            start_cursor = result["next_cursor"]
    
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
        # 构建请求数据
        data = {
            "children": children
        }
        
        if after is not None:
            data["after"] = after
            
        # 发送PATCH请求
        response = self.client._make_request(
            "PATCH",
            f"{self.client.base_url}/blocks/{block_id}/children",
            data=json.dumps(data)
        )
        return response.json()