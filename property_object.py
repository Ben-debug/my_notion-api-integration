# property_object.py
# 基于 https://developers.notion.com/reference/property-object 实现
from enum import Enum
from typing import Optional, Dict, Any, List, Union
from dataclasses import dataclass, field
from rich_text import RichText

class PropertyType(Enum):
    """属性类型枚举"""
    TITLE = "title"
    RICH_TEXT = "rich_text"
    NUMBER = "number"
    SELECT = "select"
    MULTI_SELECT = "multi_select"
    DATE = "date"
    PEOPLE = "people"
    FILES = "files"
    CHECKBOX = "checkbox"
    URL = "url"
    EMAIL = "email"
    PHONE_NUMBER = "phone_number"
    FORMULA = "formula"
    RELATION = "relation"
    ROLLUP = "rollup"
    CREATED_TIME = "created_time"
    CREATED_BY = "created_by"
    LAST_EDITED_TIME = "last_edited_time"
    LAST_EDITED_BY = "last_edited_by"
    STATUS = "status"
    UNIQUE_ID = "unique_id"
    VERIFICATION = "verification"

@dataclass
class PropertyObject:
    """属性对象基类"""
    id: str = ""
    name: str = ""
    description: str = ""
    type: PropertyType = PropertyType.TITLE
    
    def to_dict(self) -> Dict[str, Any]:
        """将PropertyObject对象转换为字典格式"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "type": self.type.value
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PropertyObject':
        """从字典数据创建PropertyObject对象"""
        # 根据type字段创建相应的子类实例
        property_type = data.get("type", "title")
        try:
            prop_type = PropertyType(property_type)
        except ValueError:
            prop_type = PropertyType.TITLE
            
        # 根据类型创建相应的子类实例
        if prop_type == PropertyType.TITLE:
            return TitleProperty.from_dict(data)
        elif prop_type == PropertyType.RICH_TEXT:
            return RichTextProperty.from_dict(data)
        elif prop_type == PropertyType.NUMBER:
            return NumberProperty.from_dict(data)
        elif prop_type == PropertyType.SELECT:
            return SelectProperty.from_dict(data)
        elif prop_type == PropertyType.MULTI_SELECT:
            return MultiSelectProperty.from_dict(data)
        elif prop_type == PropertyType.DATE:
            return DateProperty.from_dict(data)
        elif prop_type == PropertyType.PEOPLE:
            return PeopleProperty.from_dict(data)
        elif prop_type == PropertyType.FILES:
            return FilesProperty.from_dict(data)
        elif prop_type == PropertyType.CHECKBOX:
            return CheckboxProperty.from_dict(data)
        elif prop_type == PropertyType.URL:
            return URLProperty.from_dict(data)
        elif prop_type == PropertyType.EMAIL:
            return EmailProperty.from_dict(data)
        elif prop_type == PropertyType.PHONE_NUMBER:
            return PhoneNumberProperty.from_dict(data)
        elif prop_type == PropertyType.FORMULA:
            return FormulaProperty.from_dict(data)
        elif prop_type == PropertyType.RELATION:
            return RelationProperty.from_dict(data)
        elif prop_type == PropertyType.ROLLUP:
            return RollupProperty.from_dict(data)
        elif prop_type == PropertyType.CREATED_TIME:
            return CreatedTimeProperty.from_dict(data)
        elif prop_type == PropertyType.CREATED_BY:
            return CreatedByProperty.from_dict(data)
        elif prop_type == PropertyType.LAST_EDITED_TIME:
            return LastEditedTimeProperty.from_dict(data)
        elif prop_type == PropertyType.LAST_EDITED_BY:
            return LastEditedByProperty.from_dict(data)
        elif prop_type == PropertyType.STATUS:
            return StatusProperty.from_dict(data)
        elif prop_type == PropertyType.UNIQUE_ID:
            return UniqueIdProperty.from_dict(data)
        elif prop_type == PropertyType.VERIFICATION:
            return VerificationProperty.from_dict(data)
        else:
            # 默认返回基类实例
            return cls(
                id=data.get("id", ""),
                name=data.get("name", ""),
                description=data.get("description", ""),
                type=prop_type
            )

@dataclass
class TitleProperty(PropertyObject):
    """标题属性"""
    type: PropertyType = PropertyType.TITLE
    title: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将TitleProperty对象转换为字典格式"""
        result = super().to_dict()
        result["title"] = self.title
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TitleProperty':
        """从字典数据创建TitleProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            title=data.get("title", {})
        )

@dataclass
class RichTextProperty(PropertyObject):
    """富文本属性"""
    type: PropertyType = PropertyType.RICH_TEXT
    rich_text: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将RichTextProperty对象转换为字典格式"""
        result = super().to_dict()
        result["rich_text"] = self.rich_text
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichTextProperty':
        """从字典数据创建RichTextProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            rich_text=data.get("rich_text", {})
        )

@dataclass
class NumberProperty(PropertyObject):
    """数字属性"""
    type: PropertyType = PropertyType.NUMBER
    number: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将NumberProperty对象转换为字典格式"""
        result = super().to_dict()
        result["number"] = self.number
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'NumberProperty':
        """从字典数据创建NumberProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            number=data.get("number", {})
        )

@dataclass
class SelectProperty(PropertyObject):
    """选择属性"""
    type: PropertyType = PropertyType.SELECT
    select: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将SelectProperty对象转换为字典格式"""
        result = super().to_dict()
        result["select"] = self.select
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SelectProperty':
        """从字典数据创建SelectProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            select=data.get("select", {})
        )

@dataclass
class MultiSelectProperty(PropertyObject):
    """多选属性"""
    type: PropertyType = PropertyType.MULTI_SELECT
    multi_select: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将MultiSelectProperty对象转换为字典格式"""
        result = super().to_dict()
        result["multi_select"] = self.multi_select
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MultiSelectProperty':
        """从字典数据创建MultiSelectProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            multi_select=data.get("multi_select", {})
        )

@dataclass
class DateProperty(PropertyObject):
    """日期属性"""
    type: PropertyType = PropertyType.DATE
    date: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将DateProperty对象转换为字典格式"""
        result = super().to_dict()
        result["date"] = self.date
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DateProperty':
        """从字典数据创建DateProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            date=data.get("date", {})
        )

@dataclass
class PeopleProperty(PropertyObject):
    """人员属性"""
    type: PropertyType = PropertyType.PEOPLE
    people: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将PeopleProperty对象转换为字典格式"""
        result = super().to_dict()
        result["people"] = self.people
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PeopleProperty':
        """从字典数据创建PeopleProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            people=data.get("people", {})
        )

@dataclass
class FilesProperty(PropertyObject):
    """文件属性"""
    type: PropertyType = PropertyType.FILES
    files: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将FilesProperty对象转换为字典格式"""
        result = super().to_dict()
        result["files"] = self.files
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'FilesProperty':
        """从字典数据创建FilesProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            files=data.get("files", {})
        )

@dataclass
class CheckboxProperty(PropertyObject):
    """复选框属性"""
    type: PropertyType = PropertyType.CHECKBOX
    checkbox: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将CheckboxProperty对象转换为字典格式"""
        result = super().to_dict()
        result["checkbox"] = self.checkbox
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CheckboxProperty':
        """从字典数据创建CheckboxProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.CHECKBOX,
            checkbox=data.get("checkbox", {})
        )

@dataclass
class URLProperty(PropertyObject):
    """URL属性"""
    type: PropertyType = PropertyType.URL
    url: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将URLProperty对象转换为字典格式"""
        result = super().to_dict()
        result["url"] = self.url
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'URLProperty':
        """从字典数据创建URLProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.URL,
            url=data.get("url", {})
        )

@dataclass
class EmailProperty(PropertyObject):
    """邮箱属性"""
    type: PropertyType = PropertyType.EMAIL
    email: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将EmailProperty对象转换为字典格式"""
        result = super().to_dict()
        result["email"] = self.email
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'EmailProperty':
        """从字典数据创建EmailProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.EMAIL,
            email=data.get("email", {})
        )

@dataclass
class PhoneNumberProperty(PropertyObject):
    """电话号码属性"""
    type: PropertyType = PropertyType.PHONE_NUMBER
    phone_number: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将PhoneNumberProperty对象转换为字典格式"""
        result = super().to_dict()
        result["phone_number"] = self.phone_number
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PhoneNumberProperty':
        """从字典数据创建PhoneNumberProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.PHONE_NUMBER,
            phone_number=data.get("phone_number", {})
        )

@dataclass
class FormulaProperty(PropertyObject):
    """公式属性"""
    type: PropertyType = PropertyType.FORMULA
    formula: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将FormulaProperty对象转换为字典格式"""
        result = super().to_dict()
        result["formula"] = self.formula
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'FormulaProperty':
        """从字典数据创建FormulaProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.FORMULA,
            formula=data.get("formula", {})
        )

@dataclass
class RelationProperty(PropertyObject):
    """关联属性"""
    type: PropertyType = PropertyType.RELATION
    relation: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将RelationProperty对象转换为字典格式"""
        result = super().to_dict()
        result["relation"] = self.relation
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RelationProperty':
        """从字典数据创建RelationProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.RELATION,
            relation=data.get("relation", {})
        )

@dataclass
class RollupProperty(PropertyObject):
    """汇总属性"""
    type: PropertyType = PropertyType.ROLLUP
    rollup: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将RollupProperty对象转换为字典格式"""
        result = super().to_dict()
        result["rollup"] = self.rollup
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RollupProperty':
        """从字典数据创建RollupProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.ROLLUP,
            rollup=data.get("rollup", {})
        )

@dataclass
class CreatedTimeProperty(PropertyObject):
    """创建时间属性"""
    type: PropertyType = PropertyType.CREATED_TIME
    created_time: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将CreatedTimeProperty对象转换为字典格式"""
        result = super().to_dict()
        result["created_time"] = self.created_time
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CreatedTimeProperty':
        """从字典数据创建CreatedTimeProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.CREATED_TIME,
            created_time=data.get("created_time", {})
        )

@dataclass
class CreatedByProperty(PropertyObject):
    """创建者属性"""
    type: PropertyType = PropertyType.CREATED_BY
    created_by: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将CreatedByProperty对象转换为字典格式"""
        result = super().to_dict()
        result["created_by"] = self.created_by
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CreatedByProperty':
        """从字典数据创建CreatedByProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.CREATED_BY,
            created_by=data.get("created_by", {})
        )

@dataclass
class LastEditedTimeProperty(PropertyObject):
    """最后编辑时间属性"""
    type: PropertyType = PropertyType.LAST_EDITED_TIME
    last_edited_time: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将LastEditedTimeProperty对象转换为字典格式"""
        result = super().to_dict()
        result["last_edited_time"] = self.last_edited_time
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LastEditedTimeProperty':
        """从字典数据创建LastEditedTimeProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.LAST_EDITED_TIME,
            last_edited_time=data.get("last_edited_time", {})
        )

@dataclass
class LastEditedByProperty(PropertyObject):
    """最后编辑者属性"""
    type: PropertyType = PropertyType.LAST_EDITED_BY
    last_edited_by: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将LastEditedByProperty对象转换为字典格式"""
        result = super().to_dict()
        result["last_edited_by"] = self.last_edited_by
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LastEditedByProperty':
        """从字典数据创建LastEditedByProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.LAST_EDITED_BY,
            last_edited_by=data.get("last_edited_by", {})
        )

@dataclass
class StatusProperty(PropertyObject):
    """状态属性"""
    type: PropertyType = PropertyType.STATUS
    status: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将StatusProperty对象转换为字典格式"""
        result = super().to_dict()
        result["status"] = self.status
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StatusProperty':
        """从字典数据创建StatusProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.STATUS,
            status=data.get("status", {})
        )

@dataclass
class UniqueIdProperty(PropertyObject):
    """唯一ID属性"""
    type: PropertyType = PropertyType.UNIQUE_ID
    unique_id: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将UniqueIdProperty对象转换为字典格式"""
        result = super().to_dict()
        result["unique_id"] = self.unique_id
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'UniqueIdProperty':
        """从字典数据创建UniqueIdProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.UNIQUE_ID,
            unique_id=data.get("unique_id", {})
        )

@dataclass
class VerificationProperty(PropertyObject):
    """验证属性（仅适用于wiki数据库中的页面）

    验证状态不能通过公共API设置或更新。页面可以是已验证或未验证状态，
    并且验证可以设置可选的过期日期。

    字段:
        state (string): 验证状态，"verified" 或 "unverified"
    """
    type: PropertyType = PropertyType.VERIFICATION
    verification: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将VerificationProperty对象转换为字典格式"""
        result = super().to_dict()
        result["verification"] = self.verification
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'VerificationProperty':
        """从字典数据创建VerificationProperty对象"""
        return cls(
            id=data.get("id", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            type=PropertyType.VERIFICATION,
            verification=data.get("verification", {})
        )