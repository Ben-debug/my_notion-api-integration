# test_notion_search_api.py
"""基于API文档示例测试NotionSearchAPI类"""
import unittest
from unittest.mock import Mock, patch
import json
from notion_search_api import NotionSearchAPI, SearchFilter


class TestNotionSearchAPI(unittest.TestCase):
    """基于API文档示例测试NotionSearchAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.api_key = "test_api_key"
        self.client = NotionSearchAPI(self.api_key)
        
    def test_search_filter_creation(self):
        """测试SearchFilter创建"""
        # 测试创建页面过滤器
        page_filter = SearchFilter(value="page")
        self.assertEqual(page_filter.value, "page")
        self.assertEqual(page_filter.property, "object")
        self.assertEqual(page_filter.to_dict(), {"value": "page", "property": "object"})
        
        # 测试创建数据库过滤器
        database_filter = SearchFilter(value="database")
        self.assertEqual(database_filter.value, "database")
        self.assertEqual(database_filter.property, "object")
        self.assertEqual(database_filter.to_dict(), {"value": "database", "property": "object"})
        
        # 测试无效值
        with self.assertRaises(ValueError):
            SearchFilter(value="invalid")
            
        # 测试无效属性
        with self.assertRaises(ValueError):
            SearchFilter(value="page", property="invalid")
    
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_search_example(self, mock_make_request):
        """测试基于API文档的搜索示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "11111111-1111-1111-1111-111111111111",
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "created_by": {
                        "object": "user",
                        "id": "88888888-8888-8888-8888-888888888888"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "99999999-9999-9999-9999-999999999999"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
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
                                        "content": "test page",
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
                                    "plain_text": "test page",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/test-page-11111111111111111111111111111111",
                    "public_url": None
                },
                {
                    "object": "database",
                    "id": "22222222-2222-2222-2222-222222222222",
                    "cover": None,
                    "icon": None,
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "title": [
                        {
                            "type": "text",
                            "text": {
                                "content": "test database",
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
                            "plain_text": "test database",
                            "href": None
                        }
                    ],
                    "description": [],
                    "properties": {
                        "Name": {
                            "id": "title",
                            "name": "Name",
                            "type": "title",
                            "title": {}
                        }
                    },
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
                    },
                    "url": "https://www.notion.so/test-database-22222222222222222222222222222222",
                    "public_url": None,
                    "archived": False
                }
            ],
            "next_cursor": "database_next_cursor123",
            "has_more": False,
            "type": "object"
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        query = "test"
        
        # 调用方法
        result = self.client.search(query=query)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/search")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("query", request_data)
        self.assertEqual(request_data["query"], "test")
        
        # 验证结果
        self.assertIsInstance(result, dict)
        self.assertEqual(result["object"], "list")
        self.assertEqual(len(result["results"]), 2)
        self.assertEqual(result["results"][0]["object"], "page")
        self.assertEqual(result["results"][1]["object"], "database")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_search_with_filter_example(self, mock_make_request):
        """测试带过滤器的搜索示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "11111111-1111-1111-1111-111111111111",
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "created_by": {
                        "object": "user",
                        "id": "88888888-8888-8888-8888-888888888888"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "99999999-9999-9999-9999-999999999999"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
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
                                        "content": "test page",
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
                                    "plain_text": "test page",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/test-page-11111111111111111111111111111111",
                    "public_url": None
                }
            ],
            "next_cursor": "page_next_cursor123",
            "has_more": False,
            "type": "object"
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        query = "test"
        filter_obj = SearchFilter(value="page")
        
        # 调用方法
        result = self.client.search(query=query, filter=filter_obj)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/search")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("query", request_data)
        self.assertEqual(request_data["query"], "test")
        self.assertIn("filter", request_data)
        self.assertEqual(request_data["filter"], {"value": "page", "property": "object"})
        
        # 验证结果
        self.assertIsInstance(result, dict)
        self.assertEqual(result["object"], "list")
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["object"], "page")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_search_pagination_example(self, mock_make_request):
        """测试分页搜索示例"""
        # 模拟第一页API响应
        mock_response_page1 = Mock()
        mock_response_page1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "11111111-1111-1111-1111-111111111111",
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "created_by": {
                        "object": "user",
                        "id": "88888888-8888-8888-8888-888888888888"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "99999999-9999-9999-9999-999999999999"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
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
                                        "content": "test page 1",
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
                                    "plain_text": "test page 1",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/test-page-11111111111111111111111111111111",
                    "public_url": None
                }
            ],
            "next_cursor": "page_next_cursor123",
            "has_more": True,
            "type": "object"
        }
        
        # 模拟第二页API响应
        mock_response_page2 = Mock()
        mock_response_page2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "22222222-2222-2222-2222-222222222222",
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "created_by": {
                        "object": "user",
                        "id": "88888888-8888-8888-8888-888888888888"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "99999999-9999-9999-9999-999999999999"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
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
                                        "content": "test page 2",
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
                                    "plain_text": "test page 2",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/test-page-22222222222222222222222222222222",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "object"
        }
        
        # 设置模拟响应序列
        mock_make_request.side_effect = [mock_response_page1, mock_response_page2]
        
        # 准备请求数据
        page_size = 1
        
        # 调用方法
        result = self.client.search(page_size=page_size)
        
        # 验证请求
        self.assertEqual(mock_make_request.call_count, 1)
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/search")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("page_size", request_data)
        self.assertEqual(request_data["page_size"], 1)
        
        # 验证结果
        self.assertIsInstance(result, dict)
        self.assertEqual(result["object"], "list")
        self.assertEqual(len(result["results"]), 1)
        self.assertEqual(result["results"][0]["object"], "page")
        self.assertTrue(result["has_more"])
        self.assertEqual(result["next_cursor"], "page_next_cursor123")
        
        # 测试第二页
        result2 = self.client.search(start_cursor=result["next_cursor"], page_size=page_size)
        
        # 验证第二次请求
        self.assertEqual(mock_make_request.call_count, 2)
        args2, kwargs2 = mock_make_request.call_args
        self.assertEqual(args2[0], "POST")
        self.assertEqual(args2[1], "https://api.notion.com/v1/search")
        self.assertIn("data", kwargs2)
        request_data2 = json.loads(kwargs2["data"])
        self.assertIn("page_size", request_data2)
        self.assertEqual(request_data2["page_size"], 1)
        self.assertIn("start_cursor", request_data2)
        self.assertEqual(request_data2["start_cursor"], "page_next_cursor123")
        
        # 验证第二次结果
        self.assertIsInstance(result2, dict)
        self.assertEqual(result2["object"], "list")
        self.assertEqual(len(result2["results"]), 1)
        self.assertEqual(result2["results"][0]["object"], "page")
        self.assertFalse(result2["has_more"])
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_search_all_example(self, mock_make_request):
        """测试搜索所有结果示例"""
        # 模拟第一页API响应
        mock_response_page1 = Mock()
        mock_response_page1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "11111111-1111-1111-1111-111111111111",
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "created_by": {
                        "object": "user",
                        "id": "88888888-8888-8888-8888-888888888888"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "99999999-9999-9999-9999-999999999999"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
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
                                        "content": "test page 1",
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
                                    "plain_text": "test page 1",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/test-page-11111111111111111111111111111111",
                    "public_url": None
                }
            ],
            "next_cursor": "page_next_cursor123",
            "has_more": True,
            "type": "object"
        }
        
        # 模拟第二页API响应
        mock_response_page2 = Mock()
        mock_response_page2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "22222222-2222-2222-2222-222222222222",
                    "created_time": "2020-03-17T19:10:04.968Z",
                    "last_edited_time": "2020-03-17T21:49:37.913Z",
                    "created_by": {
                        "object": "user",
                        "id": "88888888-8888-8888-8888-888888888888"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "99999999-9999-9999-9999-999999999999"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "page_id",
                        "page_id": "00000000-0000-0000-0000-000000000000"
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
                                        "content": "test page 2",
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
                                    "plain_text": "test page 2",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/test-page-22222222222222222222222222222222",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "object"
        }
        
        # 设置模拟响应序列
        mock_make_request.side_effect = [mock_response_page1, mock_response_page2]
        
        # 调用方法
        results = list(self.client.search_all())
        
        # 验证请求次数
        self.assertEqual(mock_make_request.call_count, 2)
        
        # 验证结果
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["object"], "page")
        self.assertEqual(results[0]["id"], "11111111-1111-1111-1111-111111111111")
        self.assertEqual(results[1]["object"], "page")
        self.assertEqual(results[1]["id"], "22222222-2222-2222-2222-222222222222")