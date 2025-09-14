# test_parent.py
import unittest
from parent import (
    ParentType,
    DatabaseParent,
    DataSourceParent,
    PageParent,
    WorkspaceParent,
    BlockParent
)

class TestParentObjects(unittest.TestCase):
    """测试Parent相关的类"""

    def test_database_parent(self):
        """测试DatabaseParent类"""
        parent = DatabaseParent(database_id="test-db-id")
        self.assertEqual(parent.type, ParentType.DATABASE)
        self.assertEqual(parent.database_id, "test-db-id")
        
        # 测试to_dict方法
        result = parent.to_dict()
        self.assertEqual(result["type"], "database_id")
        self.assertEqual(result["database_id"], "test-db-id")
        
        # 测试from_dict方法
        data = {"type": "database_id", "database_id": "another-db-id"}
        new_parent = DatabaseParent.from_dict(data)
        self.assertEqual(new_parent.type, ParentType.DATABASE)
        self.assertEqual(new_parent.database_id, "another-db-id")

    def test_data_source_parent(self):
        """测试DataSourceParent类"""
        parent = DataSourceParent(
            data_source_id="test-ds-id",
            database_id="test-db-id"
        )
        self.assertEqual(parent.type, ParentType.DATA_SOURCE)
        self.assertEqual(parent.data_source_id, "test-ds-id")
        self.assertEqual(parent.database_id, "test-db-id")
        
        # 测试to_dict方法
        result = parent.to_dict()
        self.assertEqual(result["type"], "data_source_id")
        self.assertEqual(result["data_source_id"], "test-ds-id")
        self.assertEqual(result["database_id"], "test-db-id")
        
        # 测试from_dict方法
        data = {"type": "data_source_id", "data_source_id": "another-ds-id"}
        new_parent = DataSourceParent.from_dict(data)
        self.assertEqual(new_parent.type, ParentType.DATA_SOURCE)
        self.assertEqual(new_parent.data_source_id, "another-ds-id")
        self.assertIsNone(new_parent.database_id)

    def test_page_parent(self):
        """测试PageParent类"""
        parent = PageParent(page_id="test-page-id")
        self.assertEqual(parent.type, ParentType.PAGE)
        self.assertEqual(parent.page_id, "test-page-id")
        
        # 测试to_dict方法
        result = parent.to_dict()
        self.assertEqual(result["type"], "page_id")
        self.assertEqual(result["page_id"], "test-page-id")
        
        # 测试from_dict方法
        data = {"type": "page_id", "page_id": "another-page-id"}
        new_parent = PageParent.from_dict(data)
        self.assertEqual(new_parent.type, ParentType.PAGE)
        self.assertEqual(new_parent.page_id, "another-page-id")

    def test_workspace_parent(self):
        """测试WorkspaceParent类"""
        parent = WorkspaceParent()
        self.assertEqual(parent.type, ParentType.WORKSPACE)
        self.assertTrue(parent.workspace)
        
        # 测试to_dict方法
        result = parent.to_dict()
        self.assertEqual(result["type"], "workspace")
        self.assertTrue(result["workspace"])
        
        # 测试from_dict方法
        data = {"type": "workspace", "workspace": True}
        new_parent = WorkspaceParent.from_dict(data)
        self.assertEqual(new_parent.type, ParentType.WORKSPACE)
        self.assertTrue(new_parent.workspace)

    def test_block_parent(self):
        """测试BlockParent类"""
        parent = BlockParent(block_id="test-block-id")
        self.assertEqual(parent.type, ParentType.BLOCK)
        self.assertEqual(parent.block_id, "test-block-id")
        
        # 测试to_dict方法
        result = parent.to_dict()
        self.assertEqual(result["type"], "block_id")
        self.assertEqual(result["block_id"], "test-block-id")
        
        # 测试from_dict方法
        data = {"type": "block_id", "block_id": "another-block-id"}
        new_parent = BlockParent.from_dict(data)
        self.assertEqual(new_parent.type, ParentType.BLOCK)
        self.assertEqual(new_parent.block_id, "another-block-id")

if __name__ == '__main__':
    unittest.main()