# test_data_source.py
import unittest
from data_source import DataSource
from database import Database
from page import Page
from parent import DataSourceParent, PageParent

class TestDataSource(unittest.TestCase):
    """测试DataSource类"""
    
    def test_data_source_creation(self):
        """测试DataSource基本创建"""
        data_source = DataSource(
            id="test-id",
            properties={"title": {"type": "title"}}
        )
        self.assertEqual(data_source.id, "test-id")
        self.assertEqual(data_source.object, "data_source")
        self.assertEqual(data_source.properties, {"title": {"type": "title"}})
        
    def test_data_source_to_dict(self):
        """测试DataSource转换为字典"""
        parent = DataSourceParent(
            data_source_id="ds-id",
            database_id="db-id"
        )
        data_source = DataSource(
            id="test-id",
            properties={"title": {"type": "title"}},
            parent=parent
        )
        result = data_source.to_dict()
        self.assertEqual(result["id"], "test-id")
        self.assertEqual(result["object"], "data_source")
        self.assertEqual(result["properties"], {"title": {"type": "title"}})
        self.assertIn("parent", result)
        self.assertEqual(result["parent"]["type"], "data_source_id")
        
    def test_data_source_from_dict(self):
        """测试从字典创建DataSource"""
        data = {
            "object": "data_source",
            "id": "test-id",
            "properties": {"title": {"type": "title"}},
            "parent": {
                "type": "data_source_id",
                "data_source_id": "ds-id",
                "database_id": "db-id"
            },
            "archived": True
        }
        data_source = DataSource.from_dict(data)
        self.assertEqual(data_source.id, "test-id")
        self.assertEqual(data_source.object, "data_source")
        self.assertEqual(data_source.properties, {"title": {"type": "title"}})
        self.assertTrue(data_source.archived)
        self.assertIsNotNone(data_source.parent)
        self.assertEqual(data_source.parent.type.value, "data_source_id")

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
        
    def test_database_to_dict(self):
        """测试Database转换为字典"""
        parent = PageParent(page_id="parent-page-id")
        database = Database(
            id="test-db-id",
            data_sources=[{"id": "ds1", "name": "数据源1"}],
            parent=parent,
            is_inline=True
        )
        result = database.to_dict()
        self.assertEqual(result["id"], "test-db-id")
        self.assertEqual(result["object"], "database")
        self.assertEqual(result["data_sources"], [{"id": "ds1", "name": "数据源1"}])
        self.assertTrue(result["is_inline"])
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
            "url": "https://www.notion.so/test-db"
        }
        database = Database.from_dict(data)
        self.assertEqual(database.id, "test-db-id")
        self.assertEqual(database.object, "database")
        self.assertEqual(database.data_sources, [{"id": "ds1", "name": "数据源1"}])
        self.assertTrue(database.is_inline)
        self.assertEqual(database.url, "https://www.notion.so/test-db")
        self.assertIsNotNone(database.parent)
        self.assertEqual(database.parent.type.value, "page_id")

class TestPage(unittest.TestCase):
    """测试Page类"""
    
    def test_page_creation(self):
        """测试Page基本创建"""
        page = Page(
            id="test-page-id",
            properties={"title": {"id": "title", "type": "title", "title": []}}
        )
        self.assertEqual(page.id, "test-page-id")
        self.assertEqual(page.object, "page")
        self.assertEqual(page.properties, {"title": {"id": "title", "type": "title", "title": []}})
        
    def test_page_to_dict(self):
        """测试Page转换为字典"""
        parent = DataSourceParent(data_source_id="ds-id")
        page = Page(
            id="test-page-id",
            parent=parent,
            url="https://www.notion.so/test-page",
            archived=False
        )
        result = page.to_dict()
        self.assertEqual(result["id"], "test-page-id")
        self.assertEqual(result["object"], "page")
        self.assertEqual(result["url"], "https://www.notion.so/test-page")
        self.assertNotIn("archived", result)  # False值不会被添加到字典中
        self.assertIn("parent", result)
        self.assertEqual(result["parent"]["type"], "data_source_id")
        
    def test_page_from_dict(self):
        """测试从字典创建Page"""
        data = {
            "object": "page",
            "id": "test-page-id",
            "parent": {
                "type": "data_source_id",
                "data_source_id": "ds-id"
            },
            "url": "https://www.notion.so/test-page",
            "archived": False,
            "properties": {
                "title": {"id": "title", "type": "title", "title": []}
            }
        }
        page = Page.from_dict(data)
        self.assertEqual(page.id, "test-page-id")
        self.assertEqual(page.object, "page")
        self.assertEqual(page.url, "https://www.notion.so/test-page")
        self.assertFalse(page.archived)
        self.assertIsNotNone(page.parent)
        self.assertEqual(page.parent.type.value, "data_source_id")

if __name__ == '__main__':
    unittest.main()