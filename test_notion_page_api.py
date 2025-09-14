# test_notion_page_api.py
"""基于API文档示例测试NotionPageAPI类"""
import unittest
from unittest.mock import Mock, patch
import json
from notion_page_api import NotionPageAPI
from page import Page


class TestNotionPageAPI(unittest.TestCase):
    """基于API文档示例测试NotionPageAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.api_key = "test_api_key"
        self.client = NotionPageAPI(self.api_key)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_create_page_datasource_example(self, mock_make_request):
        """测试基于API文档的创建数据源页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "new_page_id",
            "created_time": "2022-10-24T22:54:00.000Z",
            "last_edited_time": "2022-10-24T22:54:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "cover": None,
            "icon": None,
            "parent": {
                "type": "data_source_id",
                "data_source_id": "data_source_id"
            },
            "archived": False,
            "properties": {
                "Name": {
                    "id": "title",
                    "type": "title",
                    "title": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Tuscan Kale",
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
                            "plain_text": "Tuscan Kale",
                            "href": None
                        }
                    ]
                }
            },
            "url": "https://www.notion.so/Tuscan-Kale-new_page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        parent = {
            "data_source_id": "data_source_id"
        }
        properties = {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": "Tuscan Kale"
                        }
                    }
                ]
            }
        }
        
        # 调用方法
        result = self.client.create_page(parent, properties)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("parent", request_data)
        self.assertIn("properties", request_data)
        self.assertEqual(request_data["parent"], parent)
        self.assertEqual(request_data["properties"], properties)
        
        # 验证结果
        self.assertIsInstance(result, Page)
        self.assertEqual(result.id, "new_page_id")
        self.assertEqual(result.object, "page")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_create_page_with_content_example(self, mock_make_request):
        """测试基于API文档的创建带内容页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "new_page_with_content_id",
            "created_time": "2022-10-24T22:54:00.000Z",
            "last_edited_time": "2022-10-24T22:54:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "cover": None,
            "icon": {
                "type": "emoji",
                "emoji": "📝"
            },
            "parent": {
                "type": "page_id",
                "page_id": "parent_page_id"
            },
            "archived": False,
            "properties": {
                "title": {
                    "id": "title",
                    "type": "title",
                    "title": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Grocery List",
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
                            "plain_text": "Grocery List",
                            "href": None
                        }
                    ]
                }
            },
            "url": "https://www.notion.so/Grocery-List-new_page_with_content_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        parent = {
            "page_id": "parent_page_id"
        }
        properties = {
            "title": {
                "title": [
                    {
                        "text": {
                            "content": "Grocery List"
                        }
                    }
                ]
            }
        }
        children = [
            {
                "object": "block",
                "type": "heading_2",
                "heading_2": {
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Grocery List"
                            }
                        }
                    ]
                }
            },
            {
                "object": "block",
                "type": "bulleted_list_item",
                "bulleted_list_item": {
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "🥦 Broccoli"
                            }
                        }
                    ]
                }
            }
        ]
        icon = {
            "type": "emoji",
            "emoji": "📝"
        }
        
        # 调用方法
        result = self.client.create_page(parent, properties, children, icon)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("parent", request_data)
        self.assertIn("properties", request_data)
        self.assertIn("children", request_data)
        self.assertIn("icon", request_data)
        self.assertEqual(request_data["parent"], parent)
        self.assertEqual(request_data["properties"], properties)
        self.assertEqual(request_data["children"], children)
        self.assertEqual(request_data["icon"], icon)
        
        # 验证结果
        self.assertIsInstance(result, Page)
        self.assertEqual(result.id, "new_page_with_content_id")
        self.assertEqual(result.object, "page")
        self.assertIsNotNone(result.icon)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_retrieve_page_example(self, mock_make_request):
        """测试基于API文档的获取页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "page_id",
            "created_time": "2022-10-24T22:54:00.000Z",
            "last_edited_time": "2022-10-24T22:54:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "cover": None,
            "icon": None,
            "parent": {
                "type": "data_source_id",
                "data_source_id": "data_source_id"
            },
            "archived": False,
            "properties": {
                "Name": {
                    "id": "title",
                    "type": "title",
                    "title": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Tuscan Kale",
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
                            "plain_text": "Tuscan Kale",
                            "href": None
                        }
                    ]
                }
            },
            "url": "https://www.notion.so/Tuscan-Kale-page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        result = self.client.retrieve_page("page_id")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages/page_id")
        
        # 验证结果
        self.assertIsInstance(result, Page)
        self.assertEqual(result.id, "page_id")
        self.assertEqual(result.object, "page")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_update_page_properties_example(self, mock_make_request):
        """测试基于API文档的更新页面属性示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "page_id",
            "created_time": "2022-10-24T22:54:00.000Z",
            "last_edited_time": "2022-10-25T12:00:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "cover": None,
            "icon": None,
            "parent": {
                "type": "data_source_id",
                "data_source_id": "data_source_id"
            },
            "archived": False,
            "properties": {
                "Name": {
                    "id": "title",
                    "type": "title",
                    "title": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Updated Name",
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
                            "plain_text": "Updated Name",
                            "href": None
                        }
                    ]
                }
            },
            "url": "https://www.notion.so/Updated-Name-page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        properties = {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": "Updated Name"
                        }
                    }
                ]
            }
        }
        
        # 调用方法
        result = self.client.update_page_properties("page_id", properties)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages/page_id")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("properties", request_data)
        self.assertEqual(request_data["properties"], properties)
        
        # 验证结果
        self.assertIsInstance(result, Page)
        self.assertEqual(result.id, "page_id")
        self.assertEqual(result.object, "page")
        self.assertEqual(result.last_edited_time, "2022-10-25T12:00:00.000Z")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_archive_page_example(self, mock_make_request):
        """测试基于API文档的归档页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "page_id",
            "created_time": "2022-10-24T22:54:00.000Z",
            "last_edited_time": "2022-10-25T12:00:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "cover": None,
            "icon": None,
            "parent": {
                "type": "data_source_id",
                "data_source_id": "data_source_id"
            },
            "archived": True,
            "properties": {
                "Name": {
                    "id": "title",
                    "type": "title",
                    "title": [
                        {
                            "type": "text",
                            "text": {
                                "content": "Archived Page",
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
                            "plain_text": "Archived Page",
                            "href": None
                        }
                    ]
                }
            },
            "url": "https://www.notion.so/Archived-Page-page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        archived = True
        
        # 调用方法
        result = self.client.update_page_properties("page_id", {}, archived=archived)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages/page_id")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("archived", request_data)
        self.assertEqual(request_data["archived"], True)
        
        # 验证结果
        self.assertIsInstance(result, Page)
        self.assertEqual(result.id, "page_id")
        self.assertEqual(result.object, "page")
        self.assertTrue(result.archived)