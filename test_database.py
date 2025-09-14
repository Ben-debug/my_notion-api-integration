# test_database.py
import unittest
from database import Database
from parent import PageParent, WorkspaceParent
from rich_text import RichTextBuilder, TextContent, Annotations, Color

class TestDatabase(unittest.TestCase):
    """测试Database类"""
    
    def test_database_creation(self):
        """测试Database基本创建"""
        database = Database(
            id="test-db-id",
            data_sources=[{"id": "ds1", "name": "数据源1"}]
        )
        self.assertEqual(database.id, "test-db-id")
        self.assertEqual(database.object, "database")
        self.assertEqual(database.data_sources, [{"id": "ds1", "name": "数据源1"}])
        
    def test_database_with_all_fields(self):
        """测试Database使用所有字段创建"""
        parent = PageParent(page_id="parent-page-id")
        title_rich_text = RichTextBuilder.text("Test Database")
        description_rich_text = RichTextBuilder.text("Test Description")
        
        database = Database(
            id="test-db-id",
            data_sources=[{"id": "ds1", "name": "数据源1"}],
            created_time="2022-03-01T19:05:00.000Z",
            created_by={"object": "user", "id": "user-id"},
            last_edited_time="2022-03-01T19:05:00.000Z",
            last_edited_by={"object": "user", "id": "user-id"},
            title=[title_rich_text],
            description=[description_rich_text],
            icon={"type": "emoji", "emoji": "📝"},
            cover={"type": "external", "external": {"url": "https://example.com/cover.jpg"}},
            parent=parent,
            url="https://www.notion.so/test-db",
            archived=False,
            in_trash=False,
            is_inline=True,
            public_url="https://www.notion.so/test-db-public"
        )
        
        self.assertEqual(database.id, "test-db-id")
        self.assertEqual(database.object, "database")
        self.assertEqual(len(database.data_sources), 1)
        self.assertEqual(database.created_time, "2022-03-01T19:05:00.000Z")
        self.assertEqual(database.created_by["id"], "user-id")
        self.assertEqual(database.last_edited_time, "2022-03-01T19:05:00.000Z")
        self.assertEqual(database.last_edited_by["id"], "user-id")
        self.assertEqual(len(database.title), 1)
        self.assertEqual(len(database.description), 1)
        self.assertIsNotNone(database.icon)
        self.assertIsNotNone(database.cover)
        self.assertIsNotNone(database.parent)
        self.assertEqual(database.url, "https://www.notion.so/test-db")
        self.assertFalse(database.archived)
        self.assertFalse(database.in_trash)
        self.assertTrue(database.is_inline)
        self.assertEqual(database.public_url, "https://www.notion.so/test-db-public")
        
    def test_database_to_dict(self):
        """测试Database转换为字典"""
        parent = PageParent(page_id="parent-page-id")
        database = Database(
            id="test-db-id",
            data_sources=[{"id": "ds1", "name": "数据源1"}],
            parent=parent,
            is_inline=True,
            url="https://www.notion.so/test-db"
        )
        result = database.to_dict()
        self.assertEqual(result["id"], "test-db-id")
        self.assertEqual(result["object"], "database")
        self.assertEqual(result["data_sources"], [{"id": "ds1", "name": "数据源1"}])
        self.assertTrue(result["is_inline"])
        self.assertEqual(result["url"], "https://www.notion.so/test-db")
        self.assertIn("parent", result)
        self.assertEqual(result["parent"]["type"], "page_id")
        
    def test_database_from_dict(self):
        """测试从字典创建Database"""
        data = {
            "object": "database",
            "id": "test-db-id",
            "data_sources": [{"id": "ds1", "name": "数据源1"}],
            "parent": {
                "type": "page_id",
                "page_id": "parent-page-id"
            },
            "is_inline": True,
            "url": "https://www.notion.so/test-db",
            "title": [],
            "description": []
        }
        database = Database.from_dict(data)
        self.assertEqual(database.id, "test-db-id")
        self.assertEqual(database.object, "database")
        self.assertEqual(database.data_sources, [{"id": "ds1", "name": "数据源1"}])
        self.assertTrue(database.is_inline)
        self.assertEqual(database.url, "https://www.notion.so/test-db")
        self.assertIsNotNone(database.parent)
        self.assertEqual(database.parent.type.value, "page_id")
        
    def test_database_with_different_parent_types(self):
        """测试Database使用不同类型的Parent"""
        # 测试PageParent
        page_parent = PageParent(page_id="page-id")
        database_with_page_parent = Database(
            id="test-db-id",
            data_sources=[],
            parent=page_parent
        )
        page_result = database_with_page_parent.to_dict()
        self.assertEqual(page_result["parent"]["type"], "page_id")
        
        # 测试WorkspaceParent
        workspace_parent = WorkspaceParent()
        database_with_workspace_parent = Database(
            id="test-db-id",
            data_sources=[],
            parent=workspace_parent
        )
        workspace_result = database_with_workspace_parent.to_dict()
        self.assertEqual(workspace_result["parent"]["type"], "workspace")
        
    def test_database_with_none_values(self):
        """测试Database使用None值创建"""
        database = Database()
        self.assertEqual(database.id, "")
        self.assertEqual(database.object, "database")
        self.assertEqual(database.data_sources, [])
        
    def test_database_to_dict_with_none_values(self):
        """测试Database转换为字典时处理None值"""
        database = Database(id="test-id", data_sources=[])
        result = database.to_dict()
        self.assertEqual(result["id"], "test-id")
        self.assertEqual(result["object"], "database")
        self.assertEqual(result["data_sources"], [])
        self.assertNotIn("created_time", result)
        self.assertNotIn("created_by", result)
        self.assertNotIn("title", result)
        self.assertNotIn("description", result)
        self.assertNotIn("icon", result)
        self.assertNotIn("cover", result)
        self.assertNotIn("parent", result)
        self.assertNotIn("url", result)
        self.assertNotIn("public_url", result)

if __name__ == '__main__':
    unittest.main()