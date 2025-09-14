# test_icon.py
import unittest
from icon import Icon, IconType, CustomEmoji


class TestCustomEmoji(unittest.TestCase):
    """测试CustomEmoji类"""

    def test_create_custom_emoji(self):
        """测试创建CustomEmoji实例"""
        custom_emoji = CustomEmoji(
            id="45ce454c-d427-4f53-9489-e5d0f3d1db6b",
            name="bufo",
            url="https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
        )
        self.assertEqual(custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(custom_emoji.name, "bufo")
        self.assertEqual(custom_emoji.url, "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")

    def test_custom_emoji_to_dict(self):
        """测试CustomEmoji对象的序列化"""
        # 测试完整对象
        custom_emoji = CustomEmoji(
            id="45ce454c-d427-4f53-9489-e5d0f3d1db6b",
            name="bufo",
            url="https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
        )
        data = custom_emoji.to_dict()
        self.assertEqual(data["id"], "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(data["name"], "bufo")
        self.assertEqual(data["url"], "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")
        
        # 测试部分对象
        custom_emoji = CustomEmoji(id="45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        data = custom_emoji.to_dict()
        self.assertEqual(data["id"], "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertNotIn("name", data)
        self.assertNotIn("url", data)

    def test_custom_emoji_from_dict(self):
        """测试CustomEmoji对象的反序列化"""
        # 测试完整数据
        data = {
            "id": "45ce454c-d427-4f53-9489-e5d0f3d1db6b",
            "name": "bufo",
            "url": "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
        }
        custom_emoji = CustomEmoji.from_dict(data)
        self.assertEqual(custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(custom_emoji.name, "bufo")
        self.assertEqual(custom_emoji.url, "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")
        
        # 测试部分数据
        data = {"id": "45ce454c-d427-4f53-9489-e5d0f3d1db6b"}
        custom_emoji = CustomEmoji.from_dict(data)
        self.assertEqual(custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertIsNone(custom_emoji.name)
        self.assertIsNone(custom_emoji.url)


class TestIcon(unittest.TestCase):
    """测试Icon类"""

    def test_create_emoji_icon(self):
        """测试创建标准emoji图标对象"""
        icon = Icon.emoji_icon(emoji="😻")
        self.assertEqual(icon.type, IconType.EMOJI)
        self.assertEqual(icon.emoji, "😻")
        self.assertIsNone(icon.custom_emoji)

    def test_create_custom_emoji_icon(self):
        """测试创建自定义emoji图标对象"""
        icon = Icon.custom_emoji_icon(
            id="45ce454c-d427-4f53-9489-e5d0f3d1db6b",
            name="bufo",
            url="https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
        )
        self.assertEqual(icon.type, IconType.CUSTOM_EMOJI)
        self.assertIsNone(icon.emoji)
        self.assertIsNotNone(icon.custom_emoji)
        self.assertEqual(icon.custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(icon.custom_emoji.name, "bufo")
        self.assertEqual(icon.custom_emoji.url, "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")

    def test_icon_to_dict(self):
        """测试Icon对象的序列化"""
        # 测试标准emoji图标
        icon = Icon.emoji_icon(emoji="😻")
        data = icon.to_dict()
        self.assertEqual(data["type"], "emoji")
        self.assertEqual(data["emoji"], "😻")
        
        # 测试自定义emoji图标
        icon = Icon.custom_emoji_icon(
            id="45ce454c-d427-4f53-9489-e5d0f3d1db6b",
            name="bufo",
            url="https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
        )
        data = icon.to_dict()
        self.assertEqual(data["type"], "custom_emoji")
        self.assertEqual(data["custom_emoji"]["id"], "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(data["custom_emoji"]["name"], "bufo")
        self.assertEqual(data["custom_emoji"]["url"], "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")

    def test_icon_from_dict(self):
        """测试Icon对象的反序列化"""
        # 测试标准emoji图标
        data = {
            "type": "emoji",
            "emoji": "😻"
        }
        icon = Icon.from_dict(data)
        self.assertEqual(icon.type, IconType.EMOJI)
        self.assertEqual(icon.emoji, "😻")
        self.assertIsNone(icon.custom_emoji)
        
        # 测试自定义emoji图标
        data = {
            "type": "custom_emoji",
            "custom_emoji": {
                "id": "45ce454c-d427-4f53-9489-e5d0f3d1db6b",
                "name": "bufo",
                "url": "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
            }
        }
        icon = Icon.from_dict(data)
        self.assertEqual(icon.type, IconType.CUSTOM_EMOJI)
        self.assertIsNone(icon.emoji)
        self.assertIsNotNone(icon.custom_emoji)
        self.assertEqual(icon.custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(icon.custom_emoji.name, "bufo")
        self.assertEqual(icon.custom_emoji.url, "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")

    def test_icon_api_examples(self):
        """测试基于Notion API文档的Icon对象示例"""
        # 示例1: 标准emoji图标 (来自 https://developers.notion.com/reference/emoji-object)
        example1_data = {
            "type": "emoji",
            "emoji": "😻"
        }
        
        # 从字典创建对象
        icon = Icon.from_dict(example1_data)
        
        # 验证对象属性
        self.assertEqual(icon.type, IconType.EMOJI)
        self.assertEqual(icon.emoji, "😻")
        self.assertIsNone(icon.custom_emoji)
        
        # 序列化回字典并验证
        serialized_data = icon.to_dict()
        self.assertEqual(serialized_data["type"], "emoji")
        self.assertEqual(serialized_data["emoji"], "😻")
        
        # 示例2: 页面图标中的自定义emoji (来自 https://developers.notion.com/reference/emoji-object)
        example2_data = {
            "icon": {
                "type": "custom_emoji",
                "custom_emoji": {
                    "id": "45ce454c-d427-4f53-9489-e5d0f3d1db6b",
                    "name": "bufo",
                    "url": "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
                }
            }
        }
        
        # 从字典创建对象
        icon = Icon.from_dict(example2_data["icon"])
        
        # 验证对象属性
        self.assertEqual(icon.type, IconType.CUSTOM_EMOJI)
        self.assertIsNone(icon.emoji)
        self.assertIsNotNone(icon.custom_emoji)
        self.assertEqual(icon.custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(icon.custom_emoji.name, "bufo")
        self.assertEqual(icon.custom_emoji.url, "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")
        
        # 序列化回字典并验证
        serialized_data = icon.to_dict()
        self.assertEqual(serialized_data["type"], "custom_emoji")
        self.assertEqual(serialized_data["custom_emoji"]["id"], "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(serialized_data["custom_emoji"]["name"], "bufo")
        self.assertEqual(serialized_data["custom_emoji"]["url"], "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")
        
        # 示例3: 内联自定义emoji响应 (来自 https://developers.notion.com/reference/emoji-object)
        example3_data = {
            "type": "mention",
            "mention": {
                "type": "custom_emoji",
                "custom_emoji": {
                    "id": "45ce454c-d427-4f53-9489-e5d0f3d1db6b",
                    "name": "bufo",
                    "url": "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png"
                }
            }
        }
        
        # 注意：这个示例实际上是一个mention对象，不是直接的icon对象
        # 我们只测试custom_emoji部分
        custom_emoji_data = example3_data["mention"]["custom_emoji"]
        custom_emoji = CustomEmoji.from_dict(custom_emoji_data)
        
        # 验证对象属性
        self.assertEqual(custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(custom_emoji.name, "bufo")
        self.assertEqual(custom_emoji.url, "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")
        
        # 序列化回字典并验证
        serialized_data = custom_emoji.to_dict()
        self.assertEqual(serialized_data["id"], "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertEqual(serialized_data["name"], "bufo")
        self.assertEqual(serialized_data["url"], "https://s3-us-west-2.amazonaws.com/public.notion-static.com/865e85fc-7442-44d3-b323-9b03a2111720/3c6796979c50f4aa.png")
        
        # 示例4: 设置页面图标为自定义emoji (来自 https://developers.notion.com/reference/emoji-object)
        example4_data = {
            "icon": {
                "type": "custom_emoji",
                "custom_emoji": {
                    "id": "45ce454c-d427-4f53-9489-e5d0f3d1db6b"
                }
            }
        }
        
        # 从字典创建对象
        icon = Icon.from_dict(example4_data["icon"])
        
        # 验证对象属性
        self.assertEqual(icon.type, IconType.CUSTOM_EMOJI)
        self.assertIsNone(icon.emoji)
        self.assertIsNotNone(icon.custom_emoji)
        self.assertEqual(icon.custom_emoji.id, "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertIsNone(icon.custom_emoji.name)
        self.assertIsNone(icon.custom_emoji.url)
        
        # 序列化回字典并验证
        serialized_data = icon.to_dict()
        self.assertEqual(serialized_data["type"], "custom_emoji")
        self.assertEqual(serialized_data["custom_emoji"]["id"], "45ce454c-d427-4f53-9489-e5d0f3d1db6b")
        self.assertNotIn("name", serialized_data["custom_emoji"])
        self.assertNotIn("url", serialized_data["custom_emoji"])
        
        # 示例5: 通过Create a page endpoint设置页面图标 (来自 https://developers.notion.com/reference/emoji-object)
        example5_data = {
            "icon": {
                "type": "emoji",
                "emoji": "🥑"
            }
        }
        
        # 从字典创建对象
        icon = Icon.from_dict(example5_data["icon"])
        
        # 验证对象属性
        self.assertEqual(icon.type, IconType.EMOJI)
        self.assertEqual(icon.emoji, "🥑")
        self.assertIsNone(icon.custom_emoji)
        
        # 序列化回字典并验证
        serialized_data = icon.to_dict()
        self.assertEqual(serialized_data["type"], "emoji")
        self.assertEqual(serialized_data["emoji"], "🥑")
        
        # 示例6: 通过Update page endpoint设置页面图标 (来自 https://developers.notion.com/reference/emoji-object)
        example6_data = {
            "icon": {
                "type": "emoji",
                "emoji": "🥨"
            }
        }
        
        # 从字典创建对象
        icon = Icon.from_dict(example6_data["icon"])
        
        # 验证对象属性
        self.assertEqual(icon.type, IconType.EMOJI)
        self.assertEqual(icon.emoji, "🥨")
        self.assertIsNone(icon.custom_emoji)
        
        # 序列化回字典并验证
        serialized_data = icon.to_dict()
        self.assertEqual(serialized_data["type"], "emoji")
        self.assertEqual(serialized_data["emoji"], "🥨")


if __name__ == '__main__':
    unittest.main()