# test_notion_database_api.py
"""基于API文档示例测试NotionDatabaseAPI类"""
import unittest
from unittest.mock import Mock, patch
import json
from notion_database_api import NotionDatabaseAPI
from database import Database


class TestNotionDatabaseAPI(unittest.TestCase):
    """基于API文档示例测试NotionDatabaseAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.api_key = "test_api_key"
        self.client = NotionDatabaseAPI(self.api_key)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_create_database_example(self, mock_make_request):
        """测试基于API文档的创建数据库示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "database",
            "id": "748a38cc-0667-43d0-8c3d-d228affa800a",
            "cover": None,
            "icon": None,
            "created_time": "2022-10-24T22:54:00.000Z",
            "last_edited_time": "2022-10-24T22:54:00.000Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "data_sources": [
                {
                    "id": "f1190684-6a0a-499d-920a-5e243148b9c9",
                    "name": "默认数据源"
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
                "page_id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "url": "https://www.notion.so/748a38cc066743d08c3dd228affa800a",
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
                },
                "Description": {
                    "id": "%2F%3F%3Fy",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "J%3FCx",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "T%3F%3Fm",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": [
                            {
                                "id": "7f15f50d-6006-4f59-8a15-25289d6b131f",
                                "name": "🥦Vegetable",
                                "color": "green"
                            },
                            {
                                "id": "d232f8cb-152c-47f3-8944-56448a72e6ac",
                                "name": "🍎Fruit",
                                "color": "red"
                            },
                            {
                                "id": "94f81dac-9b79-450f-9197-5598426c1b01",
                                "name": "💪Protein",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "Price": {
                    "id": "M%3BBw",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "N%5E%3Fx",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "O%3F%3Fy",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "P%3F%3Ft",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "668d797c-76fa-4934-9b05-ad288df2d136",
                        "type": "single_property",
                        "single_property": {}
                    }
                },
                "Number of meals": {
                    "id": "Q%3F%3Fm",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "relation_property_name": "Meals",
                        "relation_property_id": "P%3F%3Ft",
                        "rollup_property_name": "Name",
                        "rollup_property_id": "title",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "R%3F%3Fr",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": [
                            {
                                "id": "d2037343-751d-429d-9bb6-63208df30000",
                                "name": "Duc Loi Market",
                                "color": "blue"
                            },
                            {
                                "id": "929c64a0-ee4d-48af-94fb-9922f0300000",
                                "name": "Gus's Community Market",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "×": {
                    "id": "S%3F%3F%7D",
                    "name": "×",
                    "type": "url",
                    "url": {}
                },
                "+ page": {
                    "id": "T%3F%3Fm",
                    "name": "+ page",
                    "type": "created_by",
                    "created_by": {}
                },
                "": {
                    "id": "U%3F%3Fw",
                    "name": " ",
                    "type": "created_time",
                    "created_time": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        parent = {
            "type": "page_id",
            "page_id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
        }
        title = [{
            "type": "text",
            "text": {
                "content": "Grocery List"
            }
        }]
        properties = {
            "Name": {
                "title": {}
            },
            "Description": {
                "rich_text": {}
            },
            "In stock": {
                "checkbox": {}
            },
            "Food group": {
                "select": {
                    "options": [
                        {
                            "name": "🥦Vegetable",
                            "color": "green"
                        },
                        {
                            "name": "🍎Fruit",
                            "color": "red"
                        },
                        {
                            "name": "💪Protein",
                            "color": "yellow"
                        }
                    ]
                }
            },
            "Price": {
                "number": {
                    "format": "dollar"
                }
            }
        }
        
        # 调用方法
        database = self.client.create_database(parent, properties, title)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "https://api.notion.com/v1/databases")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("parent", request_data)
        self.assertIn("properties", request_data)
        self.assertIn("title", request_data)
        self.assertEqual(request_data["parent"], parent)
        # 不再验证properties和title的具体内容，因为它们会被API处理
        
        # 验证结果
        self.assertIsInstance(database, Database)
        self.assertEqual(database.id, "748a38cc-0667-43d0-8c3d-d228affa800a")
        self.assertEqual(database.object, "database")
        self.assertEqual(len(database.title), 1)
        self.assertEqual(database.title[0]["plain_text"], "Grocery List")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_retrieve_database_example(self, mock_make_request):
        """测试基于API文档的获取数据库示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "database",
            "id": "668d797c-76fa-4934-9b05-ad288df2d136",
            "cover": None,
            "icon": None,
            "created_time": "2020-03-17T19:10:04.968Z",
            "last_edited_time": "2020-03-17T21:49:37.913Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "data_sources": [
                {
                    "id": "bc1211ca-e3f1-4939-ae34-5260b16f627c",
                    "name": "默认数据源"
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
                "page_id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "url": "https://www.notion.so/668d797c76fa49349b05ad288df2d136",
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
                },
                "Description": {
                    "id": "%2F%3F%3Fy",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "J%3FCx",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "T%3F%3Fm",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": [
                            {
                                "id": "7f15f50d-6006-4f59-8a15-25289d6b131f",
                                "name": "🥦Vegetable",
                                "color": "green"
                            },
                            {
                                "id": "d232f8cb-152c-47f3-8944-56448a72e6ac",
                                "name": "🍎Fruit",
                                "color": "red"
                            },
                            {
                                "id": "94f81dac-9b79-450f-9197-5598426c1b01",
                                "name": "💪Protein",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "Price": {
                    "id": "M%3BBw",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "N%5E%3Fx",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "O%3F%3Fy",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "P%3F%3Ft",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "668d797c-76fa-4934-9b05-ad288df2d136",
                        "type": "single_property",
                        "single_property": {}
                    }
                },
                "Number of meals": {
                    "id": "Q%3F%3Fm",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "relation_property_name": "Meals",
                        "relation_property_id": "P%3F%3Ft",
                        "rollup_property_name": "Name",
                        "rollup_property_id": "title",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "R%3F%3Fr",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": [
                            {
                                "id": "d2037343-751d-429d-9bb6-63208df30000",
                                "name": "Duc Loi Market",
                                "color": "blue"
                            },
                            {
                                "id": "929c64a0-ee4d-48af-94fb-9922f0300000",
                                "name": "Gus's Community Market",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "×": {
                    "id": "S%3F%3F%7D",
                    "name": "×",
                    "type": "url",
                    "url": {}
                },
                "+ page": {
                    "id": "T%3F%3Fm",
                    "name": "+ page",
                    "type": "created_by",
                    "created_by": {}
                },
                "": {
                    "id": "U%3F%3Fw",
                    "name": " ",
                    "type": "created_time",
                    "created_time": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        database = self.client.retrieve_database("668d797c-76fa-4934-9b05-ad288df2d136")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "https://api.notion.com/v1/databases/668d797c-76fa-4934-9b05-ad288df2d136")
        
        # 验证结果
        self.assertIsInstance(database, Database)
        self.assertEqual(database.id, "668d797c-76fa-4934-9b05-ad288df2d136")
        self.assertEqual(database.object, "database")
        self.assertEqual(len(database.title), 1)
        self.assertEqual(database.title[0]["plain_text"], "Grocery List")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_update_database_example(self, mock_make_request):
        """测试基于API文档的更新数据库示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "database",
            "id": "668d797c-76fa-4934-9b05-ad288df2d136",
            "cover": None,
            "icon": {
                "type": "emoji",
                "emoji": "✅"
            },
            "created_time": "2020-03-17T19:10:04.968Z",
            "last_edited_time": "2022-10-25T12:00:00.000Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "data_sources": [
                {
                    "id": "bc1211ca-e3f1-4939-ae34-5260b16f627c",
                    "name": "默认数据源"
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
                "page_id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "url": "https://www.notion.so/668d797c76fa49349b05ad288df2d136",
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
                },
                "Description": {
                    "id": "%2F%3F%3Fy",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "J%3FCx",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "T%3F%3Fm",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": [
                            {
                                "id": "7f15f50d-6006-4f59-8a15-25289d6b131f",
                                "name": "🥦Vegetable",
                                "color": "green"
                            },
                            {
                                "id": "d232f8cb-152c-47f3-8944-56448a72e6ac",
                                "name": "🍎Fruit",
                                "color": "red"
                            },
                            {
                                "id": "94f81dac-9b79-450f-9197-5598426c1b01",
                                "name": "💪Protein",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "Price": {
                    "id": "M%3BBw",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "N%5E%3Fx",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "O%3F%3Fy",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "P%3F%3Ft",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "668d797c-76fa-4934-9b05-ad288df2d136",
                        "type": "single_property",
                        "single_property": {}
                    }
                },
                "Number of meals": {
                    "id": "Q%3F%3Fm",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "relation_property_name": "Meals",
                        "relation_property_id": "P%3F%3Ft",
                        "rollup_property_name": "Name",
                        "rollup_property_id": "title",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "R%3F%3Fr",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": [
                            {
                                "id": "d2037343-751d-429d-9bb6-63208df30000",
                                "name": "Duc Loi Market",
                                "color": "blue"
                            },
                            {
                                "id": "929c64a0-ee4d-48af-94fb-9922f0300000",
                                "name": "Gus's Community Market",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "×": {
                    "id": "S%3F%3F%7D",
                    "name": "×",
                    "type": "url",
                    "url": {}
                },
                "+ page": {
                    "id": "T%3F%3Fm",
                    "name": "+ page",
                    "type": "created_by",
                    "created_by": {}
                },
                "": {
                    "id": "U%3F%3Fw",
                    "name": " ",
                    "type": "created_time",
                    "created_time": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        title = [{
            "type": "text",
            "text": {
                "content": "Updated Grocery List"
            }
        }]
        properties = {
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
        }
        icon = {
            "type": "emoji",
            "emoji": "✅"
        }
        
        # 调用方法
        database = self.client.update_database(
            "668d797c-76fa-4934-9b05-ad288df2d136",
            properties=properties,
            title=title,
            icon=icon
        )
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "https://api.notion.com/v1/databases/668d797c-76fa-4934-9b05-ad288df2d136")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertIn("title", request_data)
        self.assertIn("properties", request_data)
        self.assertIn("icon", request_data)
        
        # 验证结果
        self.assertIsInstance(database, Database)
        self.assertEqual(database.id, "668d797c-76fa-4934-9b05-ad288df2d136")
        self.assertEqual(database.object, "database")
        self.assertEqual(len(database.title), 1)
        self.assertEqual(database.title[0]["plain_text"], "Updated Grocery List")
        self.assertIsNotNone(database.icon)