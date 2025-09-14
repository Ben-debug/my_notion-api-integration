# test_page_property_value.py
import unittest
from typing import List, Dict, Any, Optional, Union
from dataclasses import dataclass, field

from rich_text import RichText, TextRichText, TextContent, Annotations, RichTextType, Color
from page_property_value import (
    PagePropertyValue, TitlePageProperty, RichTextPageProperty, NumberPageProperty,
    SelectPageProperty, MultiSelectPageProperty, DatePageProperty, PeoplePageProperty,
    FilesPageProperty, CheckboxPageProperty, URLPageProperty, EmailPageProperty,
    PhoneNumberPageProperty, FormulaPageProperty, RelationPageProperty, RollupPageProperty,
    CreatedTimePageProperty, CreatedByPageProperty, LastEditedTimePageProperty,
    LastEditedByPageProperty, StatusPageProperty, UniqueIdPageProperty,
    VerificationPageProperty
)
from type_objects import (
    DateObject, SelectOptionObject, FormulaObject, StatusObject, 
    UniqueIdObject, RelationObject, RollupObject, ISO8601DateTime
)
from property_object import PropertyType
from user import User



class TestPagePropertyValue(unittest.TestCase):
    """测试PagePropertyValue及其子类"""

    def test_default_values(self):
        """测试默认值"""
        prop = PagePropertyValue()
        self.assertEqual(prop.id, "")
        self.assertEqual(prop.type, PropertyType.TITLE)

    def test_title_page_property(self):
        """测试TitlePageProperty类"""
        # 创建一个简单的文本富文本对象
        text_content = TextContent(content="Test Title")
        annotations = Annotations()
        rich_text = TextRichText(
            type=RichTextType.TEXT,
            text=text_content,
            annotations=annotations,
            plain_text="Test Title"
        )
        
        # 创建标题属性
        title_prop = TitlePageProperty(
            id="title_id",
            title=[rich_text]
        )
        
        # 测试序列化
        data = title_prop.to_dict()
        self.assertEqual(data["id"], "title_id")
        self.assertEqual(data["type"], "title")
        self.assertIsInstance(data["title"], list)
        
        # 测试请求格式序列化
        request_data = title_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIn("title", request_data)
        
        # 测试反序列化
        new_prop = TitlePageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "title_id")
        self.assertEqual(new_prop.type, PropertyType.TITLE)

    def test_title_page_property_api_examples(self):
        """测试基于Notion API文档的Title页面属性示例"""
        # 示例: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#title)
        post_example_data = {
            "properties": {
                "Name": {
                    "title": [
                        {
                            "text": {
                                "content": "A new page"
                            }
                        }
                    ]
                }
            }
        }
        
        # 创建TitlePageProperty对象
        title_prop = TitlePageProperty.from_dict(post_example_data["properties"]["Name"])
        
        # 验证对象属性
        self.assertEqual(title_prop.type, PropertyType.TITLE)
        self.assertEqual(len(title_prop.title), 1)
        # 注意：这里我们直接检查字典，因为我们没有完全实现RichText的反序列化
        self.assertEqual(title_prop.title[0]["text"]["content"], "A new page")
        
        # 测试序列化（响应格式）
        serialized_data = title_prop.to_dict()
        self.assertEqual(serialized_data["type"], "title")
        self.assertEqual(len(serialized_data["title"]), 1)
        self.assertEqual(serialized_data["title"][0]["text"]["content"], "A new page")
        
        # 测试请求格式序列化
        request_data = title_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIn("title", request_data)
        self.assertEqual(len(request_data["title"]), 1)
        self.assertEqual(request_data["title"][0]["text"]["content"], "A new page")
        
        # 示例: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#title)
        get_example_data = {
            "Name": {
                "id": "title",
                "type": "title",
                "title": [
                    {
                        "type": "text",
                        "text": {
                            "content": "A new page",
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
                        "plain_text": "A new page",
                        "href": None
                    }
                ]
            }
        }
        
        # 从字典创建对象
        title_prop = TitlePageProperty.from_dict(get_example_data["Name"])
        
        # 验证对象属性
        self.assertEqual(title_prop.id, "title")
        self.assertEqual(title_prop.type, PropertyType.TITLE)
        self.assertEqual(len(title_prop.title), 1)
        # 注意：这里我们直接检查字典，因为我们没有完全实现RichText的反序列化
        self.assertEqual(title_prop.title[0]["plain_text"], "A new page")
        
        # 测试序列化（响应格式）
        serialized_data = title_prop.to_dict()
        self.assertEqual(serialized_data["id"], "title")
        self.assertEqual(serialized_data["type"], "title")
        self.assertEqual(len(serialized_data["title"]), 1)
        self.assertEqual(serialized_data["title"][0]["plain_text"], "A new page")
        
        # 测试请求格式序列化
        request_data = title_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIn("title", request_data)

    def test_rich_text_page_property(self):
        """测试RichTextPageProperty类"""
        # 创建一个简单的文本富文本对象
        text_content = TextContent(content="Test Rich Text")
        annotations = Annotations()
        rich_text = TextRichText(
            type=RichTextType.TEXT,
            text=text_content,
            annotations=annotations,
            plain_text="Test Rich Text"
        )
        
        # 创建富文本属性
        rich_text_prop = RichTextPageProperty(
            id="rich_text_id",
            rich_text=[rich_text]
        )
        
        # 测试序列化
        data = rich_text_prop.to_dict()
        self.assertEqual(data["id"], "rich_text_id")
        self.assertEqual(data["type"], "rich_text")
        self.assertIsInstance(data["rich_text"], list)
        
        # 测试请求格式序列化
        request_data = rich_text_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIn("rich_text", request_data)
        
        # 测试反序列化
        new_prop = RichTextPageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "rich_text_id")
        self.assertEqual(new_prop.type, PropertyType.RICH_TEXT)

    def test_rich_text_page_property_api_examples(self):
        """测试基于Notion API文档的Rich text页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#rich-text)
        post_example_data = {
            "properties": {
                "Description": {
                    "rich_text": [
                        {
                            "text": {
                                "content": "This is a new page"
                            }
                        }
                    ]
                }
            }
        }
        
        # 创建RichTextPageProperty对象
        rich_text_prop = RichTextPageProperty.from_dict(post_example_data["properties"]["Description"])
        
        # 验证对象属性
        self.assertEqual(rich_text_prop.type, PropertyType.RICH_TEXT)
        self.assertEqual(len(rich_text_prop.rich_text), 1)
        # 注意：这里我们直接检查字典，因为我们没有完全实现RichText的反序列化
        self.assertEqual(rich_text_prop.rich_text[0]["text"]["content"], "This is a new page")
        
        # 测试序列化（响应格式）
        serialized_data = rich_text_prop.to_dict()
        self.assertEqual(serialized_data["type"], "rich_text")
        self.assertEqual(len(serialized_data["rich_text"]), 1)
        self.assertEqual(serialized_data["rich_text"][0]["text"]["content"], "This is a new page")
        
        # 测试请求格式序列化
        request_data = rich_text_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIn("rich_text", request_data)
        self.assertEqual(len(request_data["rich_text"]), 1)
        self.assertEqual(request_data["rich_text"][0]["text"]["content"], "This is a new page")
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#rich-text)
        get_example_data = {
            "Description": {
                "id": "j%3F%5C%5C",
                "type": "rich_text",
                "rich_text": [
                    {
                        "type": "text",
                        "text": {
                            "content": "This is a new page",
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
                        "plain_text": "This is a new page",
                        "href": None
                    }
                ]
            }
        }
        
        # 从字典创建对象
        rich_text_prop = RichTextPageProperty.from_dict(get_example_data["Description"])
        
        # 验证对象属性
        self.assertEqual(rich_text_prop.id, "j%3F%5C%5C")
        self.assertEqual(rich_text_prop.type, PropertyType.RICH_TEXT)
        self.assertEqual(len(rich_text_prop.rich_text), 1)
        # 注意：这里我们直接检查字典，因为我们没有完全实现RichText的反序列化
        self.assertEqual(rich_text_prop.rich_text[0]["plain_text"], "This is a new page")
        
        # 测试序列化（响应格式）
        serialized_data = rich_text_prop.to_dict()
        self.assertEqual(serialized_data["id"], "j%3F%5C%5C")
        self.assertEqual(serialized_data["type"], "rich_text")
        self.assertEqual(len(serialized_data["rich_text"]), 1)
        self.assertEqual(serialized_data["rich_text"][0]["plain_text"], "This is a new page")
        
        # 测试请求格式序列化
        request_data = rich_text_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIn("rich_text", request_data)

    def test_number_page_property(self):
        """测试NumberPageProperty类"""
        # 测试整数
        num_prop = NumberPageProperty(id="num_id", number=42)
        data = num_prop.to_dict()
        self.assertEqual(data["id"], "num_id")
        self.assertEqual(data["type"], "number")
        self.assertEqual(data["number"], 42)
        
        # 测试请求格式序列化
        request_data = num_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["number"], 42)
        
        new_prop = NumberPageProperty.from_dict(data)
        self.assertEqual(new_prop.number, 42)
        
        # 测试浮点数
        num_prop = NumberPageProperty(id="num_id", number=3.14)
        data = num_prop.to_dict()
        self.assertEqual(data["number"], 3.14)
        
        # 测试请求格式序列化
        request_data = num_prop.to_request_dict()
        self.assertEqual(request_data["number"], 3.14)
        
        new_prop = NumberPageProperty.from_dict(data)
        self.assertEqual(new_prop.number, 3.14)
        
        # 测试None值
        num_prop = NumberPageProperty(id="num_id", number=None)
        data = num_prop.to_dict()
        self.assertIsNone(data["number"])
        
        # 测试请求格式序列化
        request_data = num_prop.to_request_dict()
        self.assertIsNone(request_data["number"])
        
        new_prop = NumberPageProperty.from_dict(data)
        self.assertIsNone(new_prop.number)

    def test_number_page_property_api_examples(self):
        """测试基于Notion API文档的Number页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#number)
        post_example_data = {
            "properties": {
                "Price": {
                    "number": 42
                }
            }
        }
        
        # 创建NumberPageProperty对象
        num_prop = NumberPageProperty(number=42)
        
        # 验证对象属性
        self.assertEqual(num_prop.type, PropertyType.NUMBER)
        self.assertEqual(num_prop.number, 42)
        
        # 测试序列化（响应格式）
        serialized_data = num_prop.to_dict()
        self.assertEqual(serialized_data["type"], "number")
        self.assertEqual(serialized_data["number"], 42)
        
        # 测试请求格式序列化
        request_data = num_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["number"], 42)
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#number)
        get_example_data = {
            "Price": {
                "id": "r%3Dxp",
                "type": "number",
                "number": 42
            }
        }
        
        # 从字典创建对象
        num_prop = NumberPageProperty.from_dict(get_example_data["Price"])
        
        # 验证对象属性
        self.assertEqual(num_prop.id, "r%3Dxp")
        self.assertEqual(num_prop.type, PropertyType.NUMBER)
        self.assertEqual(num_prop.number, 42)
        
        # 测试序列化（响应格式）
        serialized_data = num_prop.to_dict()
        self.assertEqual(serialized_data["id"], "r%3Dxp")
        self.assertEqual(serialized_data["type"], "number")
        self.assertEqual(serialized_data["number"], 42)
        
        # 测试请求格式序列化
        request_data = num_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["number"], 42)

    def test_number_page_property_serialization(self):
        """测试NumberPageProperty的序列化和反序列化"""
        # 测试正常情况
        original = NumberPageProperty(id="test", number=123)
        data = original.to_dict()
        restored = NumberPageProperty.from_dict(data)
        self.assertEqual(original.number, restored.number)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["number"], 123)
        
        # 测试浮点数
        original = NumberPageProperty(id="test", number=123.45)
        data = original.to_dict()
        restored = NumberPageProperty.from_dict(data)
        self.assertEqual(original.number, restored.number)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["number"], 123.45)
        
        # 测试None值
        original = NumberPageProperty(id="test", number=None)
        data = original.to_dict()
        restored = NumberPageProperty.from_dict(data)
        self.assertIsNone(restored.number)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["number"])

    def test_select_page_property(self):
        """测试SelectPageProperty类"""
        # 创建选择选项对象
        select_option = SelectOptionObject(
            id="ed1a7586-3624-4f40-84d0-34f18c9a003f",
            name="High Priority",
            color="red"
        )
        
        # 创建选择属性
        select_prop = SelectPageProperty(
            id="select_id",
            select=select_option
        )
        
        # 测试序列化
        data = select_prop.to_dict()
        self.assertEqual(data["id"], "select_id")
        self.assertEqual(data["type"], "select")
        self.assertIsNotNone(data["select"])
        self.assertEqual(data["select"]["id"], "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(data["select"]["name"], "High Priority")
        self.assertEqual(data["select"]["color"], "red")
        
        # 测试请求格式序列化
        request_data = select_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIsNotNone(request_data["select"])
        self.assertNotIn("id", request_data["select"])
        self.assertNotIn("color", request_data["select"])
        self.assertEqual(request_data["select"]["name"], "High Priority")
        
        # 测试反序列化
        new_prop = SelectPageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "select_id")
        self.assertEqual(new_prop.type, PropertyType.SELECT)
        self.assertIsNotNone(new_prop.select)
        self.assertEqual(new_prop.select.id, "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(new_prop.select.name, "High Priority")
        self.assertEqual(new_prop.select.color, "red")

    def test_select_page_property_serialization(self):
        """测试SelectPageProperty的序列化和反序列化"""
        # 测试正常情况
        option = SelectOptionObject(id="1", name="Option 1", color="blue")
        original = SelectPageProperty(id="test", select=option)
        data = original.to_dict()
        restored = SelectPageProperty.from_dict(data)
        self.assertEqual(original.select.id, restored.select.id)
        self.assertEqual(original.select.name, restored.select.name)
        self.assertEqual(original.select.color, restored.select.color)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertNotIn("id", request_data["select"])
        self.assertNotIn("color", request_data["select"])
        self.assertEqual(request_data["select"]["name"], "Option 1")
        
        # 测试None值
        original = SelectPageProperty(id="test", select=None)
        data = original.to_dict()
        restored = SelectPageProperty.from_dict(data)
        self.assertIsNone(restored.select)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["select"])

    def test_select_page_property_api_examples(self):
        """测试基于Notion API文档的Select页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#select)
        post_example_data = {
            "properties": {
                "Priority": {
                    "select": {
                        "name": "High Priority"
                    }
                }
            }
        }
        
        # 创建SelectPageProperty对象 (使用name创建)
        select_option = SelectOptionObject.for_request(name="High Priority")
        select_prop = SelectPageProperty(select=select_option)
        
        # 验证对象属性
        self.assertEqual(select_prop.type, PropertyType.SELECT)
        self.assertEqual(select_prop.select.name, "High Priority")
        
        # 测试序列化（响应格式）
        serialized_data = select_prop.to_dict()
        self.assertEqual(serialized_data["type"], "select")
        self.assertEqual(serialized_data["select"]["name"], "High Priority")
        
        # 测试请求格式序列化
        request_data = select_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["select"]["name"], "High Priority")
        self.assertNotIn("id", request_data["select"])
        self.assertNotIn("color", request_data["select"])
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#select)
        get_example_data = {
            "Priority": {
                "id": "ed1a7586-3624-4f40-84d0-34f18c9a003f",
                "type": "select",
                "select": {
                    "id": "ed1a7586-3624-4f40-84d0-34f18c9a003f",
                    "name": "High Priority",
                    "color": "red"
                }
            }
        }
        
        # 从字典创建对象
        select_prop = SelectPageProperty.from_dict(get_example_data["Priority"])
        
        # 验证对象属性
        self.assertEqual(select_prop.id, "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(select_prop.type, PropertyType.SELECT)
        self.assertIsNotNone(select_prop.select)
        self.assertEqual(select_prop.select.id, "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(select_prop.select.name, "High Priority")
        self.assertEqual(select_prop.select.color, "red")
        
        # 测试序列化（响应格式）
        serialized_data = select_prop.to_dict()
        self.assertEqual(serialized_data["id"], "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(serialized_data["type"], "select")
        self.assertEqual(serialized_data["select"]["id"], "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(serialized_data["select"]["name"], "High Priority")
        self.assertEqual(serialized_data["select"]["color"], "red")
        
        # 测试请求格式序列化
        request_data = select_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertNotIn("id", request_data["select"])
        self.assertNotIn("color", request_data["select"])
        self.assertEqual(request_data["select"]["name"], "High Priority")

    def test_multi_select_page_property(self):
        """测试MultiSelectPageProperty类"""
        # 创建选择选项对象
        option1 = SelectOptionObject(
            id="38603c02-4b5d-4075-93be-0eee79c1cf5f",
            name="Engineering",
            color="blue"
        )
        option2 = SelectOptionObject(
            id="9211665a-ef31-4dfa-92b6-749c4203ad1a",
            name="Marketing",
            color="purple"
        )
        
        # 创建多选属性
        multi_select_prop = MultiSelectPageProperty(
            id="multiselect_id",
            multi_select=[option1, option2]
        )
        
        # 测试序列化
        data = multi_select_prop.to_dict()
        self.assertEqual(data["id"], "multiselect_id")
        self.assertEqual(data["type"], "multi_select")
        self.assertIsInstance(data["multi_select"], list)
        self.assertEqual(len(data["multi_select"]), 2)
        self.assertEqual(data["multi_select"][0]["name"], "Engineering")
        self.assertEqual(data["multi_select"][1]["name"], "Marketing")
        
        # 测试请求格式序列化
        request_data = multi_select_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIsInstance(request_data["multi_select"], list)
        self.assertEqual(len(request_data["multi_select"]), 2)
        self.assertEqual(request_data["multi_select"][0]["name"], "Engineering")
        self.assertEqual(request_data["multi_select"][1]["name"], "Marketing")
        self.assertNotIn("id", request_data["multi_select"][0])
        self.assertNotIn("color", request_data["multi_select"][0])
        self.assertNotIn("id", request_data["multi_select"][1])
        self.assertNotIn("color", request_data["multi_select"][1])
        
        # 测试反序列化
        new_prop = MultiSelectPageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "multiselect_id")
        self.assertEqual(new_prop.type, PropertyType.MULTI_SELECT)
        self.assertIsInstance(new_prop.multi_select, list)
        self.assertEqual(len(new_prop.multi_select), 2)
        self.assertEqual(new_prop.multi_select[0].name, "Engineering")
        self.assertEqual(new_prop.multi_select[1].name, "Marketing")

    def test_multi_select_page_property_serialization(self):
        """测试MultiSelectPageProperty的序列化和反序列化"""
        # 测试正常情况
        options = [
            SelectOptionObject(id="1", name="Option 1", color="blue"),
            SelectOptionObject(id="2", name="Option 2", color="red")
        ]
        original = MultiSelectPageProperty(id="test", multi_select=options)
        data = original.to_dict()
        restored = MultiSelectPageProperty.from_dict(data)
        self.assertEqual(len(original.multi_select), len(restored.multi_select))
        for i in range(len(original.multi_select)):
            self.assertEqual(original.multi_select[i].id, restored.multi_select[i].id)
            self.assertEqual(original.multi_select[i].name, restored.multi_select[i].name)
            self.assertEqual(original.multi_select[i].color, restored.multi_select[i].color)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(len(request_data["multi_select"]), 2)
        self.assertEqual(request_data["multi_select"][0]["name"], "Option 1")
        self.assertEqual(request_data["multi_select"][1]["name"], "Option 2")
        self.assertNotIn("id", request_data["multi_select"][0])
        self.assertNotIn("color", request_data["multi_select"][0])
        self.assertNotIn("id", request_data["multi_select"][1])
        self.assertNotIn("color", request_data["multi_select"][1])
        
        # 测试空列表
        original = MultiSelectPageProperty(id="test", multi_select=[])
        data = original.to_dict()
        restored = MultiSelectPageProperty.from_dict(data)
        self.assertEqual(len(restored.multi_select), 0)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(len(request_data["multi_select"]), 0)

    def test_multi_select_page_property_api_examples(self):
        """测试基于Notion API文档的Multi-select页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#multi-select)
        post_example_data = {
            "properties": {
                "Departments": {
                    "multi_select": [
                        {"name": "Engineering"},
                        {"name": "Marketing"}
                    ]
                }
            }
        }
        
        # 创建MultiSelectPageProperty对象
        options = [
            SelectOptionObject.for_request(name="Engineering"),
            SelectOptionObject.for_request(name="Marketing")
        ]
        multi_select_prop = MultiSelectPageProperty(multi_select=options)
        
        # 验证对象属性
        self.assertEqual(multi_select_prop.type, PropertyType.MULTI_SELECT)
        self.assertEqual(len(multi_select_prop.multi_select), 2)
        self.assertEqual(multi_select_prop.multi_select[0].name, "Engineering")
        self.assertEqual(multi_select_prop.multi_select[1].name, "Marketing")
        
        # 测试序列化（响应格式）
        serialized_data = multi_select_prop.to_dict()
        self.assertEqual(serialized_data["type"], "multi_select")
        self.assertEqual(len(serialized_data["multi_select"]), 2)
        self.assertEqual(serialized_data["multi_select"][0]["name"], "Engineering")
        self.assertEqual(serialized_data["multi_select"][1]["name"], "Marketing")
        
        # 测试请求格式序列化
        request_data = multi_select_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(len(request_data["multi_select"]), 2)
        self.assertEqual(request_data["multi_select"][0]["name"], "Engineering")
        self.assertEqual(request_data["multi_select"][1]["name"], "Marketing")
        self.assertNotIn("id", request_data["multi_select"][0])
        self.assertNotIn("color", request_data["multi_select"][0])
        self.assertNotIn("id", request_data["multi_select"][1])
        self.assertNotIn("color", request_data["multi_select"][1])
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#multi-select)
        get_example_data = {
            "Departments": {
                "id": "c%5EYh",
                "type": "multi_select",
                "multi_select": [
                    {
                        "id": "38603c02-4b5d-4075-93be-0eee79c1cf5f",
                        "name": "Engineering",
                        "color": "blue"
                    },
                    {
                        "id": "9211665a-ef31-4dfa-92b6-749c4203ad1a",
                        "name": "Marketing",
                        "color": "purple"
                    }
                ]
            }
        }
        
        # 从字典创建对象
        multi_select_prop = MultiSelectPageProperty.from_dict(get_example_data["Departments"])
        
        # 验证对象属性
        self.assertEqual(multi_select_prop.id, "c%5EYh")
        self.assertEqual(multi_select_prop.type, PropertyType.MULTI_SELECT)
        self.assertEqual(len(multi_select_prop.multi_select), 2)
        self.assertEqual(multi_select_prop.multi_select[0].id, "38603c02-4b5d-4075-93be-0eee79c1cf5f")
        self.assertEqual(multi_select_prop.multi_select[0].name, "Engineering")
        self.assertEqual(multi_select_prop.multi_select[0].color, "blue")
        self.assertEqual(multi_select_prop.multi_select[1].id, "9211665a-ef31-4dfa-92b6-749c4203ad1a")
        self.assertEqual(multi_select_prop.multi_select[1].name, "Marketing")
        self.assertEqual(multi_select_prop.multi_select[1].color, "purple")
        
        # 测试序列化（响应格式）
        serialized_data = multi_select_prop.to_dict()
        self.assertEqual(serialized_data["id"], "c%5EYh")
        self.assertEqual(serialized_data["type"], "multi_select")
        self.assertEqual(len(serialized_data["multi_select"]), 2)
        self.assertEqual(serialized_data["multi_select"][0]["id"], "38603c02-4b5d-4075-93be-0eee79c1cf5f")
        self.assertEqual(serialized_data["multi_select"][0]["name"], "Engineering")
        self.assertEqual(serialized_data["multi_select"][0]["color"], "blue")
        self.assertEqual(serialized_data["multi_select"][1]["id"], "9211665a-ef31-4dfa-92b6-749c4203ad1a")
        self.assertEqual(serialized_data["multi_select"][1]["name"], "Marketing")
        self.assertEqual(serialized_data["multi_select"][1]["color"], "purple")
        
        # 测试请求格式序列化
        request_data = multi_select_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(len(request_data["multi_select"]), 2)
        self.assertEqual(request_data["multi_select"][0]["name"], "Engineering")
        self.assertEqual(request_data["multi_select"][1]["name"], "Marketing")
        self.assertNotIn("id", request_data["multi_select"][0])
        self.assertNotIn("color", request_data["multi_select"][0])
        self.assertNotIn("id", request_data["multi_select"][1])
        self.assertNotIn("color", request_data["multi_select"][1])

    def test_date_page_property(self):
        """测试DatePageProperty类"""
        # 创建日期对象
        date_obj = DateObject(
            start="2023-02-07T10:00:00Z",
            end="2023-02-08T18:00:00Z",
            time_zone="America/New_York"
        )
        
        # 创建日期属性
        date_prop = DatePageProperty(
            id="date_id",
            date=date_obj
        )
        
        # 测试序列化
        data = date_prop.to_dict()
        self.assertEqual(data["id"], "date_id")
        self.assertEqual(data["type"], "date")
        self.assertIsNotNone(data["date"])
        self.assertEqual(data["date"]["start"], "2023-02-07T10:00:00Z")
        self.assertEqual(data["date"]["end"], "2023-02-08T18:00:00Z")
        self.assertEqual(data["date"]["time_zone"], "America/New_York")
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIsNotNone(request_data["date"])
        self.assertEqual(request_data["date"]["start"], "2023-02-07T10:00:00Z")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])
        
        # 测试反序列化
        new_prop = DatePageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "date_id")
        self.assertEqual(new_prop.type, PropertyType.DATE)
        self.assertIsNotNone(new_prop.date)
        self.assertEqual(new_prop.date.start, "2023-02-07T10:00:00Z")
        self.assertEqual(new_prop.date.end, "2023-02-08T18:00:00Z")
        self.assertEqual(new_prop.date.time_zone, "America/New_York")

    def test_date_page_property_serialization(self):
        """测试DatePageProperty的序列化和反序列化"""
        # 测试正常情况
        date_obj = DateObject(start="2023-02-07")
        original = DatePageProperty(id="test", date=date_obj)
        data = original.to_dict()
        restored = DatePageProperty.from_dict(data)
        self.assertEqual(original.date.start, restored.date.start)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["date"]["start"], "2023-02-07")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])
        
        # 测试None值
        original = DatePageProperty(id="test", date=None)
        data = original.to_dict()
        restored = DatePageProperty.from_dict(data)
        self.assertIsNone(restored.date)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["date"])

    def test_date_page_property_date_only(self):
        """测试仅包含日期（无时间）的情况"""
        date_obj = DateObject(start="2023-02-07")
        date_prop = DatePageProperty(id="date_id", date=date_obj)
        
        data = date_prop.to_dict()
        self.assertEqual(data["date"]["start"], "2023-02-07")
        self.assertIsNone(data["date"]["end"])
        self.assertIsNone(data["date"]["time_zone"])
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertEqual(request_data["date"]["start"], "2023-02-07")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])

    def test_date_page_property_with_timezone(self):
        """测试包含时区信息的日期页面属性"""
        date_obj = DateObject(
            start="2023-02-07T10:00:00Z",
            time_zone="America/New_York"
        )
        date_prop = DatePageProperty(id="date_id", date=date_obj)
        
        data = date_prop.to_dict()
        self.assertEqual(data["date"]["start"], "2023-02-07T10:00:00Z")
        self.assertEqual(data["date"]["time_zone"], "America/New_York")
        self.assertIsNone(data["date"]["end"])
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertEqual(request_data["date"]["start"], "2023-02-07T10:00:00Z")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])

    def test_date_page_property_with_date_range(self):
        """测试包含日期范围的日期页面属性"""
        date_obj = DateObject(
            start="2023-02-07",
            end="2023-02-08"
        )
        date_prop = DatePageProperty(id="date_id", date=date_obj)
        
        data = date_prop.to_dict()
        self.assertEqual(data["date"]["start"], "2023-02-07")
        self.assertEqual(data["date"]["end"], "2023-02-08")
        self.assertIsNone(data["date"]["time_zone"])
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertEqual(request_data["date"]["start"], "2023-02-07")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])

    def test_date_page_property_with_range_and_timezone(self):
        """测试包含日期范围和时区的复杂日期场景"""
        date_obj = DateObject(
            start="2023-02-07T10:00:00Z",
            end="2023-02-08T18:00:00Z",
            time_zone="America/New_York"
        )
        date_prop = DatePageProperty(id="date_id", date=date_obj)
        
        data = date_prop.to_dict()
        self.assertEqual(data["date"]["start"], "2023-02-07T10:00:00Z")
        self.assertEqual(data["date"]["end"], "2023-02-08T18:00:00Z")
        self.assertEqual(data["date"]["time_zone"], "America/New_York")
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertEqual(request_data["date"]["start"], "2023-02-07T10:00:00Z")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])

    def test_date_page_property_none_date(self):
        """测试日期为None的情况"""
        date_prop = DatePageProperty(id="date_id", date=None)
        
        data = date_prop.to_dict()
        self.assertIsNone(data["date"])
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertIsNone(request_data["date"])

    def test_date_page_property_api_post_example(self):
        """测试基于Notion API文档的POST请求示例"""
        # 示例: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#date)
        post_example_data = {
            "properties": {
                "Due date": {
                    "date": {
                        "start": "2023-02-23"
                    }
                }
            }
        }
        
        # 创建DatePageProperty对象
        date_obj = DateObject.for_request(start="2023-02-23")
        date_prop = DatePageProperty(date=date_obj)
        
        # 验证对象属性
        self.assertEqual(date_prop.type, PropertyType.DATE)
        self.assertEqual(date_prop.date.start, "2023-02-23")
        self.assertIsNone(date_prop.date.end)
        self.assertIsNone(date_prop.date.time_zone)
        
        # 测试序列化（响应格式）
        serialized_data = date_prop.to_dict()
        self.assertEqual(serialized_data["type"], "date")
        self.assertEqual(serialized_data["date"]["start"], "2023-02-23")
        self.assertIsNone(serialized_data["date"]["end"])
        self.assertIsNone(serialized_data["date"]["time_zone"])
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["date"]["start"], "2023-02-23")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])

    def test_date_page_property_api_get_example(self):
        """测试基于Notion API文档的GET响应示例"""
        # 示例: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#date)
        get_example_data = {
            "Due date": {
                "id": "M%3BBw",
                "type": "date",
                "date": {
                    "start": "2023-02-07",
                    "end": None,
                    "time_zone": None
                }
            }
        }
        
        # 从字典创建对象
        date_prop = DatePageProperty.from_dict(get_example_data["Due date"])
        
        # 验证对象属性
        self.assertEqual(date_prop.id, "M%3BBw")
        self.assertEqual(date_prop.type, PropertyType.DATE)
        self.assertEqual(date_prop.date.start, "2023-02-07")
        self.assertIsNone(date_prop.date.end)
        self.assertIsNone(date_prop.date.time_zone)
        
        # 测试序列化（响应格式）
        serialized_data = date_prop.to_dict()
        self.assertEqual(serialized_data["id"], "M%3BBw")
        self.assertEqual(serialized_data["type"], "date")
        self.assertEqual(serialized_data["date"]["start"], "2023-02-07")
        self.assertIsNone(serialized_data["date"]["end"])
        self.assertIsNone(serialized_data["date"]["time_zone"])
        
        # 测试请求格式序列化
        request_data = date_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["date"]["start"], "2023-02-07")
        self.assertNotIn("end", request_data["date"])
        self.assertNotIn("time_zone", request_data["date"])

    def test_date_page_property_api_examples(self):
        """测试基于Notion API文档的日期页面属性示例"""
        # 测试POST请求示例
        self.test_date_page_property_api_post_example()
        
        # 测试GET响应示例
        self.test_date_page_property_api_get_example()

    def test_people_page_property(self):
        """测试PeoplePageProperty类"""
        # 创建用户对象
        user1 = User(id="user1_id", name="User One")
        user2 = User(id="user2_id", name="User Two")
        
        # 创建人员属性
        people_prop = PeoplePageProperty(
            id="people_id",
            people=[user1, user2]
        )
        
        # 测试序列化
        data = people_prop.to_dict()
        self.assertEqual(data["id"], "people_id")
        self.assertEqual(data["type"], "people")
        self.assertIsInstance(data["people"], list)
        self.assertEqual(len(data["people"]), 2)
        self.assertEqual(data["people"][0]["id"], "user1_id")
        self.assertEqual(data["people"][1]["id"], "user2_id")
        
        # 测试请求格式序列化
        request_data = people_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIsInstance(request_data["people"], list)
        self.assertEqual(len(request_data["people"]), 2)
        self.assertEqual(request_data["people"][0]["id"], "user1_id")
        self.assertEqual(request_data["people"][1]["id"], "user2_id")
        
        # 测试反序列化
        new_prop = PeoplePageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "people_id")
        self.assertEqual(new_prop.type, PropertyType.PEOPLE)
        self.assertIsInstance(new_prop.people, list)
        self.assertEqual(len(new_prop.people), 2)
        self.assertEqual(new_prop.people[0].id, "user1_id")
        self.assertEqual(new_prop.people[1].id, "user2_id")

    def test_people_page_property_serialization(self):
        """测试PeoplePageProperty的序列化和反序列化"""
        # 测试正常情况
        users = [User(id="1", name="User 1"), User(id="2", name="User 2")]
        original = PeoplePageProperty(id="test", people=users)
        data = original.to_dict()
        restored = PeoplePageProperty.from_dict(data)
        self.assertEqual(len(original.people), len(restored.people))
        for i in range(len(original.people)):
            self.assertEqual(original.people[i].id, restored.people[i].id)
            self.assertEqual(original.people[i].name, restored.people[i].name)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(len(request_data["people"]), 2)
        self.assertEqual(request_data["people"][0]["id"], "1")
        self.assertEqual(request_data["people"][1]["id"], "2")
        
        # 测试空列表
        original = PeoplePageProperty(id="test", people=[])
        data = original.to_dict()
        restored = PeoplePageProperty.from_dict(data)
        self.assertEqual(len(restored.people), 0)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(len(request_data["people"]), 0)

    def test_people_page_property_api_examples(self):
        """测试基于Notion API文档的People页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#people)
        post_example_data = {
            "properties": {
                "Assignees": {
                    "people": [
                        {"id": "62e40b6e-3f05-494f-9220-d68a19947f23"}
                    ]
                }
            }
        }
        
        # 创建PeoplePageProperty对象
        user = User(id="62e40b6e-3f05-494f-9220-d68a19947f23")
        people_prop = PeoplePageProperty(people=[user])
        
        # 验证对象属性
        self.assertEqual(people_prop.type, PropertyType.PEOPLE)
        self.assertEqual(len(people_prop.people), 1)
        self.assertEqual(people_prop.people[0].id, "62e40b6e-3f05-494f-9220-d68a19947f23")
        
        # 测试序列化（响应格式）
        serialized_data = people_prop.to_dict()
        self.assertEqual(serialized_data["type"], "people")
        self.assertEqual(len(serialized_data["people"]), 1)
        self.assertEqual(serialized_data["people"][0]["id"], "62e40b6e-3f05-494f-9220-d68a19947f23")
        
        # 测试请求格式序列化
        request_data = people_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(len(request_data["people"]), 1)
        self.assertEqual(request_data["people"][0]["id"], "62e40b6e-3f05-494f-9220-d68a19947f23")
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#people)
        get_example_data = {
            "Assignees": {
                "id": "b%5C%5E~s",
                "type": "people",
                "people": [
                    {
                        "object": "user",
                        "id": "62e40b6e-3f05-494f-9220-d68a19947f23",
                        "name": "Mike",
                        "avatar_url": None,
                        "type": "person",
                        "person": {
                            "email": "mike@example.com"
                        }
                    }
                ]
            }
        }
        
        # 从字典创建对象
        people_prop = PeoplePageProperty.from_dict(get_example_data["Assignees"])
        
        # 验证对象属性
        self.assertEqual(people_prop.id, "b%5C%5E~s")
        self.assertEqual(people_prop.type, PropertyType.PEOPLE)
        self.assertEqual(len(people_prop.people), 1)
        self.assertEqual(people_prop.people[0].id, "62e40b6e-3f05-494f-9220-d68a19947f23")
        self.assertEqual(people_prop.people[0].name, "Mike")
        self.assertEqual(people_prop.people[0].type, "person")
        
        # 测试序列化（响应格式）
        serialized_data = people_prop.to_dict()
        self.assertEqual(serialized_data["id"], "b%5C%5E~s")
        self.assertEqual(serialized_data["type"], "people")
        self.assertEqual(len(serialized_data["people"]), 1)
        self.assertEqual(serialized_data["people"][0]["id"], "62e40b6e-3f05-494f-9220-d68a19947f23")
        self.assertEqual(serialized_data["people"][0]["name"], "Mike")
        self.assertEqual(serialized_data["people"][0]["type"], "person")
        
        # 测试请求格式序列化
        request_data = people_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(len(request_data["people"]), 1)
        self.assertEqual(request_data["people"][0]["id"], "62e40b6e-3f05-494f-9220-d68a19947f23")

    def test_files_page_property(self):
        """测试FilesPageProperty类"""
        # TODO: 实现FilesPageProperty测试

    def test_files_page_property_serialization(self):
        """测试FilesPageProperty的序列化和反序列化"""
        # TODO: 实现FilesPageProperty序列化测试

    def test_files_page_property_api_examples(self):
        """测试基于Notion API文档的Files页面属性示例"""
        # TODO: 实现FilesPageProperty API示例测试

    def test_checkbox_page_property(self):
        """测试CheckboxPageProperty类"""
        # 测试True值
        checkbox_prop = CheckboxPageProperty(id="checkbox_id", checkbox=True)
        data = checkbox_prop.to_dict()
        self.assertEqual(data["id"], "checkbox_id")
        self.assertEqual(data["type"], "checkbox")
        self.assertTrue(data["checkbox"])
        
        # 测试请求格式序列化
        request_data = checkbox_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertTrue(request_data["checkbox"])
        
        new_prop = CheckboxPageProperty.from_dict(data)
        self.assertTrue(new_prop.checkbox)
        
        # 测试False值
        checkbox_prop = CheckboxPageProperty(id="checkbox_id", checkbox=False)
        data = checkbox_prop.to_dict()
        self.assertFalse(data["checkbox"])
        
        # 测试请求格式序列化
        request_data = checkbox_prop.to_request_dict()
        self.assertFalse(request_data["checkbox"])
        
        new_prop = CheckboxPageProperty.from_dict(data)
        self.assertFalse(new_prop.checkbox)

    def test_checkbox_page_property_serialization(self):
        """测试CheckboxPageProperty的序列化和反序列化"""
        # 测试True值
        original = CheckboxPageProperty(id="test", checkbox=True)
        data = original.to_dict()
        restored = CheckboxPageProperty.from_dict(data)
        self.assertTrue(restored.checkbox)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertTrue(request_data["checkbox"])
        
        # 测试False值
        original = CheckboxPageProperty(id="test", checkbox=False)
        data = original.to_dict()
        restored = CheckboxPageProperty.from_dict(data)
        self.assertFalse(restored.checkbox)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertFalse(request_data["checkbox"])

    def test_checkbox_page_property_api_examples(self):
        """测试基于Notion API文档的Checkbox页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#checkbox)
        post_example_data = {
            "properties": {
                "Task completed": {
                    "checkbox": True
                }
            }
        }
        
        # 创建CheckboxPageProperty对象
        checkbox_prop = CheckboxPageProperty(checkbox=True)
        
        # 验证对象属性
        self.assertEqual(checkbox_prop.type, PropertyType.CHECKBOX)
        self.assertTrue(checkbox_prop.checkbox)
        
        # 测试序列化（响应格式）
        serialized_data = checkbox_prop.to_dict()
        self.assertEqual(serialized_data["type"], "checkbox")
        self.assertTrue(serialized_data["checkbox"])
        
        # 测试请求格式序列化
        request_data = checkbox_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertTrue(request_data["checkbox"])
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#checkbox)
        get_example_data = {
            "Task completed": {
                "id": "ZI%40W",
                "type": "checkbox",
                "checkbox": True
            }
        }
        
        # 从字典创建对象
        checkbox_prop = CheckboxPageProperty.from_dict(get_example_data["Task completed"])
        
        # 验证对象属性
        self.assertEqual(checkbox_prop.id, "ZI%40W")
        self.assertEqual(checkbox_prop.type, PropertyType.CHECKBOX)
        self.assertTrue(checkbox_prop.checkbox)
        
        # 测试序列化（响应格式）
        serialized_data = checkbox_prop.to_dict()
        self.assertEqual(serialized_data["id"], "ZI%40W")
        self.assertEqual(serialized_data["type"], "checkbox")
        self.assertTrue(serialized_data["checkbox"])
        
        # 测试请求格式序列化
        request_data = checkbox_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertTrue(request_data["checkbox"])

    def test_url_page_property(self):
        """测试URLPageProperty类"""
        # 测试正常URL
        url_prop = URLPageProperty(id="url_id", url="https://example.com")
        data = url_prop.to_dict()
        self.assertEqual(data["id"], "url_id")
        self.assertEqual(data["type"], "url")
        self.assertEqual(data["url"], "https://example.com")
        
        # 测试请求格式序列化
        request_data = url_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["url"], "https://example.com")
        
        new_prop = URLPageProperty.from_dict(data)
        self.assertEqual(new_prop.url, "https://example.com")
        
        # 测试None值
        url_prop = URLPageProperty(id="url_id", url=None)
        data = url_prop.to_dict()
        self.assertIsNone(data["url"])
        
        # 测试请求格式序列化
        request_data = url_prop.to_request_dict()
        self.assertIsNone(request_data["url"])
        
        new_prop = URLPageProperty.from_dict(data)
        self.assertIsNone(new_prop.url)

    def test_url_page_property_serialization(self):
        """测试URLPageProperty的序列化和反序列化"""
        # 测试正常情况
        original = URLPageProperty(id="test", url="https://example.com")
        data = original.to_dict()
        restored = URLPageProperty.from_dict(data)
        self.assertEqual(original.url, restored.url)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["url"], "https://example.com")
        
        # 测试None值
        original = URLPageProperty(id="test", url=None)
        data = original.to_dict()
        restored = URLPageProperty.from_dict(data)
        self.assertIsNone(restored.url)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["url"])

    def test_url_page_property_api_examples(self):
        """测试基于Notion API文档的URL页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#url)
        post_example_data = {
            "properties": {
                "Link": {
                    "url": "https://example.com"
                }
            }
        }
        
        # 创建URLPageProperty对象
        url_prop = URLPageProperty(url="https://example.com")
        
        # 验证对象属性
        self.assertEqual(url_prop.type, PropertyType.URL)
        self.assertEqual(url_prop.url, "https://example.com")
        
        # 测试序列化（响应格式）
        serialized_data = url_prop.to_dict()
        self.assertEqual(serialized_data["type"], "url")
        self.assertEqual(serialized_data["url"], "https://example.com")
        
        # 测试请求格式序列化
        request_data = url_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["url"], "https://example.com")
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#url)
        get_example_data = {
            "Link": {
                "id": "a%5C%5Ee@",
                "type": "url",
                "url": "https://example.com"
            }
        }
        
        # 从字典创建对象
        url_prop = URLPageProperty.from_dict(get_example_data["Link"])
        
        # 验证对象属性
        self.assertEqual(url_prop.id, "a%5C%5Ee@")
        self.assertEqual(url_prop.type, PropertyType.URL)
        self.assertEqual(url_prop.url, "https://example.com")
        
        # 测试序列化（响应格式）
        serialized_data = url_prop.to_dict()
        self.assertEqual(serialized_data["id"], "a%5C%5Ee@")
        self.assertEqual(serialized_data["type"], "url")
        self.assertEqual(serialized_data["url"], "https://example.com")
        
        # 测试请求格式序列化
        request_data = url_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["url"], "https://example.com")

    def test_email_page_property(self):
        """测试EmailPageProperty类"""
        # 测试正常邮箱
        email_prop = EmailPageProperty(id="email_id", email="someone@example.com")
        data = email_prop.to_dict()
        self.assertEqual(data["id"], "email_id")
        self.assertEqual(data["type"], "email")
        self.assertEqual(data["email"], "someone@example.com")
        
        # 测试请求格式序列化
        request_data = email_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["email"], "someone@example.com")
        
        new_prop = EmailPageProperty.from_dict(data)
        self.assertEqual(new_prop.email, "someone@example.com")
        
        # 测试None值
        email_prop = EmailPageProperty(id="email_id", email=None)
        data = email_prop.to_dict()
        self.assertIsNone(data["email"])
        
        # 测试请求格式序列化
        request_data = email_prop.to_request_dict()
        self.assertIsNone(request_data["email"])
        
        new_prop = EmailPageProperty.from_dict(data)
        self.assertIsNone(new_prop.email)

    def test_email_page_property_serialization(self):
        """测试EmailPageProperty的序列化和反序列化"""
        # 测试正常情况
        original = EmailPageProperty(id="test", email="someone@example.com")
        data = original.to_dict()
        restored = EmailPageProperty.from_dict(data)
        self.assertEqual(original.email, restored.email)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["email"], "someone@example.com")
        
        # 测试None值
        original = EmailPageProperty(id="test", email=None)
        data = original.to_dict()
        restored = EmailPageProperty.from_dict(data)
        self.assertIsNone(restored.email)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["email"])

    def test_email_page_property_api_examples(self):
        """测试基于Notion API文档的Email页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#email)
        post_example_data = {
            "properties": {
                "Email": {
                    "email": "someone@example.com"
                }
            }
        }
        
        # 创建EmailPageProperty对象
        email_prop = EmailPageProperty(email="someone@example.com")
        
        # 验证对象属性
        self.assertEqual(email_prop.type, PropertyType.EMAIL)
        self.assertEqual(email_prop.email, "someone@example.com")
        
        # 测试序列化（响应格式）
        serialized_data = email_prop.to_dict()
        self.assertEqual(serialized_data["type"], "email")
        self.assertEqual(serialized_data["email"], "someone@example.com")
        
        # 测试请求格式序列化
        request_data = email_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["email"], "someone@example.com")
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#email)
        get_example_data = {
            "Email": {
                "id": "y%5C%5E_",
                "type": "email",
                "email": "someone@example.com"
            }
        }
        
        # 从字典创建对象
        email_prop = EmailPageProperty.from_dict(get_example_data["Email"])
        
        # 验证对象属性
        self.assertEqual(email_prop.id, "y%5C%5E_")
        self.assertEqual(email_prop.type, PropertyType.EMAIL)
        self.assertEqual(email_prop.email, "someone@example.com")
        
        # 测试序列化（响应格式）
        serialized_data = email_prop.to_dict()
        self.assertEqual(serialized_data["id"], "y%5C%5E_")
        self.assertEqual(serialized_data["type"], "email")
        self.assertEqual(serialized_data["email"], "someone@example.com")
        
        # 测试请求格式序列化
        request_data = email_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["email"], "someone@example.com")

    def test_phone_number_page_property(self):
        """测试PhoneNumberPageProperty类"""
        # 测试正常电话号码
        phone_prop = PhoneNumberPageProperty(id="phone_id", phone_number="+1-234-567-8900")
        data = phone_prop.to_dict()
        self.assertEqual(data["id"], "phone_id")
        self.assertEqual(data["type"], "phone_number")
        self.assertEqual(data["phone_number"], "+1-234-567-8900")
        
        # 测试请求格式序列化
        request_data = phone_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["phone_number"], "+1-234-567-8900")
        
        new_prop = PhoneNumberPageProperty.from_dict(data)
        self.assertEqual(new_prop.phone_number, "+1-234-567-8900")
        
        # 测试None值
        phone_prop = PhoneNumberPageProperty(id="phone_id", phone_number=None)
        data = phone_prop.to_dict()
        self.assertIsNone(data["phone_number"])
        
        # 测试请求格式序列化
        request_data = phone_prop.to_request_dict()
        self.assertIsNone(request_data["phone_number"])
        
        new_prop = PhoneNumberPageProperty.from_dict(data)
        self.assertIsNone(new_prop.phone_number)

    def test_phone_number_page_property_serialization(self):
        """测试PhoneNumberPageProperty的序列化和反序列化"""
        # 测试正常情况
        original = PhoneNumberPageProperty(id="test", phone_number="+1-234-567-8900")
        data = original.to_dict()
        restored = PhoneNumberPageProperty.from_dict(data)
        self.assertEqual(original.phone_number, restored.phone_number)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["phone_number"], "+1-234-567-8900")
        
        # 测试None值
        original = PhoneNumberPageProperty(id="test", phone_number=None)
        data = original.to_dict()
        restored = PhoneNumberPageProperty.from_dict(data)
        self.assertIsNone(restored.phone_number)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["phone_number"])

    def test_phone_number_page_property_api_examples(self):
        """测试基于Notion API文档的Phone Number页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#phone-number)
        post_example_data = {
            "properties": {
                "Phone Number": {
                    "phone_number": "+1-234-567-8900"
                }
            }
        }
        
        # 创建PhoneNumberPageProperty对象
        phone_prop = PhoneNumberPageProperty(phone_number="+1-234-567-8900")
        
        # 验证对象属性
        self.assertEqual(phone_prop.type, PropertyType.PHONE_NUMBER)
        self.assertEqual(phone_prop.phone_number, "+1-234-567-8900")
        
        # 测试序列化（响应格式）
        serialized_data = phone_prop.to_dict()
        self.assertEqual(serialized_data["type"], "phone_number")
        self.assertEqual(serialized_data["phone_number"], "+1-234-567-8900")
        
        # 测试请求格式序列化
        request_data = phone_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["phone_number"], "+1-234-567-8900")
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#phone-number)
        get_example_data = {
            "Phone Number": {
                "id": "d~xG",
                "type": "phone_number",
                "phone_number": "+1-234-567-8900"
            }
        }
        
        # 从字典创建对象
        phone_prop = PhoneNumberPageProperty.from_dict(get_example_data["Phone Number"])
        
        # 验证对象属性
        self.assertEqual(phone_prop.id, "d~xG")
        self.assertEqual(phone_prop.type, PropertyType.PHONE_NUMBER)
        self.assertEqual(phone_prop.phone_number, "+1-234-567-8900")
        
        # 测试序列化（响应格式）
        serialized_data = phone_prop.to_dict()
        self.assertEqual(serialized_data["id"], "d~xG")
        self.assertEqual(serialized_data["type"], "phone_number")
        self.assertEqual(serialized_data["phone_number"], "+1-234-567-8900")
        
        # 测试请求格式序列化
        request_data = phone_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["phone_number"], "+1-234-567-8900")

    def test_formula_page_property(self):
        """测试FormulaPageProperty类"""
        # 创建公式对象
        formula_obj = FormulaObject(type="number", number=42)
        
        # 创建公式属性
        formula_prop = FormulaPageProperty(
            id="formula_id",
            formula=formula_obj
        )
        
        # 测试序列化
        data = formula_prop.to_dict()
        self.assertEqual(data["id"], "formula_id")
        self.assertEqual(data["type"], "formula")
        self.assertIsNotNone(data["formula"])
        self.assertEqual(data["formula"]["type"], "number")
        self.assertEqual(data["formula"]["number"], 42)
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            formula_prop.to_request_dict()
        
        # 测试反序列化
        new_prop = FormulaPageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "formula_id")
        self.assertEqual(new_prop.type, PropertyType.FORMULA)
        self.assertIsNotNone(new_prop.formula)
        self.assertEqual(new_prop.formula.type, "number")
        self.assertEqual(new_prop.formula.number, 42)

    def test_formula_page_property_api_examples(self):
        """测试基于Notion API文档的Formula页面属性示例"""
        # 示例: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#formula)
        get_example_data = {
            "Days until launch": {
                "id": "CSoE",
                "type": "formula",
                "formula": {
                    "type": "number",
                    "number": 56
                }
            }
        }
        
        # 从字典创建对象
        formula_prop = FormulaPageProperty.from_dict(get_example_data["Days until launch"])
        
        # 验证对象属性
        self.assertEqual(formula_prop.id, "CSoE")
        self.assertEqual(formula_prop.type, PropertyType.FORMULA)
        self.assertIsNotNone(formula_prop.formula)
        self.assertEqual(formula_prop.formula.type, "number")
        self.assertEqual(formula_prop.formula.number, 56)
        
        # 测试序列化（响应格式）
        serialized_data = formula_prop.to_dict()
        self.assertEqual(serialized_data["id"], "CSoE")
        self.assertEqual(serialized_data["type"], "formula")
        self.assertEqual(serialized_data["formula"]["type"], "number")
        self.assertEqual(serialized_data["formula"]["number"], 56)
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            formula_prop.to_request_dict()

    def test_created_by_page_property_api_examples(self):
        """测试基于Notion API文档的Created By页面属性示例"""
        # 示例: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#created-by)
        get_example_data = {
            "Created by": {
                "id": "CSoE",
                "type": "created_by",
                "created_by": {
                    "object": "user",
                    "id": "c2f20311-9e54-4d11-8c79-7398424ae41e"
                }
            }
        }
        
        # 从字典创建对象
        created_by_prop = CreatedByPageProperty.from_dict(get_example_data["Created by"])
        
        # 验证对象属性
        self.assertEqual(created_by_prop.id, "CSoE")
        self.assertEqual(created_by_prop.type, PropertyType.CREATED_BY)
        self.assertIsNotNone(created_by_prop.created_by)
        self.assertEqual(created_by_prop.created_by.object, "user")
        self.assertEqual(created_by_prop.created_by.id, "c2f20311-9e54-4d11-8c79-7398424ae41e")
        
        # 测试序列化（响应格式）
        serialized_data = created_by_prop.to_dict()
        self.assertEqual(serialized_data["id"], "CSoE")
        self.assertEqual(serialized_data["type"], "created_by")
        self.assertEqual(serialized_data["created_by"]["object"], "user")
        self.assertEqual(serialized_data["created_by"]["id"], "c2f20311-9e54-4d11-8c79-7398424ae41e")
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            created_by_prop.to_request_dict()

    def test_created_time_page_property(self):
        """测试CreatedTimePageProperty类"""
        # 创建创建时间属性
        created_time_prop = CreatedTimePageProperty(
            id="created_time_id",
            created_time="2022-10-24T22:54:00.000Z"
        )
        
        # 测试序列化
        data = created_time_prop.to_dict()
        self.assertEqual(data["id"], "created_time_id")
        self.assertEqual(data["type"], "created_time")
        self.assertEqual(data["created_time"], "2022-10-24T22:54:00.000Z")
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            created_time_prop.to_request_dict()
        
        # 测试反序列化
        new_prop = CreatedTimePageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "created_time_id")
        self.assertEqual(new_prop.type, PropertyType.CREATED_TIME)
        self.assertEqual(new_prop.created_time, "2022-10-24T22:54:00.000Z")

    def test_created_time_page_property_serialization(self):
        """测试CreatedTimePageProperty的序列化和反序列化"""
        # 测试正常情况
        original = CreatedTimePageProperty(id="test", created_time="2022-10-24T22:54:00.000Z")
        data = original.to_dict()
        restored = CreatedTimePageProperty.from_dict(data)
        self.assertEqual(original.created_time, restored.created_time)
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            original.to_request_dict()

    def test_created_time_page_property_api_examples(self):
        """测试基于Notion API文档的Created Time页面属性示例"""
        # 示例: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#created-time)
        get_example_data = {
            "Created time": {
                "id": "eB_%7D",
                "type": "created_time",
                "created_time": "2022-10-24T22:54:00.000Z"
            }
        }
        
        # 从字典创建对象
        created_time_prop = CreatedTimePageProperty.from_dict(get_example_data["Created time"])
        
        # 验证对象属性
        self.assertEqual(created_time_prop.id, "eB_%7D")
        self.assertEqual(created_time_prop.type, PropertyType.CREATED_TIME)
        self.assertEqual(created_time_prop.created_time, "2022-10-24T22:54:00.000Z")
        
        # 测试序列化（响应格式）
        serialized_data = created_time_prop.to_dict()
        self.assertEqual(serialized_data["id"], "eB_%7D")
        self.assertEqual(serialized_data["type"], "created_time")
        self.assertEqual(serialized_data["created_time"], "2022-10-24T22:54:00.000Z")
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            created_time_prop.to_request_dict()

    def test_created_time_page_property_date_only(self):
        """测试仅包含日期的CreatedTimePageProperty"""
        # 测试简化日期格式
        created_time_prop = CreatedTimePageProperty(
            id="created_time_id",
            created_time="2022-10-24"  # 简化格式
        )
        
        # 测试序列化
        data = created_time_prop.to_dict()
        self.assertEqual(data["created_time"], "2022-10-24")
        
        # 测试反序列化
        new_prop = CreatedTimePageProperty.from_dict(data)
        self.assertEqual(new_prop.created_time, "2022-10-24")

    def test_iso8601_date_time_normalization(self):
        """测试ISO8601DateTime类的日期规范化功能"""
        # 测试标准日期格式
        self.assertEqual(ISO8601DateTime.to_iso_format("2022-10-24"), "2022-10-24")
        
        # 测试简化日期格式的规范化
        self.assertEqual(ISO8601DateTime.to_iso_format("2022-1-1"), "2022-01-01")
        self.assertEqual(ISO8601DateTime.to_iso_format("2022-12-3"), "2022-12-03")
        self.assertEqual(ISO8601DateTime.to_iso_format("2022-2-12"), "2022-02-12")
        
        # 测试完整时间格式
        self.assertEqual(ISO8601DateTime.to_iso_format("2022-10-24T22:54:00.000Z"), "2022-10-24T22:54:00.000Z")
        
        # 测试无效输入
        self.assertEqual(ISO8601DateTime.to_iso_format(""), "")
        self.assertEqual(ISO8601DateTime.to_iso_format(None), None)

    def test_created_time_with_simplified_date(self):
        """测试使用简化日期格式的CreatedTimePageProperty"""
        # 测试使用简化日期格式创建对象
        created_time_prop = CreatedTimePageProperty(
            id="test_id",
            created_time="2022-1-1"  # 简化格式
        )
        
        # 验证是否被规范化
        self.assertEqual(created_time_prop.created_time, "2022-01-01")
        
        # 测试序列化
        data = created_time_prop.to_dict()
        self.assertEqual(data["created_time"], "2022-01-01")

    def test_last_edited_time_with_simplified_date(self):
        """测试使用简化日期格式的LastEditedTimePageProperty"""
        # 测试使用简化日期格式创建对象
        last_edited_time_prop = LastEditedTimePageProperty(
            id="test_id",
            last_edited_time="2022-12-3"  # 简化格式
        )
        
        # 验证是否被规范化
        self.assertEqual(last_edited_time_prop.last_edited_time, "2022-12-03")
        
        # 测试序列化
        data = last_edited_time_prop.to_dict()
        self.assertEqual(data["last_edited_time"], "2022-12-03")

    def test_last_edited_time_page_property(self):
        """测试LastEditedTimePageProperty类"""
        # 创建最后编辑时间属性
        last_edited_time_prop = LastEditedTimePageProperty(
            id="last_edited_time_id",
            last_edited_time="2022-10-24T22:54:00.000Z"
        )
        
        # 测试序列化
        data = last_edited_time_prop.to_dict()
        self.assertEqual(data["id"], "last_edited_time_id")
        self.assertEqual(data["type"], "last_edited_time")
        self.assertEqual(data["last_edited_time"], "2022-10-24T22:54:00.000Z")
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            last_edited_time_prop.to_request_dict()
        
        # 测试反序列化
        new_prop = LastEditedTimePageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "last_edited_time_id")
        self.assertEqual(new_prop.type, PropertyType.LAST_EDITED_TIME)
        self.assertEqual(new_prop.last_edited_time, "2022-10-24T22:54:00.000Z")

    def test_last_edited_time_page_property_serialization(self):
        """测试LastEditedTimePageProperty的序列化和反序列化"""
        # 测试正常情况
        original = LastEditedTimePageProperty(id="test", last_edited_time="2022-10-24T22:54:00.000Z")
        data = original.to_dict()
        restored = LastEditedTimePageProperty.from_dict(data)
        self.assertEqual(original.last_edited_time, restored.last_edited_time)
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            original.to_request_dict()

    def test_last_edited_time_page_property_api_examples(self):
        """测试基于Notion API文档的LastEditedTime页面属性示例"""
        # 示例: GET响应示例 (来自 Notion API 文档)
        get_example_data = {
            "Last edited time": {
                "id": "eB_%7D",
                "type": "last_edited_time",
                "last_edited_time": "2022-10-24T22:54:00.000Z"
            }
        }
        
        # 从字典创建对象
        last_edited_time_prop = LastEditedTimePageProperty.from_dict(get_example_data["Last edited time"])
        
        # 验证对象属性
        self.assertEqual(last_edited_time_prop.id, "eB_%7D")
        self.assertEqual(last_edited_time_prop.type, PropertyType.LAST_EDITED_TIME)
        self.assertEqual(last_edited_time_prop.last_edited_time, "2022-10-24T22:54:00.000Z")
        
        # 测试序列化（响应格式）
        serialized_data = last_edited_time_prop.to_dict()
        self.assertEqual(serialized_data["id"], "eB_%7D")
        self.assertEqual(serialized_data["type"], "last_edited_time")
        self.assertEqual(serialized_data["last_edited_time"], "2022-10-24T22:54:00.000Z")
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            last_edited_time_prop.to_request_dict()

    def test_last_edited_time_page_property_date_only(self):
        """测试仅包含日期的LastEditedTimePageProperty"""
        # 测试简化日期格式
        last_edited_time_prop = LastEditedTimePageProperty(
            id="last_edited_time_id",
            last_edited_time="2022-10-24"  # 简化格式
        )
        
        # 测试序列化
        data = last_edited_time_prop.to_dict()
        self.assertEqual(data["last_edited_time"], "2022-10-24")
        
        # 测试反序列化
        new_prop = LastEditedTimePageProperty.from_dict(data)
        self.assertEqual(new_prop.last_edited_time, "2022-10-24")

    def test_status_page_property(self):
        """测试StatusPageProperty类"""
        # 创建状态对象
        status_obj = StatusObject(
            id="12345678-1234-1234-1234-123456789012",
            name="In progress",
            color="blue"
        )
        
        # 创建状态属性
        status_prop = StatusPageProperty(
            id="status_id",
            status=status_obj
        )
        
        # 测试序列化
        data = status_prop.to_dict()
        self.assertEqual(data["id"], "status_id")
        self.assertEqual(data["type"], "status")
        self.assertIsNotNone(data["status"])
        self.assertEqual(data["status"]["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(data["status"]["name"], "In progress")
        self.assertEqual(data["status"]["color"], "blue")
        
        # 测试请求格式序列化
        request_data = status_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertIsNotNone(request_data["status"])
        self.assertEqual(request_data["status"]["name"], "In progress")
        self.assertNotIn("id", request_data["status"])
        self.assertNotIn("color", request_data["status"])
        
        # 测试反序列化
        new_prop = StatusPageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "status_id")
        self.assertEqual(new_prop.type, PropertyType.STATUS)
        self.assertIsNotNone(new_prop.status)

        self.assertEqual(new_prop.status.id, "12345678-1234-1234-1234-123456789012")
        self.assertEqual(new_prop.status.name, "In progress")
        self.assertEqual(new_prop.status.color, "blue")

    def test_status_page_property_serialization(self):
        """测试StatusPageProperty的序列化和反序列化"""
        # 测试正常情况
        status_obj = StatusObject(id="1", name="Done", color="green")
        original = StatusPageProperty(id="test", status=status_obj)
        data = original.to_dict()
        restored = StatusPageProperty.from_dict(data)
        self.assertEqual(original.status.id, restored.status.id)
        self.assertEqual(original.status.name, restored.status.name)
        self.assertEqual(original.status.color, restored.status.color)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertEqual(request_data["status"]["name"], "Done")
        self.assertNotIn("id", request_data["status"])
        self.assertNotIn("color", request_data["status"])
        
        # 测试None值
        original = StatusPageProperty(id="test", status=None)
        data = original.to_dict()
        restored = StatusPageProperty.from_dict(data)
        self.assertIsNone(restored.status)
        
        # 测试请求格式序列化
        request_data = original.to_request_dict()
        self.assertIsNone(request_data["status"])

    def test_status_page_property_api_examples(self):
        """测试基于Notion API文档的Status页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#status)
        post_example_data = {
            "properties": {
                "Status": {
                    "status": {
                        "name": "In progress"
                    }
                }
            }
        }
        
        # 创建StatusPageProperty对象 (使用name创建)
        status_obj = StatusObject.for_request(name="In progress")
        status_prop = StatusPageProperty(status=status_obj)
        
        # 验证对象属性
        self.assertEqual(status_prop.type, PropertyType.STATUS)
        self.assertEqual(status_prop.status.name, "In progress")
        
        # 测试序列化（响应格式）
        serialized_data = status_prop.to_dict()
        self.assertEqual(serialized_data["type"], "status")
        self.assertEqual(serialized_data["status"]["name"], "In progress")
        
        # 测试请求格式序列化
        request_data = status_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["status"]["name"], "In progress")
        self.assertNotIn("id", request_data["status"])
        self.assertNotIn("color", request_data["status"])
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#status)
        get_example_data = {
            "Status": {
                "id": "f%5C%5C%3Ap",
                "type": "status",
                "status": {
                    "id": "12345678-1234-1234-1234-123456789012",
                    "name": "In progress",
                    "color": "blue"
                }
            }
        }
        
        # 从字典创建对象
        status_prop = StatusPageProperty.from_dict(get_example_data["Status"])
        
        # 验证对象属性
        self.assertEqual(status_prop.id, "f%5C%5C%3Ap")
        self.assertEqual(status_prop.type, PropertyType.STATUS)
        self.assertIsNotNone(status_prop.status)
        self.assertEqual(status_prop.status.id, "12345678-1234-1234-1234-123456789012")
        self.assertEqual(status_prop.status.name, "In progress")
        self.assertEqual(status_prop.status.color, "blue")
        
        # 测试序列化（响应格式）
        serialized_data = status_prop.to_dict()
        self.assertEqual(serialized_data["id"], "f%5C%5C%3Ap")
        self.assertEqual(serialized_data["type"], "status")
        self.assertEqual(serialized_data["status"]["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(serialized_data["status"]["name"], "In progress")
        self.assertEqual(serialized_data["status"]["color"], "blue")
        
        # 测试请求格式序列化
        request_data = status_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["status"]["name"], "In progress")
        self.assertNotIn("id", request_data["status"])
        self.assertNotIn("color", request_data["status"])

    def test_unique_id_page_property_api_examples(self):
        """测试基于Notion API文档的Unique ID页面属性示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#unique-id)
        post_example_data = {
            "properties": {
                "Task ID": {
                    "unique_id": {
                        "prefix": "TASK"
                    }
                }
            }
        }
        
        # 创建UniqueIdPageProperty对象
        unique_id_obj = UniqueIdObject.for_request(prefix="TASK")
        unique_id_prop = UniqueIdPageProperty(unique_id=unique_id_obj)
        
        # 验证对象属性
        self.assertEqual(unique_id_prop.type, PropertyType.UNIQUE_ID)
        self.assertEqual(unique_id_prop.unique_id.prefix, "TASK")
        
        # 测试序列化（响应格式）
        serialized_data = unique_id_prop.to_dict()
        self.assertEqual(serialized_data["type"], "unique_id")
        self.assertEqual(serialized_data["unique_id"]["prefix"], "TASK")
        
        # 测试请求格式序列化
        request_data = unique_id_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["unique_id"]["prefix"], "TASK")
        # number字段不应该出现在请求中，因为它是只读的
        self.assertNotIn("number", request_data["unique_id"])
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#unique-id)
        get_example_data = {
            "Task ID": {
                "id": "e%5C%5Ez_",
                "type": "unique_id",
                "unique_id": {
                    "prefix": "TASK",
                    "number": 123
                }
            }
        }
        
        # 从字典创建对象
        unique_id_prop = UniqueIdPageProperty.from_dict(get_example_data["Task ID"])
        
        # 验证对象属性
        self.assertEqual(unique_id_prop.id, "e%5C%5Ez_")
        self.assertEqual(unique_id_prop.type, PropertyType.UNIQUE_ID)
        self.assertIsNotNone(unique_id_prop.unique_id)
        self.assertEqual(unique_id_prop.unique_id.prefix, "TASK")
        self.assertEqual(unique_id_prop.unique_id.number, 123)
        
        # 测试序列化（响应格式）
        serialized_data = unique_id_prop.to_dict()
        self.assertEqual(serialized_data["id"], "e%5C%5Ez_")
        self.assertEqual(serialized_data["type"], "unique_id")
        self.assertEqual(serialized_data["unique_id"]["prefix"], "TASK")
        self.assertEqual(serialized_data["unique_id"]["number"], 123)
        
        # 测试请求格式序列化
        request_data = unique_id_prop.to_request_dict()
        self.assertNotIn("id", request_data)
        self.assertNotIn("type", request_data)
        self.assertEqual(request_data["unique_id"]["prefix"], "TASK")
        # number字段不应该出现在请求中，因为它是只读的
        self.assertNotIn("number", request_data["unique_id"])

    def test_verification_page_property(self):
        """测试VerificationPageProperty类"""
        # 创建验证属性
        verification_prop = VerificationPageProperty(
            id="verification_id",
            verification={"state": "verified"}
        )
        
        # 测试序列化
        data = verification_prop.to_dict()
        self.assertEqual(data["id"], "verification_id")
        self.assertEqual(data["type"], "verification")
        self.assertEqual(data["verification"]["state"], "verified")
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            verification_prop.to_request_dict()
        
        # 测试反序列化
        new_prop = VerificationPageProperty.from_dict(data)
        self.assertEqual(new_prop.id, "verification_id")
        self.assertEqual(new_prop.type, PropertyType.VERIFICATION)
        self.assertEqual(new_prop.verification["state"], "verified")

    def test_verification_page_property_serialization(self):
        """测试VerificationPageProperty的序列化和反序列化"""
        # 测试正常情况
        original = VerificationPageProperty(id="test", verification={"state": "verified"})
        data = original.to_dict()
        restored = VerificationPageProperty.from_dict(data)
        self.assertEqual(original.verification["state"], restored.verification["state"])
        
        # 测试请求格式序列化（应该抛出异常）
        with self.assertRaises(NotImplementedError):
            original.to_request_dict()

if __name__ == '__main__':
    unittest.main()