# test_type_objects.py
import unittest
from datetime import datetime
from type_objects import (
    ISO8601DateTime, DateObject, SelectOptionObject, FormulaObject, StatusObject, UniqueIdObject
)


class TestISO8601DateTime(unittest.TestCase):
    """测试ISO8601DateTime工具类"""

    def test_valid_iso8601_dates(self):
        """测试有效的ISO 8601日期格式"""
        valid_dates = [
            "2023-02-07",
            "2023-02-07T10:00:00Z",
            "2023-02-07T10:00:00.000Z",
            "2023-02-07T10:00:00+09:00",
            "2023-02-07T10:00:00.000+09:00"
        ]
        
        for date_str in valid_dates:
            with self.subTest(date_str=date_str):
                self.assertTrue(ISO8601DateTime.is_valid_iso8601(date_str))

    def test_invalid_iso8601_dates(self):
        """测试无效的ISO 8601日期格式"""
        invalid_dates = [
            "2023/02/07",
            "07-02-2023",
            "2023-02-07T10:00:00",  # 缺少时区信息
            "2023-02-07T10:00:00ZZ",
            "not-a-date"
        ]
        
        for date_str in invalid_dates:
            with self.subTest(date_str=date_str):
                self.assertFalse(ISO8601DateTime.is_valid_iso8601(date_str))

    def test_parse_valid_dates(self):
        """测试解析有效的ISO 8601日期"""
        test_cases = [
            ("2023-02-07", datetime(2023, 2, 7)),
            ("2023-02-07T10:00:00Z", datetime(2023, 2, 7, 10, 0, 0)),
            ("2023-02-07T10:00:00+00:00", datetime(2023, 2, 7, 10, 0, 0)),
        ]
        
        for date_str, expected in test_cases:
            with self.subTest(date_str=date_str):
                parsed = ISO8601DateTime.parse(date_str)
                # 比较日期部分（忽略时区信息）
                self.assertEqual(parsed.date(), expected.date())
                if hasattr(expected, 'time') and expected.time() != datetime.min.time():
                    self.assertEqual(parsed.time(), expected.time())

    def test_parse_invalid_dates(self):
        """测试解析无效的ISO 8601日期"""
        invalid_dates = [
            "2023/02/07",
            "not-a-date"
        ]
        
        for date_str in invalid_dates:
            with self.subTest(date_str=date_str):
                with self.assertRaises(ValueError):
                    ISO8601DateTime.parse(date_str)


class TestDateObject(unittest.TestCase):
    """测试DateObject类"""

    def test_create_date_object(self):
        """测试创建DateObject实例"""
        # 测试基本日期
        date_obj = DateObject(start="2023-02-07")
        self.assertEqual(date_obj.start, "2023-02-07")
        self.assertIsNone(date_obj.end)
        self.assertIsNone(date_obj.time_zone)
        
        # 测试完整日期对象
        date_obj = DateObject(
            start="2023-02-07T10:00:00Z",
            end="2023-02-08T18:00:00Z",
            time_zone="America/New_York"
        )
        self.assertEqual(date_obj.start, "2023-02-07T10:00:00Z")
        self.assertEqual(date_obj.end, "2023-02-08T18:00:00Z")
        self.assertEqual(date_obj.time_zone, "America/New_York")

    def test_date_object_validation(self):
        """测试DateObject的日期验证"""
        # 有效日期
        date_obj = DateObject(start="2023-02-07")
        self.assertEqual(date_obj.start, "2023-02-07")
        
        # 无效开始日期应该引发异常
        with self.assertRaises(ValueError):
            DateObject(start="invalid-date")

    def test_date_object_to_dict(self):
        """测试DateObject的序列化"""
        # 测试完整对象
        date_obj = DateObject(
            start="2023-02-07T10:00:00Z",
            end="2023-02-08T18:00:00Z",
            time_zone="America/New_York"
        )
        data = date_obj.to_dict()
        self.assertEqual(data["start"], "2023-02-07T10:00:00Z")
        self.assertEqual(data["end"], "2023-02-08T18:00:00Z")
        self.assertEqual(data["time_zone"], "America/New_York")
        
        # 测试部分对象
        date_obj = DateObject(start="2023-02-07")
        data = date_obj.to_dict()
        self.assertEqual(data["start"], "2023-02-07")
        self.assertIsNone(data["end"])
        self.assertIsNone(data["time_zone"])

    def test_date_object_from_dict(self):
        """测试DateObject的反序列化"""
        # 测试完整数据
        data = {
            "start": "2023-02-07T10:00:00Z",
            "end": "2023-02-08T18:00:00Z",
            "time_zone": "America/New_York"
        }
        date_obj = DateObject.from_dict(data)
        self.assertEqual(date_obj.start, "2023-02-07T10:00:00Z")
        self.assertEqual(date_obj.end, "2023-02-08T18:00:00Z")
        self.assertEqual(date_obj.time_zone, "America/New_York")
        
        # 测试部分数据
        data = {"start": "2023-02-07"}
        date_obj = DateObject.from_dict(data)
        self.assertEqual(date_obj.start, "2023-02-07")
        self.assertIsNone(date_obj.end)
        self.assertIsNone(date_obj.time_zone)

    def test_date_object_for_request(self):
        """测试创建用于请求的DateObject"""
        date_obj = DateObject.for_request("2023-02-07")
        self.assertEqual(date_obj.start, "2023-02-07")
        self.assertIsNone(date_obj.end)
        self.assertIsNone(date_obj.time_zone)

    def test_date_object_api_examples(self):
        """测试基于Notion API文档的DateObject示例"""
        # 示例1: POST请求示例 (来自 https://developers.notion.com/reference/page-property-values#date)
        post_example_data = {
            "date": {
                "start": "2023-02-23"
            }
        }
        
        # 从字典创建对象
        date_obj = DateObject.from_dict(post_example_data["date"])
        
        # 验证对象属性
        self.assertEqual(date_obj.start, "2023-02-23")
        self.assertIsNone(date_obj.end)
        self.assertIsNone(date_obj.time_zone)
        
        # 测试序列化
        serialized_data = date_obj.to_dict()
        self.assertEqual(serialized_data["start"], "2023-02-23")
        self.assertIsNone(serialized_data["end"])
        self.assertIsNone(serialized_data["time_zone"])
        
        # 示例2: GET响应示例 (来自 https://developers.notion.com/reference/page-property-values#date)
        get_example_data = {
            "date": {
                "start": "2023-02-07",
                "end": None,
                "time_zone": None
            }
        }
        
        # 从字典创建对象
        date_obj = DateObject.from_dict(get_example_data["date"])
        
        # 验证对象属性
        self.assertEqual(date_obj.start, "2023-02-07")
        self.assertIsNone(date_obj.end)
        self.assertIsNone(date_obj.time_zone)
        
        # 测试序列化
        serialized_data = date_obj.to_dict()
        self.assertEqual(serialized_data["start"], "2023-02-07")
        self.assertIsNone(serialized_data["end"])
        self.assertIsNone(serialized_data["time_zone"])



class TestSelectOptionObject(unittest.TestCase):
    """测试SelectOptionObject类"""

    def test_create_select_option_object(self):
        """测试创建SelectOptionObject实例"""
        option_obj = SelectOptionObject(
            id="ed1a7586-3624-4f40-84d0-34f18c9a003f",
            name="High Priority",
            color="red"
        )
        self.assertEqual(option_obj.id, "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(option_obj.name, "High Priority")
        self.assertEqual(option_obj.color, "red")

    def test_select_option_object_to_dict(self):
        """测试SelectOptionObject的序列化"""
        # 测试完整选项
        option_obj = SelectOptionObject(
            id="ed1a7586-3624-4f40-84d0-34f18c9a003f",
            name="High Priority",
            color="red"
        )
        data = option_obj.to_dict()
        self.assertEqual(data["id"], "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(data["name"], "High Priority")
        self.assertEqual(data["color"], "red")
        
        # 测试部分选项
        option_obj = SelectOptionObject(name="Option Name")
        data = option_obj.to_dict()
        self.assertNotIn("id", data)
        self.assertEqual(data["name"], "Option Name")
        self.assertNotIn("color", data)

    def test_select_option_object_from_dict(self):
        """测试SelectOptionObject的反序列化"""
        # 测试完整数据
        data = {
            "id": "ed1a7586-3624-4f40-84d0-34f18c9a003f",
            "name": "High Priority",
            "color": "red"
        }
        option_obj = SelectOptionObject.from_dict(data)
        self.assertEqual(option_obj.id, "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(option_obj.name, "High Priority")
        self.assertEqual(option_obj.color, "red")
        
        # 测试部分数据
        data = {"name": "Option Name"}
        option_obj = SelectOptionObject.from_dict(data)
        self.assertIsNone(option_obj.id)
        self.assertEqual(option_obj.name, "Option Name")
        self.assertIsNone(option_obj.color)

    def test_select_option_object_api_examples(self):
        """测试基于Notion API文档的SelectOptionObject示例"""
        # 示例: Select选项示例 (来自 https://developers.notion.com/reference/page-property-values#select)
        select_example_data = {
            "id": "ed1a7586-3624-4f40-84d0-34f18c9a003f",
            "name": "High Priority",
            "color": "red"
        }
        
        # 从字典创建对象
        option_obj = SelectOptionObject.from_dict(select_example_data)
        
        # 验证对象属性
        self.assertEqual(option_obj.id, "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(option_obj.name, "High Priority")
        self.assertEqual(option_obj.color, "red")
        
        # 测试序列化
        serialized_data = option_obj.to_dict()
        self.assertEqual(serialized_data["id"], "ed1a7586-3624-4f40-84d0-34f18c9a003f")
        self.assertEqual(serialized_data["name"], "High Priority")
        self.assertEqual(serialized_data["color"], "red")
        
        # 示例: Multi-select选项示例 (来自 https://developers.notion.com/reference/page-property-values#multi-select)
        multi_select_example_data = {
            "id": "38603c02-4b5d-4075-93be-0eee79c1cf5f",
            "name": "Engineering",
            "color": "blue"
        }
        
        # 从字典创建对象
        option_obj = SelectOptionObject.from_dict(multi_select_example_data)
        
        # 验证对象属性
        self.assertEqual(option_obj.id, "38603c02-4b5d-4075-93be-0eee79c1cf5f")
        self.assertEqual(option_obj.name, "Engineering")
        self.assertEqual(option_obj.color, "blue")
        
        # 测试序列化
        serialized_data = option_obj.to_dict()
        self.assertEqual(serialized_data["id"], "38603c02-4b5d-4075-93be-0eee79c1cf5f")
        self.assertEqual(serialized_data["name"], "Engineering")
        self.assertEqual(serialized_data["color"], "blue")


class TestFormulaObject(unittest.TestCase):
    """测试FormulaObject类"""

    def test_create_formula_object(self):
        """测试创建FormulaObject实例"""
        # 测试数字公式
        formula_obj = FormulaObject(type="number", number=42)
        self.assertEqual(formula_obj.type, "number")
        self.assertEqual(formula_obj.number, 42)
        
        # 测试日期公式
        date_obj = DateObject(start="2023-02-07")
        formula_obj = FormulaObject(type="date", date=date_obj)
        self.assertEqual(formula_obj.type, "date")
        self.assertEqual(formula_obj.date.start, "2023-02-07")

    def test_formula_object_to_dict(self):
        """测试FormulaObject的序列化"""
        # 测试数字公式
        formula_obj = FormulaObject(type="number", number=56)
        data = formula_obj.to_dict()
        self.assertEqual(data["type"], "number")
        self.assertEqual(data["number"], 56)
        
        # 测试日期公式
        date_obj = DateObject(start="2023-02-07")
        formula_obj = FormulaObject(type="date", date=date_obj)
        data = formula_obj.to_dict()
        self.assertEqual(data["type"], "date")
        self.assertEqual(data["date"]["start"], "2023-02-07")

    def test_formula_object_from_dict(self):
        """测试FormulaObject的反序列化"""
        # 测试数字公式
        data = {"type": "number", "number": 56}
        formula_obj = FormulaObject.from_dict(data)
        self.assertEqual(formula_obj.type, "number")
        self.assertEqual(formula_obj.number, 56)
        
        # 测试日期公式
        data = {
            "type": "date",
            "date": {
                "start": "2023-02-07",
                "end": None,
                "time_zone": None
            }
        }
        formula_obj = FormulaObject.from_dict(data)
        self.assertEqual(formula_obj.type, "date")
        self.assertEqual(formula_obj.date.start, "2023-02-07")

    def test_formula_object_api_examples(self):
        """测试基于Notion API文档的FormulaObject示例"""
        # 示例: Formula示例 (来自 https://developers.notion.com/reference/page-property-values#formula)
        formula_example_data = {
            "formula": {
                "type": "number",
                "number": 56
            }
        }
        
        # 从字典创建对象
        formula_obj = FormulaObject.from_dict(formula_example_data["formula"])
        
        # 验证对象属性
        self.assertEqual(formula_obj.type, "number")
        self.assertEqual(formula_obj.number, 56)
        
        # 测试序列化
        serialized_data = formula_obj.to_dict()
        self.assertEqual(serialized_data["type"], "number")
        self.assertEqual(serialized_data["number"], 56)


class TestStatusObject(unittest.TestCase):
    """测试StatusObject类"""

    def test_create_status_object(self):
        """测试创建StatusObject实例"""
        status_obj = StatusObject(
            id="12345678-1234-1234-1234-123456789012",
            name="In progress",
            color="blue"
        )
        self.assertEqual(status_obj.id, "12345678-1234-1234-1234-123456789012")
        self.assertEqual(status_obj.name, "In progress")
        self.assertEqual(status_obj.color, "blue")

    def test_status_object_to_dict(self):
        """测试StatusObject的序列化"""
        status_obj = StatusObject(
            id="12345678-1234-1234-1234-123456789012",
            name="In progress",
            color="blue"
        )
        data = status_obj.to_dict()
        self.assertEqual(data["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(data["name"], "In progress")
        self.assertEqual(data["color"], "blue")

    def test_status_object_from_dict(self):
        """测试StatusObject的反序列化"""
        data = {
            "id": "12345678-1234-1234-1234-123456789012",
            "name": "In progress",
            "color": "blue"
        }
        status_obj = StatusObject.from_dict(data)
        self.assertEqual(status_obj.id, "12345678-1234-1234-1234-123456789012")
        self.assertEqual(status_obj.name, "In progress")
        self.assertEqual(status_obj.color, "blue")

    def test_status_object_api_examples(self):
        """测试基于Notion API文档的StatusObject示例"""
        # 示例: Status示例 (来自 https://developers.notion.com/reference/page-property-values#status)
        status_example_data = {
            "id": "12345678-1234-1234-1234-123456789012",
            "name": "In progress",
            "color": "blue"
        }
        
        # 从字典创建对象
        status_obj = StatusObject.from_dict(status_example_data)
        
        # 验证对象属性
        self.assertEqual(status_obj.id, "12345678-1234-1234-1234-123456789012")
        self.assertEqual(status_obj.name, "In progress")
        self.assertEqual(status_obj.color, "blue")
        
        # 测试序列化
        serialized_data = status_obj.to_dict()
        self.assertEqual(serialized_data["id"], "12345678-1234-1234-1234-123456789012")
        self.assertEqual(serialized_data["name"], "In progress")
        self.assertEqual(serialized_data["color"], "blue")


class TestUniqueIdObject(unittest.TestCase):
    """测试UniqueIdObject类"""

    def test_create_unique_id_object(self):
        """测试创建UniqueIdObject实例"""
        # 测试带前缀的唯一ID
        unique_id_obj = UniqueIdObject(prefix="TASK", number=123)
        self.assertEqual(unique_id_obj.prefix, "TASK")
        self.assertEqual(unique_id_obj.number, 123)
        
        # 测试不带前缀的唯一ID
        unique_id_obj = UniqueIdObject(number=456)
        self.assertIsNone(unique_id_obj.prefix)
        self.assertEqual(unique_id_obj.number, 456)

    def test_unique_id_object_to_dict(self):
        """测试UniqueIdObject的序列化"""
        # 测试带前缀的唯一ID
        unique_id_obj = UniqueIdObject(prefix="TASK", number=123)
        data = unique_id_obj.to_dict()
        self.assertEqual(data["prefix"], "TASK")
        self.assertEqual(data["number"], 123)
        
        # 测试不带前缀的唯一ID
        unique_id_obj = UniqueIdObject(number=456)
        data = unique_id_obj.to_dict()
        self.assertNotIn("prefix", data)
        self.assertEqual(data["number"], 456)

    def test_unique_id_object_from_dict(self):
        """测试UniqueIdObject的反序列化"""
        # 测试带前缀的数据
        data = {"prefix": "TASK", "number": 123}
        unique_id_obj = UniqueIdObject.from_dict(data)
        self.assertEqual(unique_id_obj.prefix, "TASK")
        self.assertEqual(unique_id_obj.number, 123)
        
        # 测试不带前缀的数据
        data = {"number": 456}
        unique_id_obj = UniqueIdObject.from_dict(data)
        self.assertIsNone(unique_id_obj.prefix)
        self.assertEqual(unique_id_obj.number, 456)

    def test_unique_id_object_api_examples(self):
        """测试基于Notion API文档的UniqueIdObject示例"""
        # 示例: Unique ID示例 (来自 https://developers.notion.com/reference/page-property-values#unique-id)
        unique_id_example_data = {
            "unique_id": {
                "prefix": "TASK",
                "number": 123
            }
        }
        
        # 从字典创建对象
        unique_id_obj = UniqueIdObject.from_dict(unique_id_example_data["unique_id"])
        
        # 验证对象属性
        self.assertEqual(unique_id_obj.prefix, "TASK")
        self.assertEqual(unique_id_obj.number, 123)
        
        # 测试序列化
        serialized_data = unique_id_obj.to_dict()
        self.assertEqual(serialized_data["prefix"], "TASK")
        self.assertEqual(serialized_data["number"], 123)


if __name__ == '__main__':
    unittest.main()