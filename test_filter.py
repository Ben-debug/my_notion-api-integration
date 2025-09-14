# test_filter.py
"""测试Filter对象类"""
import unittest
from filter import Filter, FilterConditionType


class TestFilter(unittest.TestCase):
    """测试Filter对象类"""
    
    def test_property_filter_creation(self):
        """测试属性过滤器创建"""
        # 创建一个简单的属性过滤器
        filter_obj = Filter.property_filter(
            property_name="Name",
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        
        # 验证过滤器属性
        self.assertEqual(filter_obj.property_name, "Name")
        self.assertEqual(filter_obj.condition_type, FilterConditionType.TITLE)
        self.assertEqual(filter_obj.condition_value, {"contains": "Test"})
        
        # 验证转换为字典
        filter_dict = filter_obj.to_dict()
        expected_dict = {
            "property": "Name",
            "title": {"contains": "Test"}
        }
        self.assertEqual(filter_dict, expected_dict)
    
    def test_and_compound_filter_creation(self):
        """测试AND复合过滤器创建"""
        # 创建子过滤器
        filter1 = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": True}
        )
        
        filter2 = Filter.property_filter(
            property_name="Name",
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        
        # 创建AND复合过滤器
        compound_filter = Filter.and_filter([filter1, filter2])
        
        # 验证过滤器属性
        self.assertIsNone(compound_filter.property_name)
        self.assertIsNone(compound_filter.condition_type)
        self.assertIsNotNone(compound_filter.and_filters)
        self.assertEqual(len(compound_filter.and_filters), 2)
        
        # 验证转换为字典
        filter_dict = compound_filter.to_dict()
        expected_dict = {
            "and": [
                {
                    "property": "Done",
                    "checkbox": {"equals": True}
                },
                {
                    "property": "Name",
                    "title": {"contains": "Test"}
                }
            ]
        }
        self.assertEqual(filter_dict, expected_dict)
    
    def test_or_compound_filter_creation(self):
        """测试OR复合过滤器创建"""
        # 创建子过滤器
        filter1 = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.RICH_TEXT,
            condition_value={"contains": "A"}
        )
        
        filter2 = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.RICH_TEXT,
            condition_value={"contains": "B"}
        )
        
        # 创建OR复合过滤器
        compound_filter = Filter.or_filter([filter1, filter2])
        
        # 验证过滤器属性
        self.assertIsNone(compound_filter.property_name)
        self.assertIsNone(compound_filter.condition_type)
        self.assertIsNotNone(compound_filter.or_filters)
        self.assertEqual(len(compound_filter.or_filters), 2)
        
        # 验证转换为字典
        filter_dict = compound_filter.to_dict()
        expected_dict = {
            "or": [
                {
                    "property": "Tags",
                    "rich_text": {"contains": "A"}
                },
                {
                    "property": "Tags",
                    "rich_text": {"contains": "B"}
                }
            ]
        }
        self.assertEqual(filter_dict, expected_dict)
    
    def test_nested_compound_filter_creation(self):
        """测试嵌套复合过滤器创建"""
        # 创建基础过滤器
        done_filter = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": True}
        )
        
        tag_a_filter = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.RICH_TEXT,
            condition_value={"contains": "A"}
        )
        
        tag_b_filter = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.RICH_TEXT,
            condition_value={"contains": "B"}
        )
        
        # 创建OR过滤器
        or_filter = Filter.or_filter([tag_a_filter, tag_b_filter])
        
        # 创建AND过滤器包含done_filter和or_filter
        and_filter = Filter.and_filter([done_filter, or_filter])
        
        # 验证转换为字典
        filter_dict = and_filter.to_dict()
        expected_dict = {
            "and": [
                {
                    "property": "Done",
                    "checkbox": {"equals": True}
                },
                {
                    "or": [
                        {
                            "property": "Tags",
                            "rich_text": {"contains": "A"}
                        },
                        {
                            "property": "Tags",
                            "rich_text": {"contains": "B"}
                        }
                    ]
                }
            ]
        }
        self.assertEqual(filter_dict, expected_dict)
    
    def test_from_dict_property_filter(self):
        """测试从字典创建属性过滤器"""
        filter_dict = {
            "property": "Name",
            "title": {"contains": "Test"}
        }
        
        filter_obj = Filter.from_dict(filter_dict)
        
        self.assertEqual(filter_obj.property_name, "Name")
        self.assertEqual(filter_obj.condition_type, FilterConditionType.TITLE)
        self.assertEqual(filter_obj.condition_value, {"contains": "Test"})
    
    def test_from_dict_and_compound_filter(self):
        """测试从字典创建AND复合过滤器"""
        filter_dict = {
            "and": [
                {
                    "property": "Done",
                    "checkbox": {"equals": True}
                },
                {
                    "property": "Name",
                    "title": {"contains": "Test"}
                }
            ]
        }
        
        filter_obj = Filter.from_dict(filter_dict)
        
        self.assertIsNotNone(filter_obj.and_filters)
        self.assertEqual(len(filter_obj.and_filters), 2)
        
        # 验证第一个子过滤器
        first_filter = filter_obj.and_filters[0]
        self.assertEqual(first_filter.property_name, "Done")
        self.assertEqual(first_filter.condition_type, FilterConditionType.CHECKBOX)
        self.assertEqual(first_filter.condition_value, {"equals": True})
        
        # 验证第二个子过滤器
        second_filter = filter_obj.and_filters[1]
        self.assertEqual(second_filter.property_name, "Name")
        self.assertEqual(second_filter.condition_type, FilterConditionType.TITLE)
        self.assertEqual(second_filter.condition_value, {"contains": "Test"})
    
    def test_from_dict_or_compound_filter(self):
        """测试从字典创建OR复合过滤器"""
        filter_dict = {
            "or": [
                {
                    "property": "Tags",
                    "rich_text": {"contains": "A"}
                },
                {
                    "property": "Tags",
                    "rich_text": {"contains": "B"}
                }
            ]
        }
        
        filter_obj = Filter.from_dict(filter_dict)
        
        self.assertIsNotNone(filter_obj.or_filters)
        self.assertEqual(len(filter_obj.or_filters), 2)
        
        # 验证第一个子过滤器
        first_filter = filter_obj.or_filters[0]
        self.assertEqual(first_filter.property_name, "Tags")
        self.assertEqual(first_filter.condition_type, FilterConditionType.RICH_TEXT)
        self.assertEqual(first_filter.condition_value, {"contains": "A"})
        
        # 验证第二个子过滤器
        second_filter = filter_obj.or_filters[1]
        self.assertEqual(second_filter.property_name, "Tags")
        self.assertEqual(second_filter.condition_type, FilterConditionType.RICH_TEXT)
        self.assertEqual(second_filter.condition_value, {"contains": "B"})
    
    def test_validation_valid_filters(self):
        """测试有效过滤器的验证"""
        # 测试属性过滤器
        property_filter = Filter.property_filter(
            property_name="Name",
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        # 不应该抛出异常
        property_filter.validate()
        
        # 测试AND复合过滤器
        filter1 = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": True}
        )
        and_filter = Filter.and_filter([filter1])
        # 不应该抛出异常
        and_filter.validate()
        
        # 测试OR复合过滤器
        filter2 = Filter.property_filter(
            property_name="Name",
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        or_filter = Filter.or_filter([filter2])
        # 不应该抛出异常
        or_filter.validate()
    
    def test_validation_invalid_filters(self):
        """测试无效过滤器的验证"""
        # 测试既不是复合过滤器也不是属性过滤器的情况
        invalid_filter = Filter()
        with self.assertRaises(ValueError):
            invalid_filter.validate()
        
        # 测试同时是复合过滤器和属性过滤器的情况
        filter1 = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": True}
        )
        invalid_filter = Filter(and_filters=[filter1], property_name="Name", condition_type=FilterConditionType.TITLE)
        with self.assertRaises(ValueError):
            invalid_filter.validate()
    
    def test_api_compliance_validation(self):
        """测试API合规性验证"""
        # 测试有效的属性过滤器
        valid_filter = Filter.property_filter(
            property_name="Name",
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        # 不应该抛出异常
        valid_filter.validate_api_compliance()
        
        # 测试有效的复合过滤器
        filter1 = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": True}
        )
        filter2 = Filter.property_filter(
            property_name="Name",
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        compound_filter = Filter.and_filter([filter1, filter2])
        # 不应该抛出异常
        compound_filter.validate_api_compliance()
        
        # 测试无效的属性过滤器（缺少属性名）
        invalid_filter = Filter(
            property_name=None,
            condition_type=FilterConditionType.TITLE,
            condition_value={"contains": "Test"}
        )
        with self.assertRaises(ValueError):
            invalid_filter.validate_api_compliance()
    
    def test_checkbox_condition_validation(self):
        """测试checkbox条件验证"""
        # 有效的checkbox过滤器
        valid_filter = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": True}
        )
        # 不应该抛出异常
        valid_filter.validate_api_compliance()
        
        # 无效的字段
        invalid_filter = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"invalid_field": True}
        )
        with self.assertRaises(ValueError):
            invalid_filter.validate_api_compliance()
        
        # 无效的值类型
        invalid_filter2 = Filter.property_filter(
            property_name="Done",
            condition_type=FilterConditionType.CHECKBOX,
            condition_value={"equals": "not_boolean"}
        )
        with self.assertRaises(ValueError):
            invalid_filter2.validate_api_compliance()
    
    def test_date_condition_validation(self):
        """测试date条件验证"""
        # 有效的date过滤器
        valid_filter = Filter.property_filter(
            property_name="Date",
            condition_type=FilterConditionType.DATE,
            condition_value={"equals": "2023-01-01"}
        )
        # 不应该抛出异常
        valid_filter.validate_api_compliance()
        
        # 有效的空对象字段
        valid_filter2 = Filter.property_filter(
            property_name="Date",
            condition_type=FilterConditionType.DATE,
            condition_value={"this_week": {}}
        )
        # 不应该抛出异常
        valid_filter2.validate_api_compliance()
        
        # 无效的字段
        invalid_filter = Filter.property_filter(
            property_name="Date",
            condition_type=FilterConditionType.DATE,
            condition_value={"invalid_field": "2023-01-01"}
        )
        with self.assertRaises(ValueError):
            invalid_filter.validate_api_compliance()
        
        # 无效的布尔字段值
        invalid_filter2 = Filter.property_filter(
            property_name="Date",
            condition_type=FilterConditionType.DATE,
            condition_value={"is_empty": False}
        )
        with self.assertRaises(ValueError):
            invalid_filter2.validate_api_compliance()
        
        # 无效的空对象字段值
        invalid_filter3 = Filter.property_filter(
            property_name="Date",
            condition_type=FilterConditionType.DATE,
            condition_value={"this_week": {"invalid": "value"}}
        )
        with self.assertRaises(ValueError):
            invalid_filter3.validate_api_compliance()
    
    def test_files_condition_validation(self):
        """测试files条件验证"""
        # 有效的files过滤器
        valid_filter = Filter.property_filter(
            property_name="Attachments",
            condition_type=FilterConditionType.FILES,
            condition_value={"is_not_empty": True}
        )
        # 不应该抛出异常
        valid_filter.validate_api_compliance()
        
        # 无效的字段
        invalid_filter = Filter.property_filter(
            property_name="Attachments",
            condition_type=FilterConditionType.FILES,
            condition_value={"invalid_field": True}
        )
        with self.assertRaises(ValueError):
            invalid_filter.validate_api_compliance()
        
        # 无效的值
        invalid_filter2 = Filter.property_filter(
            property_name="Attachments",
            condition_type=FilterConditionType.FILES,
            condition_value={"is_empty": False}
        )
        with self.assertRaises(ValueError):
            invalid_filter2.validate_api_compliance()
    
    def test_multi_select_condition_validation(self):
        """测试multi_select条件验证"""
        # 有效的multi_select过滤器
        valid_filter = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.MULTI_SELECT,
            condition_value={"contains": "Important"}
        )
        # 不应该抛出异常
        valid_filter.validate_api_compliance()
        
        # 有效的布尔字段
        valid_filter2 = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.MULTI_SELECT,
            condition_value={"is_empty": True}
        )
        # 不应该抛出异常
        valid_filter2.validate_api_compliance()
        
        # 无效的字段
        invalid_filter = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.MULTI_SELECT,
            condition_value={"invalid_field": "Value"}
        )
        with self.assertRaises(ValueError):
            invalid_filter.validate_api_compliance()
        
        # 无效的字符串字段值类型
        invalid_filter2 = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.MULTI_SELECT,
            condition_value={"contains": 123}
        )
        with self.assertRaises(ValueError):
            invalid_filter2.validate_api_compliance()
        
        # 无效的布尔字段值
        invalid_filter3 = Filter.property_filter(
            property_name="Tags",
            condition_type=FilterConditionType.MULTI_SELECT,
            condition_value={"is_empty": "not_boolean"}
        )
        with self.assertRaises(ValueError):
            invalid_filter3.validate_api_compliance()
    
    def test_number_condition_validation(self):
        """测试number条件验证"""
        # 有效的number过滤器
        valid_filter = Filter.property_filter(
            property_name="Price",
            condition_type=FilterConditionType.NUMBER,
            condition_value={"equals": 100}
        )
        # 不应该抛出异常
        valid_filter.validate_api_compliance()
        
        # 有效的浮点数
        valid_filter2 = Filter.property_filter(
            property_name="Price",
            condition_type=FilterConditionType.NUMBER,
            condition_value={"greater_than": 99.9}
        )
        # 不应该抛出异常
        valid_filter2.validate_api_compliance()
        
        # 有效的布尔字段
        valid_filter3 = Filter.property_filter(
            property_name="Price",
            condition_type=FilterConditionType.NUMBER,
            condition_value={"is_empty": True}
        )
        # 不应该抛出异常
        valid_filter3.validate_api_compliance()
        
        # 无效的字段
        invalid_filter = Filter.property_filter(
            property_name="Price",
            condition_type=FilterConditionType.NUMBER,
            condition_value={"invalid_field": 100}
        )
        with self.assertRaises(ValueError):
            invalid_filter.validate_api_compliance()
        
        # 无效的数值字段值类型
        invalid_filter2 = Filter.property_filter(
            property_name="Price",
            condition_type=FilterConditionType.NUMBER,
            condition_value={"equals": "not_a_number"}
        )
        with self.assertRaises(ValueError):
            invalid_filter2.validate_api_compliance()
        
        # 无效的布尔字段值
        invalid_filter3 = Filter.property_filter(
            property_name="Price",
            condition_type=FilterConditionType.NUMBER,
            condition_value={"is_empty": "not_boolean"}
        )
        with self.assertRaises(ValueError):
            invalid_filter3.validate_api_compliance()


if __name__ == '__main__':
    unittest.main()