# test_notion_block_api.py
"""基于API文档示例测试NotionBlockAPI类"""
import unittest
from unittest.mock import Mock, patch
import json
from notion_block_api import NotionBlockAPI
from block import BlockType, Block


class TestNotionBlockAPI(unittest.TestCase):
    """基于API文档示例测试NotionBlockAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.api_key = "test_api_key"
        self.client = NotionBlockAPI(self.api_key)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_retrieve_block_example(self, mock_make_request):
        """测试基于API文档的获取块示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "block",
            "id": "9bc30ad4-9373-46a5-84ab-0a7845ee52e6",
            "parent": {
                "type": "page_id",
                "page_id": "00000000-0000-0000-0000-000000000000"
            },
            "created_time": "2022-03-08T16:43:00.000Z",
            "last_edited_time": "2022-03-08T16:43:00.000Z",
            "created_by": {
                "object": "user",
                "id": "00000000-0000-0000-0000-000000000000"
            },
            "last_edited_by": {
                "object": "user",
                "id": "00000000-0000-0000-0000-000000000000"
            },
            "has_children": False,
            "archived": False,
            "in_trash": False,
            "type": "paragraph",
            "paragraph": {
                "rich_text": [
                    {
                        "type": "text",
                        "text": {
                            "content": "Welcome to this new page!",
                            "link": None
                        },
                        "annotations": {
                            "bold": False,
                            "italic": False,
                            "strikethrough": False,
                            "underline": False,
                            "code": False,
                            "color": "default"
                        },
                        "plain_text": "Welcome to this new page!",
                        "href": None
                    }
                ],
                "color": "default"
            }
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        block = self.client.retrieve_block("9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "https://api.notion.com/v1/blocks/9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        
        # 验证结果
        self.assertEqual(block.id, "9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        self.assertEqual(block.object, "block")
        self.assertEqual(block.type, BlockType.PARAGRAPH)
        self.assertFalse(block.has_children)
        self.assertFalse(block.archived)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_update_block_example(self, mock_make_request):
        """测试基于API文档的更新块示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "block",
            "id": "9bc30ad4-9373-46a5-84ab-0a7845ee52e6",
            "parent": {
                "type": "page_id",
                "page_id": "00000000-0000-0000-0000-000000000000"
            },
            "created_time": "2022-03-08T16:43:00.000Z",
            "last_edited_time": "2022-03-08T17:00:00.000Z",
            "created_by": {
                "object": "user",
                "id": "00000000-0000-0000-0000-000000000000"
            },
            "last_edited_by": {
                "object": "user",
                "id": "00000000-0000-0000-0000-000000000000"
            },
            "has_children": False,
            "archived": False,
            "in_trash": False,
            "type": "paragraph",
            "paragraph": {
                "rich_text": [
                    {
                        "type": "text",
                        "text": {
                            "content": "Updated paragraph text",
                            "link": None
                        },
                        "annotations": {
                            "bold": False,
                            "italic": False,
                            "strikethrough": False,
                            "underline": False,
                            "code": False,
                            "color": "default"
                        },
                        "plain_text": "Updated paragraph text",
                        "href": None
                    }
                ],
                "color": "default"
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        block_data = {
            "paragraph": {
                "rich_text": [
                    {
                        "type": "text",
                        "text": {
                            "content": "Updated paragraph text"
                        }
                    }
                ]
            }
        }
        
        # 调用方法
        block = self.client.update_block("9bc30ad4-9373-46a5-84ab-0a7845ee52e6", **block_data)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/blocks/9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data, block_data)
        
        # 验证结果
        self.assertEqual(block.id, "9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        self.assertEqual(block.object, "block")
        self.assertEqual(block.type, BlockType.PARAGRAPH)
        self.assertEqual(block.last_edited_time, "2022-03-08T17:00:00.000Z")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_delete_block_example(self, mock_make_request):
        """测试基于API文档的删除块示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "block",
            "id": "9bc30ad4-9373-46a5-84ab-0a7845ee52e6",
            "parent": {
                "type": "page_id",
                "page_id": "00000000-0000-0000-0000-000000000000"
            },
            "created_time": "2022-03-08T16:43:00.000Z",
            "last_edited_time": "2022-03-08T17:00:00.000Z",
            "created_by": {
                "object": "user",
                "id": "00000000-0000-0000-0000-000000000000"
            },
            "last_edited_by": {
                "object": "user",
                "id": "00000000-0000-0000-0000-000000000000"
            },
            "has_children": False,
            "archived": True,
            "in_trash": True,
            "type": "paragraph",
            "paragraph": {
                "rich_text": [
                    {
                        "type": "text",
                        "text": {
                            "content": "Welcome to this new page!",
                            "link": None
                        },
                        "annotations": {
                            "bold": False,
                            "italic": False,
                            "strikethrough": False,
                            "underline": False,
                            "code": False,
                            "color": "default"
                        },
                        "plain_text": "Welcome to this new page!",
                        "href": None
                    }
                ],
                "color": "default"
            }
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        block = self.client.delete_block("9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "DELETE")
        self.assertEqual(args[1], "https://api.notion.com/v1/blocks/9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        
        # 验证结果
        self.assertEqual(block.id, "9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        self.assertEqual(block.object, "block")
        self.assertEqual(block.type, BlockType.PARAGRAPH)
        self.assertTrue(block.archived)
        self.assertTrue(block.in_trash)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_retrieve_block_children_example(self, mock_make_request):
        """测试基于API文档的获取块子项示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "block",
                    "id": "12345678-1234-1234-1234-123456789012",
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
                    },
                    "created_time": "2022-03-08T16:44:00.000Z",
                    "last_edited_time": "2022-03-08T16:44:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "has_children": False,
                    "archived": False,
                    "in_trash": False,
                    "type": "heading_2",
                    "heading_2": {
                        "rich_text": [
                            {
                                "type": "text",
                                "text": {
                                    "content": "Lacinato kale",
                                    "link": None
                                },
                                "annotations": {
                                    "bold": False,
                                    "italic": False,
                                    "strikethrough": False,
                                    "underline": False,
                                    "code": False,
                                    "color": "default"
                                },
                                "plain_text": "Lacinato kale",
                                "href": None
                            }
                        ],
                        "color": "default",
                        "is_toggleable": False
                    }
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "block",
            "block": {}
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        result = self.client.retrieve_block_children("9bc30ad4-9373-46a5-84ab-0a7845ee52e6")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "https://api.notion.com/v1/blocks/9bc30ad4-9373-46a5-84ab-0a7845ee52e6/children")
        
        # 验证结果
        self.assertEqual(result["object"], "list")
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(result["results"][0]["type"], "heading_2")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_retrieve_all_block_children_example(self, mock_make_request):
        """测试基于API文档的获取所有块子项示例"""
        # 模拟第一页API响应
        mock_response_page1 = Mock()
        mock_response_page1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "block",
                    "id": "child_block_1",
                    "parent": {
                        "type": "block_id",
                        "block_id": "parent_block"
                    },
                    "created_time": "2022-03-08T16:44:00.000Z",
                    "last_edited_time": "2022-03-08T16:44:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "has_children": False,
                    "archived": False,
                    "in_trash": False,
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [
                            {
                                "type": "text",
                                "text": {
                                    "content": "First child block",
                                    "link": None
                                },
                                "annotations": {
                                    "bold": False,
                                    "italic": False,
                                    "strikethrough": False,
                                    "underline": False,
                                    "code": False,
                                    "color": "default"
                                },
                                "plain_text": "First child block",
                                "href": None
                            }
                        ],
                        "color": "default"
                    }
                }
            ],
            "next_cursor": "next_cursor_123",
            "has_more": True,
            "type": "block",
            "block": {}
        }
        
        # 模拟第二页API响应
        mock_response_page2 = Mock()
        mock_response_page2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "block",
                    "id": "child_block_2",
                    "parent": {
                        "type": "block_id",
                        "block_id": "parent_block"
                    },
                    "created_time": "2022-03-08T16:45:00.000Z",
                    "last_edited_time": "2022-03-08T16:45:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "has_children": False,
                    "archived": False,
                    "in_trash": False,
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [
                            {
                                "type": "text",
                                "text": {
                                    "content": "Second child block",
                                    "link": None
                                },
                                "annotations": {
                                    "bold": False,
                                    "italic": False,
                                    "strikethrough": False,
                                    "underline": False,
                                    "code": False,
                                    "color": "default"
                                },
                                "plain_text": "Second child block",
                                "href": None
                            }
                        ],
                        "color": "default"
                    }
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "block",
            "block": {}
        }
        
        # 设置模拟响应序列
        mock_make_request.side_effect = [mock_response_page1, mock_response_page2]
        
        # 调用方法
        results = list(self.client.retrieve_all_block_children("parent_block"))
        
        # 验证请求次数
        self.assertEqual(mock_make_request.call_count, 2)
        
        # 验证结果
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0].id, "child_block_1")
        self.assertEqual(results[1].id, "child_block_2")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_append_block_children_example(self, mock_make_request):
        """测试基于API文档的追加块子项示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "block",
                    "id": "7c6b1c95-de50-45ca-94e6-af1d9fd295ab",
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
                    },
                    "created_time": "2022-03-08T16:46:00.000Z",
                    "last_edited_time": "2022-03-08T16:46:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "00000000-0000-0000-0000-000000000000"
                    },
                    "has_children": False,
                    "archived": False,
                    "in_trash": False,
                    "type": "bulleted_list_item",
                    "bulleted_list_item": {
                        "rich_text": [
                            {
                                "type": "text",
                                "text": {
                                    "content": "New bullet list item",
                                    "link": None
                                },
                                "annotations": {
                                    "bold": False,
                                    "italic": False,
                                    "strikethrough": False,
                                    "underline": False,
                                    "code": False,
                                    "color": "default"
                                },
                                "plain_text": "New bullet list item",
                                "href": None
                            }
                        ],
                        "color": "default"
                    }
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "block",
            "block": {}
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        children = [
            {
                "object": "block",
                "type": "bulleted_list_item",
                "bulleted_list_item": {
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "New bullet list item"
                            }
                        }
                    ]
                }
            }
        ]
        
        # 调用方法
        result = self.client.append_block_children("9bc30ad4-9373-46a5-84ab-0a7845ee52e6", children)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/blocks/9bc30ad4-9373-46a5-84ab-0a7845ee52e6/children")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("children", request_data)
        self.assertEqual(request_data["children"], children)
        
        # 验证结果
        self.assertEqual(result["object"], "list")
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["id"], "7c6b1c95-de50-45ca-94e6-af1d9fd295ab")
        self.assertEqual(result["results"][0]["type"], "bulleted_list_item")