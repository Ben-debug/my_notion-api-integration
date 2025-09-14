# test_property_object.py
import unittest
from typing import Dict, Any
from property_object import (
    PropertyObject, TitleProperty, RichTextProperty, NumberProperty, 
    SelectProperty, MultiSelectProperty, DateProperty, PeopleProperty,
    FilesProperty, CheckboxProperty, URLProperty, EmailProperty,
    PhoneNumberProperty, FormulaProperty, RelationProperty, RollupProperty,
    CreatedTimeProperty, CreatedByProperty, LastEditedTimeProperty, 
    LastEditedByProperty, StatusProperty, UniqueIdProperty, VerificationProperty,
    PropertyType
)

class TestPropertyObject(unittest.TestCase):
    """测试PropertyObject类"""

    def test_property_type_enum(self):
        """测试PropertyType枚举值"""
        self.assertEqual(PropertyType.TITLE.value, "title")
        self.assertEqual(PropertyType.RICH_TEXT.value, "rich_text")
        self.assertEqual(PropertyType.NUMBER.value, "number")
        self.assertEqual(PropertyType.SELECT.value, "select")
        self.assertEqual(PropertyType.MULTI_SELECT.value, "multi_select")
        self.assertEqual(PropertyType.DATE.value, "date")
        self.assertEqual(PropertyType.PEOPLE.value, "people")
        self.assertEqual(PropertyType.FILES.value, "files")
        self.assertEqual(PropertyType.CHECKBOX.value, "checkbox")
        self.assertEqual(PropertyType.URL.value, "url")
        self.assertEqual(PropertyType.EMAIL.value, "email")
        self.assertEqual(PropertyType.PHONE_NUMBER.value, "phone_number")
        self.assertEqual(PropertyType.FORMULA.value, "formula")
        self.assertEqual(PropertyType.RELATION.value, "relation")
        self.assertEqual(PropertyType.ROLLUP.value, "rollup")
        self.assertEqual(PropertyType.CREATED_TIME.value, "created_time")
        self.assertEqual(PropertyType.CREATED_BY.value, "created_by")
        self.assertEqual(PropertyType.LAST_EDITED_TIME.value, "last_edited_time")
        self.assertEqual(PropertyType.LAST_EDITED_BY.value, "last_edited_by")
        self.assertEqual(PropertyType.STATUS.value, "status")
        self.assertEqual(PropertyType.UNIQUE_ID.value, "unique_id")
        self.assertEqual(PropertyType.VERIFICATION.value, "verification")

class TestPropertyObjects(unittest.TestCase):
    """测试各种PropertyObject子类"""

    def test_title_property(self):
        """测试TitleProperty类"""
        title_prop = TitleProperty(
            id="title-id",
            name="Title",
            description="Title property"
        )
        
        # 测试序列化
        data = title_prop.to_dict()
        self.assertEqual(data["id"], "title-id")
        self.assertEqual(data["name"], "Title")
        self.assertEqual(data["description"], "Title property")
        self.assertEqual(data["type"], "title")
        
        # 测试反序列化
        new_prop = TitleProperty.from_dict(data)
        self.assertEqual(new_prop.id, "title-id")
        self.assertEqual(new_prop.name, "Title")
        self.assertEqual(new_prop.description, "Title property")
        self.assertEqual(new_prop.type, PropertyType.TITLE)

    def test_rich_text_property(self):
        """测试RichTextProperty类"""
        rich_text_prop = RichTextProperty(
            id="rich-text-id",
            name="Description",
            description="Rich text property",
            rich_text={"type": "text"}
        )
        
        # 测试序列化
        data = rich_text_prop.to_dict()
        self.assertEqual(data["id"], "rich-text-id")
        self.assertEqual(data["name"], "Description")
        self.assertEqual(data["description"], "Rich text property")
        self.assertEqual(data["type"], "rich_text")
        self.assertEqual(data["rich_text"], {"type": "text"})
        
        # 测试反序列化
        new_prop = RichTextProperty.from_dict(data)
        self.assertEqual(new_prop.id, "rich-text-id")
        self.assertEqual(new_prop.name, "Description")
        self.assertEqual(new_prop.description, "Rich text property")
        self.assertEqual(new_prop.type, PropertyType.RICH_TEXT)
        self.assertEqual(new_prop.rich_text, {"type": "text"})

    def test_number_property(self):
        """测试NumberProperty类"""
        number_prop = NumberProperty(
            id="number-id",
            name="Price",
            description="Number property",
            number={"format": "dollar"}
        )
        
        # 测试序列化
        data = number_prop.to_dict()
        self.assertEqual(data["id"], "number-id")
        self.assertEqual(data["name"], "Price")
        self.assertEqual(data["description"], "Number property")
        self.assertEqual(data["type"], "number")
        self.assertEqual(data["number"], {"format": "dollar"})
        
        # 测试反序列化
        new_prop = NumberProperty.from_dict(data)
        self.assertEqual(new_prop.id, "number-id")
        self.assertEqual(new_prop.name, "Price")
        self.assertEqual(new_prop.description, "Number property")
        self.assertEqual(new_prop.type, PropertyType.NUMBER)
        self.assertEqual(new_prop.number, {"format": "dollar"})

    def test_checkbox_property(self):
        """测试CheckboxProperty类"""
        checkbox_prop = CheckboxProperty(
            id="checkbox-id",
            name="Done",
            description="Checkbox property",
            checkbox={}
        )
        
        # 测试序列化
        data = checkbox_prop.to_dict()
        self.assertEqual(data["id"], "checkbox-id")
        self.assertEqual(data["name"], "Done")
        self.assertEqual(data["description"], "Checkbox property")
        self.assertEqual(data["type"], "checkbox")
        self.assertEqual(data["checkbox"], {})
        
        # 测试反序列化
        new_prop = CheckboxProperty.from_dict(data)
        self.assertEqual(new_prop.id, "checkbox-id")
        self.assertEqual(new_prop.name, "Done")
        self.assertEqual(new_prop.description, "Checkbox property")
        self.assertEqual(new_prop.type, PropertyType.CHECKBOX)
        self.assertEqual(new_prop.checkbox, {})

    def test_verification_property(self):
        """测试VerificationProperty类"""
        verification_prop = VerificationProperty(
            id="verification-id",
            name="Verified",
            description="Verification property",
            verification={"state": "verified"}
        )
        
        # 测试序列化
        data = verification_prop.to_dict()
        self.assertEqual(data["id"], "verification-id")
        self.assertEqual(data["name"], "Verified")
        self.assertEqual(data["description"], "Verification property")
        self.assertEqual(data["type"], "verification")
        self.assertEqual(data["verification"], {"state": "verified"})
        
        # 测试反序列化
        new_prop = VerificationProperty.from_dict(data)
        self.assertEqual(new_prop.id, "verification-id")
        self.assertEqual(new_prop.name, "Verified")
        self.assertEqual(new_prop.description, "Verification property")
        self.assertEqual(new_prop.type, PropertyType.VERIFICATION)
        self.assertEqual(new_prop.verification, {"state": "verified"})

    def test_property_object_factory_method(self):
        """测试PropertyObject工厂方法"""
        # 测试TitleProperty创建
        title_data = {
            "id": "title",
            "name": "Name",
            "type": "title",
            "title": {}
        }
        title_prop = PropertyObject.from_dict(title_data)
        self.assertIsInstance(title_prop, TitleProperty)
        
        # 测试NumberProperty创建
        number_data = {
            "id": "id1",
            "name": "Price",
            "type": "number",
            "number": {"format": "dollar"}
        }
        number_prop = PropertyObject.from_dict(number_data)
        self.assertIsInstance(number_prop, NumberProperty)
        
        # 测试CheckboxProperty创建
        checkbox_data = {
            "id": "id2",
            "name": "Complete",
            "type": "checkbox",
            "checkbox": {}
        }
        checkbox_prop = PropertyObject.from_dict(checkbox_data)
        self.assertIsInstance(checkbox_prop, CheckboxProperty)

if __name__ == '__main__':
    unittest.main()