# test_user.py
import unittest
from user import User, UserType

class TestUser(unittest.TestCase):
    """测试User类"""
    
    def test_user_creation(self):
        """测试User基本创建"""
        user = User(
            id="test-user-id",
            name="Test User"
        )
        self.assertEqual(user.id, "test-user-id")
        self.assertEqual(user.name, "Test User")
        self.assertEqual(user.object, "user")
        
    def test_user_with_type(self):
        """测试包含类型的User创建"""
        user = User(
            id="test-person-id",
            name="Person User",
            type=UserType.PERSON
        )
        self.assertEqual(user.type, UserType.PERSON)
        
        bot_user = User(
            id="test-bot-id",
            name="Bot User",
            type=UserType.BOT
        )
        self.assertEqual(bot_user.type, UserType.BOT)
        
    def test_user_to_dict(self):
        """测试User转换为字典"""
        user = User(
            id="test-user-id",
            name="Test User",
            type=UserType.PERSON,
            avatar_url="https://example.com/avatar.jpg",
            person={
                "email": "test@example.com"
            }
        )
        result = user.to_dict()
        self.assertEqual(result["id"], "test-user-id")
        self.assertEqual(result["name"], "Test User")
        self.assertEqual(result["type"], UserType.PERSON)
        self.assertEqual(result["avatar_url"], "https://example.com/avatar.jpg")
        self.assertIn("person", result)
        
    def test_user_from_dict(self):
        """测试从字典创建User"""
        data = {
            "object": "user",
            "id": "test-user-id",
            "name": "Test User",
            "type": "bot",
            "avatar_url": "https://example.com/avatar.jpg",
            "bot": {
                "owner": {
                    "type": "workspace",
                    "workspace": True
                }
            }
        }
        user = User.from_dict(data)
        self.assertEqual(user.id, "test-user-id")
        self.assertEqual(user.name, "Test User")
        self.assertEqual(user.type, "bot")
        self.assertEqual(user.avatar_url, "https://example.com/avatar.jpg")
        self.assertIsNotNone(user.bot)
        
    def test_user_with_none_values(self):
        """测试User使用None值创建"""
        user = User()
        self.assertEqual(user.id, "")
        self.assertIsNone(user.type)
        self.assertIsNone(user.name)
        self.assertIsNone(user.avatar_url)
        
    def test_user_to_dict_with_none_values(self):
        """测试User转换为字典时处理None值"""
        user = User(id="test-id", name="Test User")
        result = user.to_dict()
        self.assertEqual(result["id"], "test-id")
        self.assertEqual(result["name"], "Test User")
        self.assertNotIn("type", result)
        self.assertNotIn("avatar_url", result)
        self.assertNotIn("person", result)
        self.assertNotIn("bot", result)

class TestUserType(unittest.TestCase):
    """测试UserType常量类"""
    
    def test_user_type_values(self):
        """测试UserType常量值"""
        self.assertEqual(UserType.PERSON, "person")
        self.assertEqual(UserType.BOT, "bot")

if __name__ == '__main__':
    unittest.main()