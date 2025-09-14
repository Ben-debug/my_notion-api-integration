# test_file.py
import unittest
from file import File, FileType


class TestFile(unittest.TestCase):
    """测试File类"""

    def test_create_notion_hosted_file(self):
        """测试创建Notion托管的文件对象"""
        file_obj = File.notion_hosted(
            url="https://s3.us-west-2.amazonaws.com/secure.notion-static.com/9bc6c6e0-32b8-4d55-8c12-3ae931f43a01/brocolli.jpeg",
            expiry_time="2025-04-24T22:49:22.765Z"
        )
        
        self.assertEqual(file_obj.type, FileType.FILE)
        self.assertIsNotNone(file_obj.file)
        self.assertIsNone(file_obj.file_upload)
        self.assertIsNone(file_obj.external)
        self.assertEqual(file_obj.file["url"], "https://s3.us-west-2.amazonaws.com/secure.notion-static.com/9bc6c6e0-32b8-4d55-8c12-3ae931f43a01/brocolli.jpeg")
        self.assertEqual(file_obj.file["expiry_time"], "2025-04-24T22:49:22.765Z")

    def test_create_api_uploaded_file(self):
        """测试创建通过API上传的文件对象"""
        file_obj = File.api_uploaded(
            id="43833259-72ae-404e-8441-b6577f3159b4"
        )
        
        self.assertEqual(file_obj.type, FileType.FILE_UPLOAD)
        self.assertIsNone(file_obj.file)
        self.assertIsNotNone(file_obj.file_upload)
        self.assertIsNone(file_obj.external)
        self.assertEqual(file_obj.file_upload["id"], "43833259-72ae-404e-8441-b6577f3159b4")

    def test_create_external_file(self):
        """测试创建外部文件对象"""
        file_obj = File.external(
            url="https://example.com/photo.png"
        )
        
        self.assertEqual(file_obj.type, FileType.EXTERNAL)
        self.assertIsNone(file_obj.file)
        self.assertIsNone(file_obj.file_upload)
        self.assertIsNotNone(file_obj.external)
        self.assertEqual(file_obj.external["url"], "https://example.com/photo.png")

    def test_file_to_dict(self):
        """测试File对象的序列化"""
        # 测试Notion托管文件
        file_obj = File.notion_hosted(
            url="https://s3.us-west-2.amazonaws.com/secure.notion-static.com/9bc6c6e0-32b8-4d55-8c12-3ae931f43a01/brocolli.jpeg",
            expiry_time="2025-04-24T22:49:22.765Z"
        )
        data = file_obj.to_dict()
        self.assertEqual(data["type"], "file")
        self.assertEqual(data["file"]["url"], "https://s3.us-west-2.amazonaws.com/secure.notion-static.com/9bc6c6e0-32b8-4d55-8c12-3ae931f43a01/brocolli.jpeg")
        self.assertEqual(data["file"]["expiry_time"], "2025-04-24T22:49:22.765Z")
        
        # 测试API上传文件
        file_obj = File.api_uploaded(
            id="43833259-72ae-404e-8441-b6577f3159b4"
        )
        data = file_obj.to_dict()
        self.assertEqual(data["type"], "file_upload")
        self.assertEqual(data["file_upload"]["id"], "43833259-72ae-404e-8441-b6577f3159b4")
        
        # 测试外部文件
        file_obj = File.external(
            url="https://example.com/photo.png"
        )
        data = file_obj.to_dict()
        self.assertEqual(data["type"], "external")
        self.assertEqual(data["external"]["url"], "https://example.com/photo.png")

    def test_file_from_dict(self):
        """测试File对象的反序列化"""
        # 测试Notion托管文件
        data = {
            "type": "file",
            "file": {
                "url": "https://s3.us-west-2.amazonaws.com/secure.notion-static.com/9bc6c6e0-32b8-4d55-8c12-3ae931f43a01/brocolli.jpeg",
                "expiry_time": "2025-04-24T22:49:22.765Z"
            }
        }
        file_obj = File.from_dict(data)
        self.assertEqual(file_obj.type, FileType.FILE)
        self.assertEqual(file_obj.file["url"], "https://s3.us-west-2.amazonaws.com/secure.notion-static.com/9bc6c6e0-32b8-4d55-8c12-3ae931f43a01/brocolli.jpeg")
        self.assertEqual(file_obj.file["expiry_time"], "2025-04-24T22:49:22.765Z")
        
        # 测试API上传文件
        data = {
            "type": "file_upload",
            "file_upload": {
                "id": "43833259-72ae-404e-8441-b6577f3159b4"
            }
        }
        file_obj = File.from_dict(data)
        self.assertEqual(file_obj.type, FileType.FILE_UPLOAD)
        self.assertEqual(file_obj.file_upload["id"], "43833259-72ae-404e-8441-b6577f3159b4")
        
        # 测试外部文件
        data = {
            "type": "external",
            "external": {
                "url": "https://example.com/photo.png"
            }
        }
        file_obj = File.from_dict(data)
        self.assertEqual(file_obj.type, FileType.EXTERNAL)
        self.assertEqual(file_obj.external["url"], "https://example.com/photo.png")

    def test_file_api_examples(self):
        """测试基于Notion API文档的File对象示例"""
        # 示例1: Notion托管文件 (来自 https://developers.notion.com/reference/file-object)
        example1_data = {
            "type": "file",
            "file": {
                "url": "https://s3.us-west-2.amazonaws.com/...",
                "expiry_time": "2025-04-24T22:49:22.765Z"
            }
        }
        
        # 从字典创建对象
        file_obj = File.from_dict(example1_data)
        
        # 验证对象属性
        self.assertEqual(file_obj.type, FileType.FILE)
        self.assertEqual(file_obj.file["url"], "https://s3.us-west-2.amazonaws.com/...")
        self.assertEqual(file_obj.file["expiry_time"], "2025-04-24T22:49:22.765Z")
        
        # 序列化回字典并验证
        serialized_data = file_obj.to_dict()
        self.assertEqual(serialized_data["type"], "file")
        self.assertEqual(serialized_data["file"]["url"], "https://s3.us-west-2.amazonaws.com/...")
        self.assertEqual(serialized_data["file"]["expiry_time"], "2025-04-24T22:49:22.765Z")
        
        # 示例2: API上传文件 (来自 https://developers.notion.com/reference/file-object)
        example2_data = {
            "type": "file_upload",
            "file_upload": {
                "id": "43833259-72ae-404e-8441-b6577f3159b4"
            }
        }
        
        # 从字典创建对象
        file_obj = File.from_dict(example2_data)
        
        # 验证对象属性
        self.assertEqual(file_obj.type, FileType.FILE_UPLOAD)
        self.assertEqual(file_obj.file_upload["id"], "43833259-72ae-404e-8441-b6577f3159b4")
        
        # 序列化回字典并验证
        serialized_data = file_obj.to_dict()
        self.assertEqual(serialized_data["type"], "file_upload")
        self.assertEqual(serialized_data["file_upload"]["id"], "43833259-72ae-404e-8441-b6577f3159b4")
        
        # 示例3: 外部文件 (来自 https://developers.notion.com/reference/file-object)
        example3_data = {
            "type": "external",
            "external": {
                "url": "https://example.com/image.png"
            }
        }
        
        # 从字典创建对象
        file_obj = File.from_dict(example3_data)
        
        # 验证对象属性
        self.assertEqual(file_obj.type, FileType.EXTERNAL)
        self.assertEqual(file_obj.external["url"], "https://example.com/image.png")
        
        # 序列化回字典并验证
        serialized_data = file_obj.to_dict()
        self.assertEqual(serialized_data["type"], "external")
        self.assertEqual(serialized_data["external"]["url"], "https://example.com/image.png")


if __name__ == '__main__':
    unittest.main()