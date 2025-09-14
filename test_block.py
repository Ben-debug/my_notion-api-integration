# test_block.py
import unittest
from block import Block, BlockType
from parent import PageParent
from rich_text import RichTextBuilder, TextContent, Annotations, Color

class TestBlock(unittest.TestCase):
    """测试Block类"""
    
    def test_block_creation(self):
        """测试Block基本创建"""
        block = Block(
            id="test-block-id",
            type=BlockType.PARAGRAPH
        )
        self.assertEqual(block.id, "test-block-id")
        self.assertEqual(block.object, "block")
        self.assertEqual(block.type, BlockType.PARAGRAPH)
        
    def test_block_with_parent(self):
        """测试包含Parent的Block创建"""
        parent = PageParent(page_id="parent-page-id")
        block = Block(
            id="test-block-id",
            type=BlockType.HEADING_1,
            parent=parent,
            has_children=True
        )
        self.assertEqual(block.parent.type.value, "page_id")
        self.assertTrue(block.has_children)
        
    def test_block_to_dict(self):
        """测试Block转换为字典"""
        parent = PageParent(page_id="parent-page-id")
        block = Block(
            id="test-block-id",
            type=BlockType.PARAGRAPH,
            parent=parent,
            paragraph={
                "rich_text": [{
                    "type": "text",
                    "text": {
                        "content": "Hello World"
                    }
                }]
            }
        )
        result = block.to_dict()
        self.assertEqual(result["id"], "test-block-id")
        self.assertEqual(result["type"], "paragraph")
        self.assertIn("parent", result)
        self.assertEqual(result["parent"]["type"], "page_id")
        self.assertIn("paragraph", result)
        
    def test_block_from_dict(self):
        """测试从字典创建Block"""
        data = {
            "object": "block",
            "id": "test-block-id",
            "type": "heading_2",
            "parent": {
                "type": "page_id",
                "page_id": "parent-page-id"
            },
            "has_children": True,
            "heading_2": {
                "rich_text": [{
                    "type": "text",
                    "text": {
                        "content": "Heading text"
                    }
                }],
                "color": "default"
            }
        }
        block = Block.from_dict(data)
        self.assertEqual(block.id, "test-block-id")
        self.assertEqual(block.type, BlockType.HEADING_2)
        self.assertIsNotNone(block.parent)
        self.assertEqual(block.parent.type.value, "page_id")
        self.assertTrue(block.has_children)
        self.assertIsNotNone(block.heading_2)

    def test_block_with_all_boolean_fields(self):
        """测试Block使用所有布尔字段创建"""
        block = Block(
            id="test-block-id",
            type=BlockType.TO_DO,
            archived=True,
            in_trash=True,
            has_children=False
        )
        self.assertTrue(block.archived)
        self.assertTrue(block.in_trash)
        self.assertFalse(block.has_children)

    def test_block_to_dict_with_boolean_fields(self):
        """测试Block转换为字典时处理布尔字段"""
        block = Block(
            id="test-block-id",
            type=BlockType.DIVIDER,
            archived=True,
            in_trash=False,
            has_children=True
        )
        result = block.to_dict()
        self.assertEqual(result["id"], "test-block-id")
        self.assertEqual(result["type"], "divider")
        self.assertTrue(result["archived"])
        self.assertNotIn("in_trash", result)  # False值不会被添加到字典中
        self.assertTrue(result["has_children"])

class TestBlockType(unittest.TestCase):
    """测试BlockType枚举"""
    
    def test_block_type_values(self):
        """测试BlockType枚举值"""
        self.assertEqual(BlockType.PARAGRAPH.value, "paragraph")
        self.assertEqual(BlockType.HEADING_1.value, "heading_1")
        self.assertEqual(BlockType.CHILD_PAGE.value, "child_page")
        self.assertEqual(BlockType.UNSUPPORTED.value, "unsupported")

    def test_all_block_types(self):
        """测试所有BlockType枚举值"""
        expected_types = {
            "paragraph": BlockType.PARAGRAPH,
            "heading_1": BlockType.HEADING_1,
            "heading_2": BlockType.HEADING_2,
            "heading_3": BlockType.HEADING_3,
            "bulleted_list_item": BlockType.BULLETED_LIST_ITEM,
            "numbered_list_item": BlockType.NUMBERED_LIST_ITEM,
            "to_do": BlockType.TO_DO,
            "toggle": BlockType.TOGGLE,
            "child_page": BlockType.CHILD_PAGE,
            "child_database": BlockType.CHILD_DATABASE,
            "embed": BlockType.EMBED,
            "image": BlockType.IMAGE,
            "video": BlockType.VIDEO,
            "file": BlockType.FILE,
            "pdf": BlockType.PDF,
            "bookmark": BlockType.BOOKMARK,
            "equation": BlockType.EQUATION,
            "divider": BlockType.DIVIDER,
            "table_of_contents": BlockType.TABLE_OF_CONTENTS,
            "breadcrumb": BlockType.BREADCRUMB,
            "column": BlockType.COLUMN,
            "column_list": BlockType.COLUMN_LIST,
            "link_preview": BlockType.LINK_PREVIEW,
            "synced_block": BlockType.SYNCED_BLOCK,
            "template": BlockType.TEMPLATE,
            "callout": BlockType.CALLOUT,
            "quote": BlockType.QUOTE,
            "table": BlockType.TABLE,
            "table_row": BlockType.TABLE_ROW,
            "unsupported": BlockType.UNSUPPORTED
        }
        
        for value, enum_type in expected_types.items():
            self.assertEqual(enum_type.value, value)

if __name__ == '__main__':
    unittest.main()