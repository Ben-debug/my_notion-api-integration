# test_notion_data_source_api.py
"""基于API文档示例测试NotionDataSourceAPI类"""
import unittest
from unittest.mock import Mock, patch
import json
from notion_data_source_api import NotionDataSourceAPI
from data_source import DataSource
from page import Page

class TestNotionDataSourceAPI(unittest.TestCase):
    """基于API文档示例测试NotionDataSourceAPI类"""
    
    def setUp(self):
        """测试前准备"""
        self.api_key = "test_api_key"
        self.client = NotionDataSourceAPI(self.api_key)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_create_data_source_example(self, mock_make_request):
        """测试基于API文档的创建数据源示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "data_source",
            "id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "created_time": "2025-08-27T15:28:00.000Z",
            "last_edited_time": "2025-08-27T15:28:00.000Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "name": "Grocery List",
            "description": "Grocery List Description",
            "icon": None,
            "cover": None,
            "data_source_type": "database",
            "database_id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "parent": {
                "type": "workspace",
                "workspace": True
            },
            "url": "https://www.notion.so/f83086d5451a4ad788d7-4533308066bd",
            "public_url": None,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                },
                "Description": {
                    "id": "description_id",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "in_stock_id",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "food_group_id",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": []
                    }
                },
                "Price": {
                    "id": "price_id",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "cost_of_next_trip_id",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "last_ordered_id",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "meals_id",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "db_id",
                        "synced_property_name": "related_property_name",
                        "synced_property_id": "related_property_id"
                    }
                },
                "Number of meals": {
                    "id": "number_of_meals_id",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "rollup_property_name": "Name",
                        "relation_property_name": "Meals",
                        "rollup_property_id": "rollup_property_id",
                        "relation_property_id": "relation_property_id",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "store_availability_id",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": []
                    }
                },
                "+1": {
                    "id": "plus_one_id",
                    "name": "+1",
                    "type": "people",
                    "people": {}
                },
                "Photo": {
                    "id": "photo_id",
                    "name": "Photo",
                    "type": "files",
                    "files": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        database_id = "f83086d5-451a-4ad7-88d7-4533308066bd"
        name = "Grocery List"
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
                    "options": []
                }
            },
            "Price": {
                "number": {
                    "format": "dollar"
                }
            },
            "Cost of next trip": {
                "formula": {
                    "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                }
            },
            "Last ordered": {
                "date": {}
            },
            "Meals": {
                "relation": {
                    "database_id": "db_id",
                    "synced_property_name": "related_property_name",
                    "synced_property_id": "related_property_id"
                }
            },
            "Number of meals": {
                "rollup": {
                    "rollup_property_name": "Name",
                    "relation_property_name": "Meals",
                    "rollup_property_id": "rollup_property_id",
                    "relation_property_id": "relation_property_id",
                    "function": "count"
                }
            },
            "Store availability": {
                "multi_select": {
                    "options": []
                }
            },
            "+1": {
                "people": {}
            },
            "Photo": {
                "files": {}
            }
        }
        
        # 调用方法
        data_source = self.client.create_data_source(database_id, name, properties)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/data_sources")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["parent"]["database_id"], database_id)
        self.assertEqual(request_data["name"], name)
        self.assertEqual(request_data["properties"], properties)
        
        # 验证结果
        self.assertIsInstance(data_source, DataSource)
        self.assertEqual(data_source.id, "f83086d5-451a-4ad7-88d7-4533308066bd")
        self.assertEqual(data_source.object, "data_source")
        self.assertEqual(len(data_source.properties), 12)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_retrieve_data_source_example(self, mock_make_request):
        """测试基于API文档的获取数据源示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "data_source",
            "id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "created_time": "2025-08-27T15:28:00.000Z",
            "last_edited_time": "2025-08-27T15:28:00.000Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "title": [{"type": "text", "text": {"content": "Grocery List"}}],
            "description": [{"type": "text", "text": {"content": "Grocery List Description"}}],
            "icon": None,
            "cover": None,
            "data_source_type": "database",
            "database_id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "parent": {
                "type": "workspace",
                "workspace": True
            },
            "url": "https://www.notion.so/f83086d5451a4ad788d7-4533308066bd",
            "public_url": None,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                },
                "Description": {
                    "id": "description_id",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "in_stock_id",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "food_group_id",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": []
                    }
                },
                "Price": {
                    "id": "price_id",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "cost_of_next_trip_id",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "last_ordered_id",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "meals_id",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "db_id",
                        "synced_property_name": "related_property_name",
                        "synced_property_id": "related_property_id"
                    }
                },
                "Number of meals": {
                    "id": "number_of_meals_id",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "rollup_property_name": "Name",
                        "relation_property_name": "Meals",
                        "rollup_property_id": "rollup_property_id",
                        "relation_property_id": "relation_property_id",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "store_availability_id",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": []
                    }
                },
                "+1": {
                    "id": "plus_one_id",
                    "name": "+1",
                    "type": "people",
                    "people": {}
                },
                "Photo": {
                    "id": "photo_id",
                    "name": "Photo",
                    "type": "files",
                    "files": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 调用方法
        data_source = self.client.retrieve_data_source("f83086d5-451a-4ad7-88d7-4533308066bd")
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "GET")
        self.assertEqual(args[1], "/data_sources/f83086d5-451a-4ad7-88d7-4533308066bd")
        
        # 验证结果
        self.assertIsInstance(data_source, DataSource)
        self.assertEqual(data_source.id, "f83086d5-451a-4ad7-88d7-4533308066bd")
        self.assertEqual(data_source.object, "data_source")
        self.assertEqual(data_source.title[0]["text"]["content"], "Grocery List")
        self.assertEqual(len(data_source.properties), 12)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_update_data_source_example(self, mock_make_request):
        """测试基于API文档的更新数据源示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "data_source",
            "id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "created_time": "2025-08-27T15:28:00.000Z",
            "last_edited_time": "2025-08-27T16:28:00.000Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "name": "Grocery List",
            "description": "Grocery List Description",
            "icon": {
                "type": "emoji",
                "emoji": "✅"
            },
            "cover": None,
            "data_source_type": "database",
            "database_id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "parent": {
                "type": "workspace",
                "workspace": True
            },
            "url": "https://www.notion.so/f83086d5451a4ad788d7-4533308066bd",
            "public_url": None,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                },
                "Description": {
                    "id": "description_id",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "in_stock_id",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "food_group_id",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": []
                    }
                },
                "Price": {
                    "id": "price_id",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "cost_of_next_trip_id",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "last_ordered_id",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "meals_id",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "db_id",
                        "synced_property_name": "related_property_name",
                        "synced_property_id": "related_property_id"
                    }
                },
                "Number of meals": {
                    "id": "number_of_meals_id",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "rollup_property_name": "Name",
                        "relation_property_name": "Meals",
                        "rollup_property_id": "rollup_property_id",
                        "relation_property_id": "relation_property_id",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "store_availability_id",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": []
                    }
                },
                "+1": {
                    "id": "plus_one_id",
                    "name": "+1",
                    "type": "people",
                    "people": {}
                },
                "Photo": {
                    "id": "photo_id",
                    "name": "Photo",
                    "type": "files",
                    "files": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        name = "Grocery List"
        icon = {
            "type": "emoji",
            "emoji": "✅"
        }
        
        # 调用方法
        data_source = self.client.update_data_source("f83086d5-451a-4ad7-88d7-4533308066bd", name, icon=icon)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "/data_sources/f83086d5-451a-4ad7-88d7-4533308066bd")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["name"], name)
        self.assertEqual(request_data["icon"], icon)
        
        # 验证结果
        self.assertIsInstance(data_source, DataSource)
        self.assertEqual(data_source.id, "f83086d5-451a-4ad7-88d7-4533308066bd")
        self.assertEqual(data_source.object, "data_source")
        self.assertEqual(data_source.last_edited_time, "2025-08-27T16:28:00.000Z")
        self.assertIsNotNone(data_source.icon)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_update_data_source_properties_example(self, mock_make_request):
        """测试基于API文档的更新数据源属性示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "data_source",
            "id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "created_time": "2025-08-27T15:28:00.000Z",
            "last_edited_time": "2025-08-27T17:28:00.000Z",
            "created_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "last_edited_by": {
                "object": "user",
                "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
            },
            "name": "Grocery List",
            "description": "Grocery List Description",
            "icon": None,
            "cover": None,
            "data_source_type": "database",
            "database_id": "f83086d5-451a-4ad7-88d7-4533308066bd",
            "archived": False,
            "in_trash": False,
            "is_inline": False,
            "parent": {
                "type": "workspace",
                "workspace": True
            },
            "url": "https://www.notion.so/f83086d5451a4ad788d7-4533308066bd",
            "public_url": None,
            "properties": {
                "Name": {
                    "id": "title",
                    "name": "Name",
                    "type": "title",
                    "title": {}
                },
                "Description": {
                    "id": "description_id",
                    "name": "Description",
                    "type": "rich_text",
                    "rich_text": {}
                },
                "In stock": {
                    "id": "in_stock_id",
                    "name": "In stock",
                    "type": "checkbox",
                    "checkbox": {}
                },
                "Food group": {
                    "id": "food_group_id",
                    "name": "Food group",
                    "type": "select",
                    "select": {
                        "options": [
                            {
                                "id": "65a94382-0830-44bf-8aca-469d621228e2",
                                "name": "🥦Vegetable",
                                "color": "green"
                            },
                            {
                                "id": "7da9d128-8421-4914-9d92-37a2b9fc8c7d",
                                "name": "🍎Fruit",
                                "color": "red"
                            },
                            {
                                "id": "8c7a1f3d-9a42-4b0e-8d1c-5e1f2a3b4c5d",
                                "name": "💪Protein",
                                "color": "yellow"
                            }
                        ]
                    }
                },
                "Price": {
                    "id": "price_id",
                    "name": "Price",
                    "type": "number",
                    "number": {
                        "format": "dollar"
                    }
                },
                "Cost of next trip": {
                    "id": "cost_of_next_trip_id",
                    "name": "Cost of next trip",
                    "type": "formula",
                    "formula": {
                        "expression": "if(prop(\"In stock\"), 0, prop(\"Price\"))"
                    }
                },
                "Last ordered": {
                    "id": "last_ordered_id",
                    "name": "Last ordered",
                    "type": "date",
                    "date": {}
                },
                "Meals": {
                    "id": "meals_id",
                    "name": "Meals",
                    "type": "relation",
                    "relation": {
                        "database_id": "db_id",
                        "synced_property_name": "related_property_name",
                        "synced_property_id": "related_property_id"
                    }
                },
                "Number of meals": {
                    "id": "number_of_meals_id",
                    "name": "Number of meals",
                    "type": "rollup",
                    "rollup": {
                        "rollup_property_name": "Name",
                        "relation_property_name": "Meals",
                        "rollup_property_id": "rollup_property_id",
                        "relation_property_id": "relation_property_id",
                        "function": "count"
                    }
                },
                "Store availability": {
                    "id": "store_availability_id",
                    "name": "Store availability",
                    "type": "multi_select",
                    "multi_select": {
                        "options": [
                            {
                                "id": "d209b920-212c-4040-9d4a-bdf349dd909d",
                                "name": "Duc Loi Market",
                                "color": "blue"
                            },
                            {
                                "id": "94075999-91ab-43a1-b6f3-7900f09d884d",
                                "name": "Giant Eagle",
                                "color": "gray"
                            }
                        ]
                    }
                },
                "+1": {
                    "id": "plus_one_id",
                    "name": "+1",
                    "type": "people",
                    "people": {}
                },
                "Photo": {
                    "id": "photo_id",
                    "name": "Photo",
                    "type": "files",
                    "files": {}
                }
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        properties = {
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
            "Store availability": {
                "multi_select": {
                    "options": [
                        {
                            "name": "Duc Loi Market",
                            "color": "blue"
                        },
                        {
                            "name": "Giant Eagle",
                            "color": "gray"
                        }
                    ]
                }
            }
        }
        
        # 调用方法
        data_source = self.client.update_data_source_properties("f83086d5-451a-4ad7-88d7-4533308066bd", properties)
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "PATCH")
        self.assertEqual(args[1], "/data_sources/f83086d5-451a-4ad7-88d7-4533308066bd")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["properties"], properties)
        
        # 验证结果
        self.assertIsInstance(data_source, DataSource)
        self.assertEqual(data_source.id, "f83086d5-451a-4ad7-88d7-4533308066bd")
        self.assertEqual(data_source.object, "data_source")
        self.assertEqual(data_source.last_edited_time, "2025-08-27T17:28:00.000Z")
        self.assertEqual(len(data_source.properties["Food group"]["select"]["options"]), 3)
        self.assertEqual(len(data_source.properties["Store availability"]["multi_select"]["options"]), 2)
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_query_data_source_example(self, mock_make_request):
        """测试基于API文档的查询数据源示例"""
        # 模拟API响应（基于API文档示例）
        mock_response = Mock()
        mock_response.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "12345678-1234-1234-1234-123456789012",
                    "created_time": "2025-08-27T15:28:00.000Z",
                    "last_edited_time": "2025-08-27T15:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "f83086d5-451a-4ad7-88d7-4533308066bd"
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
                        },
                        "Food group": {
                            "id": "food_group_id",
                            "type": "select",
                            "select": {
                                "id": "65a94382-0830-44bf-8aca-469d621228e2",
                                "name": "🥦Vegetable",
                                "color": "green"
                            }
                        },
                        "Price": {
                            "id": "price_id",
                            "type": "number",
                            "number": 2.5
                        },
                        "Cost of next trip": {
                            "id": "cost_of_next_trip_id",
                            "type": "formula",
                            "formula": {
                                "type": "number",
                                "number": 0
                            }
                        },
                        "Last ordered": {
                            "id": "last_ordered_id",
                            "type": "date",
                            "date": {
                                "start": "2025-08-26",
                                "end": None,
                                "time_zone": None
                            }
                        },
                        "Meals": {
                            "id": "meals_id",
                            "type": "relation",
                            "relation": [
                                {
                                    "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                                }
                            ]
                        },
                        "Number of meals": {
                            "id": "number_of_meals_id",
                            "type": "rollup",
                            "rollup": {
                                "type": "number",
                                "number": 1,
                                "function": "count"
                            }
                        },
                        "Store availability": {
                            "id": "store_availability_id",
                            "type": "multi_select",
                            "multi_select": [
                                {
                                    "id": "d209b920-212c-4040-9d4a-bdf349dd909d",
                                    "name": "Duc Loi Market",
                                    "color": "blue"
                                },
                                {
                                    "id": "94075999-91ab-43a1-b6f3-7900f09d884d",
                                    "name": "Giant Eagle",
                                    "color": "gray"
                                }
                            ]
                        },
                        "+1": {
                            "id": "plus_one_id",
                            "type": "people",
                            "people": []
                        },
                        "Photo": {
                            "id": "photo_id",
                            "type": "files",
                            "files": []
                        }
                    },
                    "url": "https://www.notion.so/12345678123412341234123456789012",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "data_source_query",
            "data_source_query": {
                "data_source_id": "f83086d5-451a-4ad7-88d7-4533308066bd"
            }
        }
        mock_make_request.return_value = mock_response
        
        # 准备请求数据
        filter_obj = {
            "property": "In stock",
            "checkbox": {
                "equals": True
            }
        }
        sorts = [
            {
                "property": "Last ordered",
                "direction": "ascending"
            }
        ]
        
        # 调用方法
        result = self.client.query_data_source("f83086d5-451a-4ad7-88d7-4533308066bd", filter=filter_obj, sorts=sorts)
        pages = result["results"]
        
        # 验证请求
        mock_make_request.assert_called_once()
        args, kwargs = mock_make_request.call_args
        self.assertEqual(args[0], "POST")
        self.assertEqual(args[1], "/data_sources/f83086d5-451a-4ad7-88d7-4533308066bd/query")
        self.assertIn("data", kwargs)
        request_data = json.loads(kwargs["data"])
        self.assertEqual(request_data["filter"], filter_obj)
        self.assertEqual(request_data["sorts"], sorts)
        
        # 验证结果
        self.assertIsInstance(result, dict)
        self.assertIsInstance(pages, list)
        self.assertEqual(len(pages), 1)
        page = pages[0]
        self.assertEqual(page["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(page["object"], "page")
        self.assertTrue(page["properties"]["In stock"]["checkbox"])
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_query_data_source_pagination_example(self, mock_make_request):
        """测试基于API文档的分页查询数据源示例"""
        # 模拟API响应（基于API文档示例）
        mock_response1 = Mock()
        mock_response1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "12345678-1234-1234-1234-123456789012",
                    "created_time": "2025-08-27T15:28:00.000Z",
                    "last_edited_time": "2025-08-27T15:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "f83086d5-451a-4ad7-88d7-4533308066bd"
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
                    "url": "https://www.notion.so/12345678123412341234123456789012",
                    "public_url": None
                }
            ],
            "next_cursor": "next_cursor_value",
            "has_more": True,
            "type": "data_source_query",
            "data_source_query": {
                "data_source_id": "f83086d5-451a-4ad7-88d7-4533308066bd"
            }
        }
        
        mock_response2 = Mock()
        mock_response2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "23456789-2345-2345-2345-234567890123",
                    "created_time": "2025-08-27T16:28:00.000Z",
                    "last_edited_time": "2025-08-27T16:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "98ad959b-2b6a-4774-80ee-00246fb0ea9b"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "f83086d5-451a-4ad7-88d7-4533308066bd"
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
                                        "content": "Baby Spinach",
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
                                    "plain_text": "Baby Spinach",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/23456789234523452345234567890123",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "data_source_query",
            "data_source_query": {
                "data_source_id": "f83086d5-451a-4ad7-88d7-4533308066bd"
            }
        }
        
        # 设置模拟响应序列
        mock_make_request.side_effect = [mock_response1, mock_response2]
        
        # 调用方法
        pages = list(self.client.query_all_data_source_pages("f83086d5-451a-4ad7-88d7-4533308066bd"))
        
        # 验证请求次数
        self.assertEqual(mock_make_request.call_count, 2)
        
        # 验证第一次请求
        args1, kwargs1 = mock_make_request.call_args_list[0]
        self.assertEqual(args1[0], "POST")
        self.assertEqual(args1[1], "/data_sources/f83086d5-451a-4ad7-88d7-4533308066bd/query")
        self.assertIn("data", kwargs1)
        request_data1 = json.loads(kwargs1["data"])
        self.assertEqual(request_data1.get("start_cursor"), None)
        
        # 验证第二次请求
        args2, kwargs2 = mock_make_request.call_args_list[1]
        self.assertEqual(args2[0], "POST")
        self.assertEqual(args2[1], "/data_sources/f83086d5-451a-4ad7-88d7-4533308066bd/query")
        self.assertIn("data", kwargs2)
        request_data2 = json.loads(kwargs2["data"])
        self.assertEqual(request_data2.get("start_cursor"), "next_cursor_value")
        
        # 验证结果
        self.assertIsInstance(pages, list)
        self.assertEqual(len(pages), 2)
        self.assertEqual(pages[0]["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(pages[1]["id"], "23456789-2345-2345-2345-234567890123")
        
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_query_all_data_source_pages_example(self, mock_make_request):
        """测试基于API文档的一次性获取所有页面示例"""
        # 模拟第一次API响应（有更多页面）
        mock_response_1 = Mock()
        mock_response_1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "page1",
                    "created_time": "2025-08-27T15:28:00.000Z",
                    "last_edited_time": "2025-08-27T15:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "user1"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "user1"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "test_data_source_id"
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
                                        "content": "Page 1",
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
                                    "plain_text": "Page 1",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/page1",
                    "public_url": None
                }
            ],
            "next_cursor": "next_cursor_value",
            "has_more": True,
            "type": "page_or_data_source",
            "page_or_data_source": {}
        }
        
        # 模拟第二次API响应（最后一页）
        mock_response_2 = Mock()
        mock_response_2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "page2",
                    "created_time": "2025-08-27T16:28:00.000Z",
                    "last_edited_time": "2025-08-27T16:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "user2"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "user2"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "test_data_source_id"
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
                                        "content": "Page 2",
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
                                    "plain_text": "Page 2",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/page2",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "page_or_data_source",
            "page_or_data_source": {}
        }
        
        mock_response_1.raise_for_status.return_value = None
        mock_response_2.raise_for_status.return_value = None
        mock_make_request.side_effect = [mock_response_1, mock_response_2]
        
        # 准备请求数据
        data_source_id = "test_data_source_id"
        
        # 调用方法
        pages = list(self.client.query_all_data_source_pages(data_source_id, page_size=1))
        
        # 验证请求次数
        self.assertEqual(mock_make_request.call_count, 2)
        
        # 验证第一次请求
        args1, kwargs1 = mock_make_request.call_args_list[0]
        self.assertEqual(args1[0], "POST")
        self.assertEqual(args1[1], "/data_sources/test_data_source_id/query")
        self.assertIn("data", kwargs1)
        request_data1 = json.loads(kwargs1["data"])
        self.assertEqual(request_data1.get("page_size"), 1)
        self.assertEqual(request_data1.get("start_cursor"), None)
        
        # 验证第二次请求
        args2, kwargs2 = mock_make_request.call_args_list[1]
        self.assertEqual(args2[0], "POST")
        self.assertEqual(args2[1], "/data_sources/test_data_source_id/query")
        self.assertIn("data", kwargs2)
        request_data2 = json.loads(kwargs2["data"])
        self.assertEqual(request_data2.get("page_size"), 1)
        self.assertEqual(request_data2.get("start_cursor"), "next_cursor_value")
        
        # 验证结果
        self.assertEqual(len(pages), 2)
        self.assertEqual(pages[0]["id"], "page1")
        self.assertEqual(pages[1]["id"], "page2")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_query_all_data_source_pages_example(self, mock_make_request):
        """测试基于API文档的一次性获取所有页面示例"""
        # 模拟第一次API响应（有更多页面）
        mock_response_1 = Mock()
        mock_response_1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "page1",
                    "created_time": "2025-08-27T15:28:00.000Z",
                    "last_edited_time": "2025-08-27T15:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "user1"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "user1"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "test_data_source_id"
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
                                        "content": "Page 1",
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
                                    "plain_text": "Page 1",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/page1",
                    "public_url": None
                }
            ],
            "next_cursor": "next_cursor_value",
            "has_more": True,
            "type": "page_or_data_source",
            "page_or_data_source": {}
        }
        
        # 模拟第二次API响应（最后一页）
        mock_response_2 = Mock()
        mock_response_2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "page2",
                    "created_time": "2025-08-27T16:28:00.000Z",
                    "last_edited_time": "2025-08-27T16:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "user2"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "user2"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "test_data_source_id"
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
                                        "content": "Page 2",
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
                                    "plain_text": "Page 2",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/page2",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "page_or_data_source",
            "page_or_data_source": {}
        }
        
        mock_response_1.raise_for_status.return_value = None
        mock_response_2.raise_for_status.return_value = None
        mock_make_request.side_effect = [mock_response_1, mock_response_2]
        
        # 准备请求数据
        data_source_id = "test_data_source_id"
        
        # 调用方法
        pages = list(self.client.query_all_data_source_pages(data_source_id, page_size=1))
        
        # 验证结果
        self.assertEqual(len(pages), 2)
        self.assertEqual(pages[0]["id"], "page1")
        self.assertEqual(pages[1]["id"], "page2")
        
    @patch('notion_api_client.NotionAPIClient._make_request')
    def test_query_all_data_source_page_objects_example(self, mock_make_request):
        """测试基于API文档的一次性获取所有页面对象示例"""
        # 模拟第一次API响应（有更多页面）
        mock_response_1 = Mock()
        mock_response_1.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "page1",
                    "created_time": "2025-08-27T15:28:00.000Z",
                    "last_edited_time": "2025-08-27T15:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "user1"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "user1"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "test_data_source_id"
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
                                        "content": "Page 1",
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
                                    "plain_text": "Page 1",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/page1",
                    "public_url": None
                }
            ],
            "next_cursor": "next_cursor_value",
            "has_more": True,
            "type": "page_or_data_source",
            "page_or_data_source": {}
        }
        
        # 模拟第二次API响应（最后一页）
        mock_response_2 = Mock()
        mock_response_2.json.return_value = {
            "object": "list",
            "results": [
                {
                    "object": "page",
                    "id": "page2",
                    "created_time": "2025-08-27T16:28:00.000Z",
                    "last_edited_time": "2025-08-27T16:28:00.000Z",
                    "created_by": {
                        "object": "user",
                        "id": "user2"
                    },
                    "last_edited_by": {
                        "object": "user",
                        "id": "user2"
                    },
                    "cover": None,
                    "icon": None,
                    "parent": {
                        "type": "data_source_id",
                        "data_source_id": "test_data_source_id"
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
                                        "content": "Page 2",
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
                                    "plain_text": "Page 2",
                                    "href": None
                                }
                            ]
                        }
                    },
                    "url": "https://www.notion.so/page2",
                    "public_url": None
                }
            ],
            "next_cursor": None,
            "has_more": False,
            "type": "page_or_data_source",
            "page_or_data_source": {}
        }
        
        mock_response_1.raise_for_status.return_value = None
        mock_response_2.raise_for_status.return_value = None
        mock_make_request.side_effect = [mock_response_1, mock_response_2]
        
        # 准备请求数据
        data_source_id = "test_data_source_id"
        
        # 调用方法
        pages = list(self.client.query_all_data_source_page_objects(data_source_id, page_size=1))
        
        # 验证请求次数
        self.assertEqual(mock_make_request.call_count, 2)
        
        # 验证第一次请求
        args1, kwargs1 = mock_make_request.call_args_list[0]
        self.assertEqual(args1[0], "POST")
        self.assertEqual(args1[1], "/data_sources/test_data_source_id/query")
        self.assertIn("data", kwargs1)
        request_data1 = json.loads(kwargs1["data"])
        self.assertEqual(request_data1.get("page_size"), 1)
        self.assertEqual(request_data1.get("start_cursor"), None)
        
        # 验证第二次请求
        args2, kwargs2 = mock_make_request.call_args_list[1]
        self.assertEqual(args2[0], "POST")
        self.assertEqual(args2[1], "/data_sources/test_data_source_id/query")
        self.assertIn("data", kwargs2)
        request_data2 = json.loads(kwargs2["data"])
        self.assertEqual(request_data2.get("page_size"), 1)
        self.assertEqual(request_data2.get("start_cursor"), "next_cursor_value")
        
        # 验证结果
        self.assertEqual(len(pages), 2)
        self.assertIsInstance(pages[0], Page)
        self.assertIsInstance(pages[1], Page)
        self.assertEqual(pages[0].id, "page1")
        self.assertEqual(pages[1].id, "page2")

if __name__ == '__main__':
    unittest.main()