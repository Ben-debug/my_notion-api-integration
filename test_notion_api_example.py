# test_notion_api_example.py
"""基于API文档示例测试NotionAPI类"""
import unittest
from unittest.mock import Mock, patch, MagicMock
import json
from notion_api import NotionAPI
from page import Page
from database import Database
from parent import ParentType

class TestNotionAPIWithExamples(unittest.TestCase):
    """基于API文档示例测试NotionAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.api_key = "test_api_key"
        self.client = NotionAPI(self.api_key)
        
    @patch('notion_page_api.NotionAPIClient._make_request')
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
                "title": {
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
            "url": "https://www.notion.so/new_page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        parent = {
            "data_source_id": "data_source_id"
        }
        properties = {
            "title": [
                {
                    "text": {
                        "content": "Tuscan Kale"
                    }
                }
            ]
        }
        
        # 调用方法
        page = self.client.create_page(parent, properties=properties)
        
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
        self.assertIsInstance(page, Page)
        self.assertEqual(page.id, "new_page_id")
        self.assertEqual(page.object, "page")
        self.assertEqual(len(page.properties["title"]["title"]), 1)
        self.assertEqual(page.properties["title"]["title"][0]["plain_text"], "Tuscan Kale")
        
    @patch('notion_page_api.NotionAPIClient._make_request')
    def test_create_page_database_example(self, mock_make_request):
        """测试基于API文档的创建数据库页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "new_page_id",
            "created_time": "2022-10-24T22:55:00.000Z",
            "last_edited_time": "2022-10-24T22:55:00.000Z",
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
                "type": "database_id",
                "database_id": "database_id"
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
                },
                "Description": {
                    "id": "description_id",
                    "type": "rich_text",
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": "A dark green leafy vegetable",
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
                            "plain_text": "A dark green leafy vegetable",
                            "href": None
                        }
                    ]
                },
                "In stock": {
                    "id": "in_stock_id",
                    "type": "checkbox",
                    "checkbox": True
                }
            },
            "url": "https://www.notion.so/new_page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        parent = {
            "database_id": "database_id"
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
            },
            "Description": {
                "rich_text": [
                    {
                        "text": {
                            "content": "A dark green leafy vegetable"
                        }
                    }
                ]
            },
            "In stock": {
                "checkbox": True
            }
        }
        
        # 调用方法
        page = self.client.create_page(parent, properties=properties)
        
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
        self.assertIsInstance(page, Page)
        self.assertEqual(page.id, "new_page_id")
        self.assertEqual(page.object, "page")
        self.assertEqual(len(page.properties["Name"]["title"]), 1)
        self.assertEqual(page.properties["Name"]["title"][0]["plain_text"], "Tuscan Kale")
        self.assertTrue(page.properties["In stock"]["checkbox"])
        
    @patch('notion_page_api.NotionAPIClient._make_request')
    def test_retrieve_page_example(self, mock_make_request):
        """测试基于API文档的获取页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "page_id",
            "created_time": "2022-10-24T22:56:00.000Z",
            "last_edited_time": "2022-10-24T22:56:00.000Z",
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
                "title": {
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
            "url": "https://www.notion.so/page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        page = self.client.retrieve_page("page_id")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages/page_id")
        
        # 验证结果
        self.assertIsInstance(page, Page)
        self.assertEqual(page.id, "page_id")
        self.assertEqual(page.object, "page")
        self.assertEqual(len(page.properties["title"]["title"]), 1)
        self.assertEqual(page.properties["title"]["title"][0]["plain_text"], "Tuscan Kale")
        
    @patch('notion_page_api.NotionAPIClient._make_request')
    def test_update_page_properties_example(self, mock_make_request):
        """测试基于API文档的更新页面属性示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "page_id",
            "created_time": "2022-10-24T22:57:00.000Z",
            "last_edited_time": "2022-10-24T23:00:00.000Z",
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
                "emoji": "✅"
            },
            "parent": {
                "type": "data_source_id",
                "data_source_id": "data_source_id"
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
                                "content": "Updated title",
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
                            "plain_text": "Updated title",
                            "href": None
                        }
                    ]
                }
            },
            "url": "https://www.notion.so/page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        properties = {
            "title": [
                {
                    "text": {
                        "content": "Updated title"
                    }
                }
            ]
        }
        icon = {
            "type": "emoji",
            "emoji": "✅"
        }
        
        # 调用方法
        page = self.client.update_page_properties("page_id", properties=properties, icon=icon)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/pages/page_id")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("properties", request_data)
        self.assertIn("icon", request_data)
        self.assertEqual(request_data["properties"], properties)
        self.assertEqual(request_data["icon"], icon)
        
        # 验证结果
        self.assertIsInstance(page, Page)
        self.assertEqual(page.id, "page_id")
        self.assertEqual(page.object, "page")
        self.assertEqual(page.last_edited_time, "2022-10-24T23:00:00.000Z")
        self.assertIsNotNone(page.icon)
        self.assertEqual(len(page.properties["title"]["title"]), 1)
        self.assertEqual(page.properties["title"]["title"][0]["plain_text"], "Updated title")
        
    @patch('notion_page_api.NotionAPIClient._make_request')
    def test_archive_page_example(self, mock_make_request):
        """测试基于API文档的归档页面示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "page",
            "id": "page_id",
            "created_time": "2022-10-24T22:58:00.000Z",
            "last_edited_time": "2022-10-24T23:00:00.000Z",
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
                "title": {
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
            "url": "https://www.notion.so/page_id",
            "public_url": None
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        page = self.client.archive_page("page_id")
        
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
        self.assertIsInstance(page, Page)
        self.assertEqual(page.id, "page_id")
        self.assertEqual(page.object, "page")
        self.assertEqual(page.last_edited_time, "2022-10-24T23:00:00.000Z")
        self.assertTrue(page.archived)
        
    @patch('notion_database_api.NotionAPIClient._make_request')
    def test_create_database_example(self, mock_make_request):
        """测试基于API文档的创建数据库示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "database",
            "id": "new_database_id",
            "cover": None,
            "icon": None,
            "created_time": "2022-10-24T22:59:00.000Z",
            "last_edited_time": "2022-10-24T22:59:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "data_sources": [
                {
                    "id": "data_source_id",
                    "name": "Default Data Source"
                }
            ],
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
            ],
            "description": [],
            "icon": None,
            "cover": None,
            "parent": {
                "type": "page_id",
                "page_id": "parent_page_id"
            },
            "url": "https://www.notion.so/new_database_id",
            "public_url": None,
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        parent = {
            "type": "page_id",
            "page_id": "parent_page_id"
        }
        title = [
            {
                "type": "text",
                "text": {
                    "content": "Grocery List"
                }
            }
        ]
        properties = {
            "Name": {
                "title": {}
            }
        }
        
        # 调用方法
        database = self.client.create_database(parent, title, properties)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/databases")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("parent", request_data)
        self.assertIn("title", request_data)
        self.assertIn("properties", request_data)
        self.assertEqual(request_data["parent"], parent)
        self.assertEqual(request_data["title"], title)
        self.assertEqual(request_data["properties"], properties)
        
        # 验证结果
        self.assertIsInstance(database, Database)
        self.assertEqual(database.id, "new_database_id")
        self.assertEqual(database.object, "database")
        self.assertEqual(len(database.title), 1)
        self.assertEqual(database.title[0]["plain_text"], "Grocery List")
        
    @patch('notion_database_api.NotionAPIClient._make_request')
    def test_retrieve_database_example(self, mock_make_request):
        """测试基于API文档的获取数据库示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "database",
            "id": "database_id",
            "cover": None,
            "icon": None,
            "created_time": "2022-10-24T23:00:00.000Z",
            "last_edited_time": "2022-10-24T23:00:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "data_sources": [
                {
                    "id": "data_source_id",
                    "name": "Default Data Source"
                }
            ],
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
            ],
            "description": [],
            "icon": None,
            "cover": None,
            "parent": {
                "type": "page_id",
                "page_id": "parent_page_id"
            },
            "url": "https://www.notion.so/database_id",
            "public_url": None,
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        database = self.client.retrieve_database("database_id")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "https://api.notion.com/v1/databases/database_id")
        
        # 验证结果
        self.assertIsInstance(database, Database)
        self.assertEqual(database.id, "database_id")
        self.assertEqual(database.object, "database")
        self.assertEqual(len(database.title), 1)
        self.assertEqual(database.title[0]["plain_text"], "Grocery List")
        
    @patch('notion_database_api.NotionAPIClient._make_request')
    def test_update_database_example(self, mock_make_request):
        """测试基于API文档的更新数据库示例"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "database",
            "id": "database_id",
            "cover": None,
            "icon": {
                "type": "emoji",
                "emoji": "✅"
            },
            "created_time": "2022-10-24T23:01:00.000Z",
            "last_edited_time": "2022-10-24T23:05:00.000Z",
            "created_by": {
                "object": "user",
                "id": "user_id"
            },
            "last_edited_by": {
                "object": "user",
                "id": "user_id"
            },
            "data_sources": [
                {
                    "id": "data_source_id",
                    "name": "Default Data Source"
                }
            ],
            "title": [
                {
                    "type": "text",
                    "text": {
                        "content": "Updated Grocery List",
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
                    "plain_text": "Updated Grocery List",
                    "href": None
                }
            ],
            "description": [],
            "icon": {
                "type": "emoji",
                "emoji": "✅"
            },
            "cover": None,
            "parent": {
                "type": "page_id",
                "page_id": "parent_page_id"
            },
            "url": "https://www.notion.so/database_id",
            "public_url": None,
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        title = [
            {
                "type": "text",
                "text": {
                    "content": "Updated Grocery List"
                }
            }
        ]
        icon = {
            "type": "emoji",
            "emoji": "✅"
        }
        
        # 调用方法
        database = self.client.update_database("database_id", title=title, icon=icon)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/databases/database_id")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("title", request_data)
        self.assertIn("icon", request_data)
        self.assertEqual(request_data["title"], title)
        self.assertEqual(request_data["icon"], icon)
        
        # 验证结果
        self.assertIsInstance(database, Database)
        self.assertEqual(database.id, "database_id")
        self.assertEqual(database.object, "database")
        self.assertEqual(database.last_edited_time, "2022-10-24T23:05:00.000Z")
        self.assertIsNotNone(database.icon)
        self.assertEqual(len(database.title), 1)
        self.assertEqual(database.title[0]["plain_text"], "Updated Grocery List")

if __name__ == '__main__':
    unittest.main()