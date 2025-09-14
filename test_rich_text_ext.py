import unittest
from rich_text import *

class TestRichTextSerialization(unittest.TestCase):
    """测试RichText相关类的序列化和反序列化方法"""

    def test_annotations_serialization(self):
        """测试Annotations类的序列化和反序列化"""
        # 测试完整数据
        annotations = Annotations(
            bold=True,
            italic=False,
            strikethrough=True,
            underline=False,
            code=True,
            color=Color.BLUE
        )
        data = annotations.to_dict()
        expected = {
            "bold": True,
            "italic": False,
            "strikethrough": True,
            "underline": False,
            "code": True,
            "color": "blue"
        }
        self.assertEqual(data, expected)
        
        # 测试反序列化
        restored = Annotations.from_dict(data)
        self.assertEqual(annotations.bold, restored.bold)
        self.assertEqual(annotations.color, restored.color)

    def test_text_content_serialization(self):
        """测试TextContent类的序列化和反序列化"""
        # 带链接的文本内容
        text_content = TextContent(content="Hello World", link={"url": "https://notion.so"})
        data = text_content.to_dict()
        expected = {"content": "Hello World", "link": {"url": "https://notion.so"}}
        self.assertEqual(data, expected)
        
        # 测试反序列化
        restored = TextContent.from_dict(data)
        self.assertEqual(text_content.content, restored.content)
        self.assertEqual(text_content.link, restored.link)

    def test_text_rich_text_serialization(self):
        """测试TextRichText类的序列化和反序列化"""
        text_content = TextContent(content="Hello World")
        annotations = Annotations(bold=True, color=Color.RED)
        rich_text = TextRichText(
            type=RichTextType.TEXT,
            text=text_content,
            annotations=annotations,
            plain_text="Hello World",
            href="https://notion.so"
        )
        
        data = rich_text.to_dict()
        expected = {
            "type": "text",
            "text": {"content": "Hello World", "link": None},
            "annotations": {
                "bold": True,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "red"
            },
            "plain_text": "Hello World",
            "href": "https://notion.so"
        }
        self.assertEqual(data, expected)
        
        # 测试反序列化
        restored = TextRichText.from_dict(data)
        self.assertEqual(rich_text.type, restored.type)
        self.assertEqual(rich_text.text.content, restored.text.content)
        self.assertEqual(rich_text.annotations.bold, restored.annotations.bold)

    def test_equation_serialization(self):
        """测试Equation类的序列化和反序列化"""
        equation = Equation(expression="E = mc^2")
        data = equation.to_dict()
        expected = {"expression": "E = mc^2"}
        self.assertEqual(data, expected)
        
        # 测试反序列化
        restored = Equation.from_dict(data)
        self.assertEqual(equation.expression, restored.expression)

    def test_equation_rich_text_serialization(self):
        """测试EquationRichText类的序列化和反序列化"""
        equation = Equation(expression="E = mc^2")
        annotations = Annotations(italic=True, color=Color.GREEN)
        rich_text = EquationRichText(
            type=RichTextType.EQUATION,
            equation=equation,
            annotations=annotations,
            plain_text="E = mc^2",
            href=None
        )
        
        data = rich_text.to_dict()
        expected = {
            "type": "equation",
            "equation": {"expression": "E = mc^2"},
            "annotations": {
                "bold": False,
                "italic": True,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "green"
            },
            "plain_text": "E = mc^2",
            "href": None
        }
        self.assertEqual(data, expected)
        
        # 测试反序列化
        restored = EquationRichText.from_dict(data)
        self.assertEqual(rich_text.type, restored.type)
        self.assertEqual(rich_text.equation.expression, restored.equation.expression)
        self.assertEqual(rich_text.annotations.italic, restored.annotations.italic)

    def test_mention_serialization(self):
        """测试Mention类及其子类的序列化和反序列化"""
        # 测试PageMention
        page_mention = PageMention(type=MentionType.PAGE, page={"id": "page-id"})
        data = page_mention.to_dict()
        expected = {"type": "page", "page": {"id": "page-id"}}
        self.assertEqual(data, expected)
        
        # 测试PageMention反序列化
        restored = PageMention.from_dict(data)
        self.assertEqual(page_mention.type, restored.type)
        self.assertEqual(page_mention.page, restored.page)
        
        # 测试UserMention
        user_mention = UserMention(type=MentionType.USER, user={"id": "user-id"})
        data = user_mention.to_dict()
        expected = {"type": "user", "user": {"id": "user-id"}}
        self.assertEqual(data, expected)
        
        # 测试UserMention反序列化
        restored = UserMention.from_dict(data)
        self.assertEqual(user_mention.type, restored.type)
        self.assertEqual(user_mention.user, restored.user)

    def test_mention_rich_text_serialization(self):
        """测试MentionRichText类的序列化和反序列化"""
        page_mention = PageMention(type=MentionType.PAGE, page={"id": "page-id"})
        annotations = Annotations(bold=True, color=Color.PURPLE)
        rich_text = MentionRichText(
            type=RichTextType.MENTION,
            mention=page_mention,
            annotations=annotations,
            plain_text="Page mention",
            href=None
        )
        
        data = rich_text.to_dict()
        expected = {
            "type": "mention",
            "mention": {"type": "page", "page": {"id": "page-id"}},
            "annotations": {
                "bold": True,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "purple"
            },
            "plain_text": "Page mention",
            "href": None
        }
        self.assertEqual(data, expected)
        
        # 测试反序列化
        restored = MentionRichText.from_dict(data)
        self.assertEqual(rich_text.type, restored.type)
        self.assertEqual(rich_text.mention.type, restored.mention.type)
        self.assertEqual(rich_text.annotations.bold, restored.annotations.bold)

    def test_mention_factory_method(self):
        """测试Mention工厂方法"""
        # 测试PageMention创建
        page_data = {"type": "page", "page": {"id": "page-id"}}
        mention = Mention.from_dict(page_data)
        self.assertIsInstance(mention, PageMention)
        self.assertEqual(mention.page["id"], "page-id")
        
        # 测试UserMention创建
        user_data = {"type": "user", "user": {"id": "user-id"}}
        mention = Mention.from_dict(user_data)
        self.assertIsInstance(mention, UserMention)
        self.assertEqual(mention.user["id"], "user-id")
        
        # 测试无效类型处理
        invalid_data = {"type": "invalid"}
        mention = Mention.from_dict(invalid_data)
        self.assertIsInstance(mention, Mention)
        self.assertEqual(mention.type, MentionType.USER)  # 默认类型

    # 基于Notion API文档示例的测试用例
    def test_api_example_text_rich_text(self):
        """测试基于Notion API文档的文本RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "text",
            "text": {
                "content": "Some words ",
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
            "plain_text": "Some words ",
            "href": None
        }
        
        # 从字典创建对象
        rich_text = TextRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.TEXT)
        self.assertEqual(rich_text.text.content, "Some words ")
        self.assertIsNone(rich_text.text.link)
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "Some words ")
        self.assertIsNone(rich_text.href)
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "text")
        self.assertEqual(serialized_data["text"]["content"], "Some words ")
        self.assertIsNone(serialized_data["text"]["link"])
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "Some words ")
        self.assertIsNone(serialized_data["href"])

    def test_api_example_equation_rich_text(self):
        """测试基于Notion API文档的公式RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "equation",
            "equation": {
                "expression": "E = mc^2"
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "E = mc^2",
            "href": None
        }
        
        # 从字典创建对象
        rich_text = EquationRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.EQUATION)
        self.assertEqual(rich_text.equation.expression, "E = mc^2")
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "E = mc^2")
        self.assertIsNone(rich_text.href)
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "equation")
        self.assertEqual(serialized_data["equation"]["expression"], "E = mc^2")
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "E = mc^2")
        self.assertIsNone(serialized_data["href"])

    def test_api_example_database_mention_rich_text(self):
        """测试基于Notion API文档的数据库提及RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "mention",
            "mention": {
                "type": "database",
                "database": {
                    "id": "a1d8501e-1ac1-43e9-a6bd-ea9fe6c8822b"
                }
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "Database with test things",
            "href": "https://www.notion.so/a1d8501e1ac143e9a6bdea9fe6c8822b"
        }
        
        # 从字典创建对象
        rich_text = MentionRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.MENTION)
        self.assertEqual(rich_text.mention.type, MentionType.DATABASE)
        self.assertEqual(rich_text.mention.database["id"], "a1d8501e-1ac1-43e9-a6bd-ea9fe6c8822b")
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "Database with test things")
        self.assertEqual(rich_text.href, "https://www.notion.so/a1d8501e1ac143e9a6bdea9fe6c8822b")
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "mention")
        self.assertEqual(serialized_data["mention"]["type"], "database")
        self.assertEqual(serialized_data["mention"]["database"]["id"], "a1d8501e-1ac1-43e9-a6bd-ea9fe6c8822b")
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "Database with test things")
        self.assertEqual(serialized_data["href"], "https://www.notion.so/a1d8501e1ac143e9a6bdea9fe6c8822b")

    def test_api_example_date_mention_rich_text(self):
        """测试基于Notion API文档的日期提及RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "mention",
            "mention": {
                "type": "date",
                "date": {
                    "start": "2022-12-16",
                    "end": None
                }
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "2022-12-16",
            "href": None
        }
        
        # 从字典创建对象
        rich_text = MentionRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.MENTION)
        self.assertEqual(rich_text.mention.type, MentionType.DATE)
        self.assertEqual(rich_text.mention.date["start"], "2022-12-16")
        self.assertIsNone(rich_text.mention.date["end"])
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "2022-12-16")
        self.assertIsNone(rich_text.href)
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "mention")
        self.assertEqual(serialized_data["mention"]["type"], "date")
        self.assertEqual(serialized_data["mention"]["date"]["start"], "2022-12-16")
        self.assertIsNone(serialized_data["mention"]["date"]["end"])
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "2022-12-16")
        self.assertIsNone(serialized_data["href"])

    def test_api_example_link_preview_mention_rich_text(self):
        """测试基于Notion API文档的链接预览提及RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "mention",
            "mention": {
                "type": "link_preview",
                "link_preview": {
                    "url": "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
                }
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD",
            "href": "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        }
        
        # 从字典创建对象
        rich_text = MentionRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.MENTION)
        self.assertEqual(rich_text.mention.type, MentionType.LINK_PREVIEW)
        self.assertEqual(
            rich_text.mention.link_preview["url"],
            "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        )
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(
            rich_text.plain_text,
            "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        )
        self.assertEqual(
            rich_text.href,
            "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        )
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "mention")
        self.assertEqual(serialized_data["mention"]["type"], "link_preview")
        self.assertEqual(
            serialized_data["mention"]["link_preview"]["url"],
            "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        )
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(
            serialized_data["plain_text"],
            "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        )
        self.assertEqual(
            serialized_data["href"],
            "https://workspace.slack.com/archives/C04PF0F9QSD/z1671139297838409?thread_ts=1671139274.065079&cid=C03PF0F9QSD"
        )

    def test_api_example_page_mention_rich_text(self):
        """测试基于Notion API文档的页面提及RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "mention",
            "mention": {
                "type": "page",
                "page": {
                    "id": "3c612f56-fdd0-4a30-a4d6-bda7d7426309"
                }
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "This is a test page",
            "href": "https://www.notion.so/3c612f56fdd04a30a4d6-bda7d7426309"
        }
        
        # 从字典创建对象
        rich_text = MentionRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.MENTION)
        self.assertEqual(rich_text.mention.type, MentionType.PAGE)
        self.assertEqual(rich_text.mention.page["id"], "3c612f56-fdd0-4a30-a4d6-bda7d7426309")
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "This is a test page")
        self.assertEqual(rich_text.href, "https://www.notion.so/3c612f56fdd04a30a4d6-bda7d7426309")
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "mention")
        self.assertEqual(serialized_data["mention"]["type"], "page")
        self.assertEqual(serialized_data["mention"]["page"]["id"], "3c612f56-fdd0-4a30-a4d6-bda7d7426309")
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "This is a test page")
        self.assertEqual(serialized_data["href"], "https://www.notion.so/3c612f56fdd04a30a4d6-bda7d7426309")

    def test_api_example_template_mention_date_rich_text(self):
        """测试基于Notion API文档的模板日期提及RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "mention",
            "mention": {
                "type": "template_mention",
                "template_mention": {
                    "type": "template_mention_date",
                    "template_mention_date": "today"
                }
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "@Today",
            "href": None
        }
        
        # 从字典创建对象
        rich_text = MentionRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.MENTION)
        self.assertEqual(rich_text.mention.type, MentionType.TEMPLATE_MENTION)
        self.assertEqual(rich_text.mention.template_mention["type"], "template_mention_date")
        self.assertEqual(rich_text.mention.template_mention["template_mention_date"], "today")
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "@Today")
        self.assertIsNone(rich_text.href)
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "mention")
        self.assertEqual(serialized_data["mention"]["type"], "template_mention")
        self.assertEqual(serialized_data["mention"]["template_mention"]["type"], "template_mention_date")
        self.assertEqual(serialized_data["mention"]["template_mention"]["template_mention_date"], "today")
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "@Today")
        self.assertIsNone(serialized_data["href"])

    def test_api_example_template_mention_user_rich_text(self):
        """测试基于Notion API文档的模板用户提及RichText示例"""
        # 示例来自 https://developers.notion.com/reference/rich-text
        example_data = {
            "type": "mention",
            "mention": {
                "type": "template_mention",
                "template_mention": {
                    "type": "template_mention_user",
                    "template_mention_user": "me"
                }
            },
            "annotations": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "code": False,
                "color": "default"
            },
            "plain_text": "@Me",
            "href": None
        }
        
        # 从字典创建对象
        rich_text = MentionRichText.from_dict(example_data)
        
        # 验证对象属性
        self.assertEqual(rich_text.type, RichTextType.MENTION)
        self.assertEqual(rich_text.mention.type, MentionType.TEMPLATE_MENTION)
        self.assertEqual(rich_text.mention.template_mention["type"], "template_mention_user")
        self.assertEqual(rich_text.mention.template_mention["template_mention_user"], "me")
        self.assertEqual(rich_text.annotations.color, Color.DEFAULT)
        self.assertFalse(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "@Me")
        self.assertIsNone(rich_text.href)
        
        # 序列化回字典并验证
        serialized_data = rich_text.to_dict()
        self.assertEqual(serialized_data["type"], "mention")
        self.assertEqual(serialized_data["mention"]["type"], "template_mention")
        self.assertEqual(serialized_data["mention"]["template_mention"]["type"], "template_mention_user")
        self.assertEqual(serialized_data["mention"]["template_mention"]["template_mention_user"], "me")
        self.assertEqual(serialized_data["annotations"]["color"], "default")
        self.assertFalse(serialized_data["annotations"]["bold"])
        self.assertEqual(serialized_data["plain_text"], "@Me")
        self.assertIsNone(serialized_data["href"])

if __name__ == '__main__':
    unittest.main()