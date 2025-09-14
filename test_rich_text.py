# test_rich_text.py
import unittest
from rich_text import *

class TestRichText(unittest.TestCase):
    
    def test_annotations_creation(self):
        """测试 Annotations 类的创建和默认值"""
        # 测试默认值
        annotations = Annotations()
        self.assertFalse(annotations.bold)
        self.assertFalse(annotations.italic)
        self.assertEqual(annotations.color, Color.DEFAULT)
        
        # 测试自定义值
        annotations = Annotations(bold=True, color=Color.BLUE)
        self.assertTrue(annotations.bold)
        self.assertEqual(annotations.color, Color.BLUE)
    
    def test_text_content_creation(self):
        """测试 TextContent 类的创建"""
        # 不带链接的文本
        text_content = TextContent(content="Hello World")
        self.assertEqual(text_content.content, "Hello World")
        self.assertIsNone(text_content.link)
        
        # 带链接的文本
        text_content = TextContent(content="Notion", link={"url": "https://notion.so"})
        self.assertEqual(text_content.content, "Notion")
        self.assertEqual(text_content.link, {"url": "https://notion.so"})
    
    def test_text_rich_text_creation(self):
        """测试 TextRichText 类的创建"""
        text_content = TextContent(content="Hello World")
        annotations = Annotations(bold=True, color=Color.RED)
        
        rich_text = TextRichText(
            text=text_content,
            annotations=annotations,
            plain_text="Hello World",
            href="https://notion.so"
        )
        
        self.assertEqual(rich_text.type, RichTextType.TEXT)
        self.assertEqual(rich_text.text.content, "Hello World")
        self.assertTrue(rich_text.annotations.bold)
        self.assertEqual(rich_text.plain_text, "Hello World")
        self.assertEqual(rich_text.href, "https://notion.so")
    
    def test_equation_rich_text_creation(self):
        """测试 EquationRichText 类的创建"""
        equation = Equation(expression="E = mc^2")
        annotations = Annotations(italic=True, color=Color.GREEN)
        
        rich_text = EquationRichText(
            equation=equation,
            annotations=annotations,
            plain_text="E = mc^2"
        )
        
        self.assertEqual(rich_text.type, RichTextType.EQUATION)
        self.assertEqual(rich_text.equation.expression, "E = mc^2")
        self.assertTrue(rich_text.annotations.italic)
        self.assertEqual(rich_text.plain_text, "E = mc^2")
    
    def test_mentions_creation(self):
        """测试各种 Mention 类的创建"""
        # 测试 PageMention
        page_mention = PageMention(
            type=MentionType.PAGE,
            page={"id": "123e4567-e89b-12d3-a456-426614174000"}
        )
        self.assertEqual(page_mention.type, MentionType.PAGE)
        self.assertEqual(page_mention.page["id"], "123e4567-e89b-12d3-a456-426614174000")
        
        # 测试 DateMention
        date_mention = DateMention(
            type=MentionType.DATE,
            date={"start": "2023-01-01", "end": "2023-12-31"}
        )
        self.assertEqual(date_mention.type, MentionType.DATE)
        self.assertEqual(date_mention.date["start"], "2023-01-01")
        self.assertEqual(date_mention.date["end"], "2023-12-31")
        
        # 测试 TemplateMention
        template_mention = TemplateMention(
            type=MentionType.TEMPLATE_MENTION,
            template_mention={
                "type": "template_mention_date",
                "template_mention_date": "today"
            }
        )
        self.assertEqual(template_mention.type, MentionType.TEMPLATE_MENTION)
        self.assertEqual(template_mention.template_mention["type"], "template_mention_date")
        
        # 测试 MentionRichText
        mention_rich_text = MentionRichText(
            mention=page_mention,
            annotations=Annotations(bold=True),
            plain_text="Page mention"
        )
        self.assertEqual(mention_rich_text.type, RichTextType.MENTION)
        self.assertTrue(mention_rich_text.annotations.bold)
        self.assertEqual(mention_rich_text.plain_text, "Page mention")
    
    def test_rich_text_builder(self):
        """测试 RichTextBuilder 的各种方法"""
        # 测试创建文本
        text_rich_text = RichTextBuilder.text("Hello World")
        self.assertEqual(text_rich_text.type, RichTextType.TEXT)
        self.assertEqual(text_rich_text.text.content, "Hello World")
        
        # 测试创建带链接的文本
        linked_text = RichTextBuilder.text("Notion", "https://notion.so")
        self.assertEqual(linked_text.text.link["url"], "https://notion.so")
        
        # 测试创建带注释的文本
        annotated_text = RichTextBuilder.text(
            "Bold text",
            annotations=Annotations(bold=True, color=Color.BLUE)
        )
        self.assertTrue(annotated_text.annotations.bold)
        self.assertEqual(annotated_text.annotations.color, Color.BLUE)
        
        # 测试创建公式
        equation_rich_text = RichTextBuilder.equation("E = mc^2")
        self.assertEqual(equation_rich_text.type, RichTextType.EQUATION)
        self.assertEqual(equation_rich_text.equation.expression, "E = mc^2")
        
        # 测试创建提及
        page_mention = PageMention(type=MentionType.PAGE, page={"id": "page-id"})
        mention_rich_text = RichTextBuilder.mention(page_mention)
        self.assertEqual(mention_rich_text.type, RichTextType.MENTION)
        self.assertEqual(mention_rich_text.mention.type, MentionType.PAGE)
    
    def test_enum_values(self):
        """测试枚举值"""
        # 测试 RichTextType 枚举
        self.assertEqual(RichTextType.TEXT.value, "text")
        self.assertEqual(RichTextType.MENTION.value, "mention")
        self.assertEqual(RichTextType.EQUATION.value, "equation")
        
        # 测试 Color 枚举
        self.assertEqual(Color.DEFAULT.value, "default")
        self.assertEqual(Color.BLUE.value, "blue")
        self.assertEqual(Color.RED_BACKGROUND.value, "red_background")
        
        # 测试 MentionType 枚举
        self.assertEqual(MentionType.USER.value, "user")
        self.assertEqual(MentionType.PAGE.value, "page")
        self.assertEqual(MentionType.DATE.value, "date")
        self.assertEqual(MentionType.TEMPLATE_MENTION.value, "template_mention")
        
        # 测试 TemplateMentionType 枚举
        self.assertEqual(TemplateMentionType.TEMPLATE_MENTION_DATE.value, "template_mention_date")
        self.assertEqual(TemplateMentionType.TEMPLATE_MENTION_USER.value, "template_mention_user")
        
        # 测试 TemplateMentionDateType 枚举
        self.assertEqual(TemplateMentionDateType.TODAY.value, "today")
        self.assertEqual(TemplateMentionDateType.NOW.value, "now")
        
        # 测试 TemplateMentionUserType 枚举
        self.assertEqual(TemplateMentionUserType.ME.value, "me")

    def test_rich_text_union_type(self):
        """测试 RichText 联合类型"""
        # 创建不同类型的 RichText 对象
        text_rich_text = RichTextBuilder.text("Hello")
        equation_rich_text = RichTextBuilder.equation("x = y")
        page_mention = PageMention(type=MentionType.PAGE, page={"id": "page-id"})
        mention_rich_text = RichTextBuilder.mention(page_mention)
        
        # 验证它们都是有效的 RichText 类型
        rich_text_objects = [text_rich_text, equation_rich_text, mention_rich_text]
        for obj in rich_text_objects:
            self.assertIsInstance(obj, (TextRichText, MentionRichText, EquationRichText))

if __name__ == "__main__":
    # 运行测试
    unittest.main()