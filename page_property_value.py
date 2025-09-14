# page_property_value.py
# 基于 https://developers.notion.com/reference/page-property-values 实现
from enum import Enum
from typing import Optional, Dict, Any, List, Union
from dataclasses import dataclass, field

# 导入相关类
from rich_text import RichText
from property_object import PropertyType
from type_objects import (
    DateObject, SelectOptionObject, FormulaObject, 
    StatusObject, UniqueIdObject, RelationObject, RollupObject,
    ISO8601DateTime
)
from user import User
from file import File
from icon import Icon


@dataclass
class PagePropertyValue:
    """页面属性值基类"""
    id: str = ""
    type: PropertyType = PropertyType.TITLE


@dataclass
class TitlePageProperty(PagePropertyValue):
    """标题页面属性值"""
    type: PropertyType = PropertyType.TITLE
    title: List[RichText] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """将TitlePageProperty对象转换为字典格式（响应格式）"""
        # 注意：这里需要处理RichText对象的序列化
        title_data = []
        for rich_text in self.title:
            if hasattr(rich_text, 'to_dict'):
                title_data.append(rich_text.to_dict())
            else:
                title_data.append(rich_text)
                
        return {
            "id": self.id,
            "type": self.type.value,
            "title": title_data
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将TitlePageProperty对象转换为请求格式的字典"""
        # 注意：这里需要处理RichText对象的序列化
        title_data = []
        for rich_text in self.title:
            if hasattr(rich_text, 'to_dict'):
                title_data.append(rich_text.to_dict())
            else:
                title_data.append(rich_text)
                
        return {
            "title": title_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TitlePageProperty':
        """从字典数据创建TitlePageProperty对象（响应格式）"""
        # 注意：这里需要处理RichText对象的反序列化
        title_data = []
        if "title" in data:
            for item in data["title"]:
                # 简化处理，实际项目中可能需要更复杂的逻辑来确定RichText类型
                title_data.append(item)
                
        return cls(
            id=data.get("id", ""),
            title=title_data
        )


@dataclass
class RichTextPageProperty(PagePropertyValue):
    """富文本页面属性值"""
    type: PropertyType = PropertyType.RICH_TEXT
    rich_text: List[RichText] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """将RichTextPageProperty对象转换为字典格式（响应格式）"""
        rich_text_data = []
        for rich_text in self.rich_text:
            if hasattr(rich_text, 'to_dict'):
                rich_text_data.append(rich_text.to_dict())
            else:
                rich_text_data.append(rich_text)
                
        return {
            "id": self.id,
            "type": self.type.value,
            "rich_text": rich_text_data
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将RichTextPageProperty对象转换为请求格式的字典"""
        rich_text_data = []
        for rich_text in self.rich_text:
            if hasattr(rich_text, 'to_dict'):
                rich_text_data.append(rich_text.to_dict())
            else:
                rich_text_data.append(rich_text)
                
        return {
            "rich_text": rich_text_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RichTextPageProperty':
        """从字典数据创建RichTextPageProperty对象（响应格式）"""
        rich_text_data = []
        if "rich_text" in data:
            for item in data["rich_text"]:
                # 简化处理，实际项目中可能需要更复杂的逻辑来确定RichText类型
                rich_text_data.append(item)
                
        return cls(
            id=data.get("id", ""),
            rich_text=rich_text_data
        )


@dataclass
class NumberPageProperty(PagePropertyValue):
    """数字页面属性值"""
    type: PropertyType = PropertyType.NUMBER
    number: Optional[Union[int, float]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将NumberPageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "number": self.number
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将NumberPageProperty对象转换为请求格式的字典"""
        return {
            "number": self.number
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'NumberPageProperty':
        """从字典数据创建NumberPageProperty对象（响应格式）"""
        return cls(
            id=data.get("id", ""),
            number=data.get("number")
        )


@dataclass
class SelectPageProperty(PagePropertyValue):
    """选择页面属性值"""
    type: PropertyType = PropertyType.SELECT
    select: Optional[SelectOptionObject] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将SelectPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.select is not None:
            result["select"] = self.select.to_dict()
        else:
            result["select"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将SelectPageProperty对象转换为请求格式的字典"""
        result = {}
        if self.select is not None:
            result["select"] = self.select.to_request_dict()
        else:
            result["select"] = None
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SelectPageProperty':
        """从字典数据创建SelectPageProperty对象（响应格式）"""
        select_obj = None
        if data.get("select") is not None:
            select_obj = SelectOptionObject.from_dict(data["select"])
            
        return cls(
            id=data.get("id", ""),
            select=select_obj
        )


@dataclass
class MultiSelectPageProperty(PagePropertyValue):
    """多选页面属性值"""
    type: PropertyType = PropertyType.MULTI_SELECT
    multi_select: List[SelectOptionObject] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """将MultiSelectPageProperty对象转换为字典格式（响应格式）"""
        multi_select_data = []
        for option in self.multi_select:
            if hasattr(option, 'to_dict'):
                multi_select_data.append(option.to_dict())
            else:
                multi_select_data.append(option)
                
        return {
            "id": self.id,
            "type": self.type.value,
            "multi_select": multi_select_data
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将MultiSelectPageProperty对象转换为请求格式的字典"""
        multi_select_data = []
        for option in self.multi_select:
            if hasattr(option, 'to_request_dict'):
                multi_select_data.append(option.to_request_dict())
            else:
                multi_select_data.append(option)
                
        return {
            "multi_select": multi_select_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MultiSelectPageProperty':
        """从字典数据创建MultiSelectPageProperty对象（响应格式）"""
        multi_select_data = []
        if "multi_select" in data:
            for item in data["multi_select"]:
                if isinstance(item, dict):
                    multi_select_data.append(SelectOptionObject.from_dict(item))
                else:
                    multi_select_data.append(item)
                
        return cls(
            id=data.get("id", ""),
            multi_select=multi_select_data
        )


@dataclass
class DatePageProperty(PagePropertyValue):
    """日期页面属性值"""
    type: PropertyType = PropertyType.DATE
    date: Optional[DateObject] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将DatePageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        # 即使date为None，也要包含在结果中
        if self.date is not None:
            result["date"] = self.date.to_dict()
        else:
            result["date"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将DatePageProperty对象转换为请求格式的字典"""
        result = {}
        if self.date is not None:
            result["date"] = self.date.to_request_dict()
        else:
            result["date"] = None
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DatePageProperty':
        """从字典数据创建DatePageProperty对象（响应格式）"""
        date_obj = None
        if data.get("date") is not None:
            date_obj = DateObject.from_dict(data["date"])
            
        return cls(
            id=data.get("id", ""),
            date=date_obj
        )


@dataclass
class PeoplePageProperty(PagePropertyValue):
    """人员页面属性值"""
    type: PropertyType = PropertyType.PEOPLE
    people: List[User] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """将PeoplePageProperty对象转换为字典格式（响应格式）"""
        people_data = []
        for person in self.people:
            if hasattr(person, 'to_dict'):
                people_data.append(person.to_dict())
            else:
                people_data.append(person)
                
        return {
            "id": self.id,
            "type": self.type.value,
            "people": people_data
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将PeoplePageProperty对象转换为请求格式的字典"""
        people_data = []
        for person in self.people:
            if hasattr(person, 'to_request_dict'):
                people_data.append(person.to_request_dict())
            else:
                people_data.append({"id": getattr(person, 'id', '')})
                
        return {
            "people": people_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PeoplePageProperty':
        """从字典数据创建PeoplePageProperty对象（响应格式）"""
        people_data = []
        if "people" in data:
            for item in data["people"]:
                if isinstance(item, dict):
                    people_data.append(User.from_dict(item))
                else:
                    people_data.append(item)
                
        return cls(
            id=data.get("id", ""),
            people=people_data
        )


@dataclass
class FilesPageProperty(PagePropertyValue):
    """文件页面属性值"""
    type: PropertyType = PropertyType.FILES
    files: List[File] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """将FilesPageProperty对象转换为字典格式（响应格式）"""
        files_data = []
        for file in self.files:
            if hasattr(file, 'to_dict'):
                files_data.append(file.to_dict())
            else:
                files_data.append(file)
                
        return {
            "id": self.id,
            "type": self.type.value,
            "files": files_data
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将FilesPageProperty对象转换为请求格式的字典"""
        files_data = []
        for file in self.files:
            if hasattr(file, 'to_request_dict'):
                files_data.append(file.to_request_dict())
            else:
                files_data.append(file)
                
        return {
            "files": files_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'FilesPageProperty':
        """从字典数据创建FilesPageProperty对象（响应格式）"""
        files_data = []
        if "files" in data:
            for item in data["files"]:
                if isinstance(item, dict):
                    files_data.append(File.from_dict(item))
                else:
                    files_data.append(item)
                
        return cls(
            id=data.get("id", ""),
            files=files_data
        )


@dataclass
class CheckboxPageProperty(PagePropertyValue):
    """复选框页面属性值"""
    type: PropertyType = PropertyType.CHECKBOX
    checkbox: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """将CheckboxPageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "checkbox": self.checkbox
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将CheckboxPageProperty对象转换为请求格式的字典"""
        return {
            "checkbox": self.checkbox
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CheckboxPageProperty':
        """从字典数据创建CheckboxPageProperty对象（响应格式）"""
        return cls(
            id=data.get("id", ""),
            checkbox=data.get("checkbox", False)
        )


@dataclass
class URLPageProperty(PagePropertyValue):
    """URL页面属性值"""
    type: PropertyType = PropertyType.URL
    url: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将URLPageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "url": self.url
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将URLPageProperty对象转换为请求格式的字典"""
        return {
            "url": self.url
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'URLPageProperty':
        """从字典数据创建URLPageProperty对象（响应格式）"""
        return cls(
            id=data.get("id", ""),
            url=data.get("url")
        )


@dataclass
class EmailPageProperty(PagePropertyValue):
    """邮箱页面属性值"""
    type: PropertyType = PropertyType.EMAIL
    email: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将EmailPageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "email": self.email
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将EmailPageProperty对象转换为请求格式的字典"""
        return {
            "email": self.email
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'EmailPageProperty':
        """从字典数据创建EmailPageProperty对象（响应格式）"""
        return cls(
            id=data.get("id", ""),
            email=data.get("email")
        )


@dataclass
class PhoneNumberPageProperty(PagePropertyValue):
    """电话号码页面属性值"""
    type: PropertyType = PropertyType.PHONE_NUMBER
    phone_number: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将PhoneNumberPageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "phone_number": self.phone_number
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将PhoneNumberPageProperty对象转换为请求格式的字典"""
        return {
            "phone_number": self.phone_number
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PhoneNumberPageProperty':
        """从字典数据创建PhoneNumberPageProperty对象（响应格式）"""
        return cls(
            id=data.get("id", ""),
            phone_number=data.get("phone_number")
        )  #  No phone number format is enforced. {}


@dataclass
class FormulaPageProperty(PagePropertyValue):
    """公式页面属性值"""
    type: PropertyType = PropertyType.FORMULA
    formula: Optional[FormulaObject] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将FormulaPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.formula is not None:
            result["formula"] = self.formula.to_dict()
        else:
            result["formula"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将FormulaPageProperty对象转换为请求格式的字典"""
        # 公式是只读属性，不能在请求中设置
        raise NotImplementedError("Formula property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'FormulaPageProperty':
        """从字典数据创建FormulaPageProperty对象（响应格式）"""
        formula_obj = None
        if data.get("formula") is not None:
            formula_obj = FormulaObject.from_dict(data["formula"])
            
        return cls(
            id=data.get("id", ""),
            formula=formula_obj
        )


@dataclass
class RelationPageProperty(PagePropertyValue):
    """关联页面属性值"""
    type: PropertyType = PropertyType.RELATION
    relation: List[RelationObject] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """将RelationPageProperty对象转换为字典格式（响应格式）"""
        relation_data = []
        for rel in self.relation:
            if hasattr(rel, 'to_dict'):
                relation_data.append(rel.to_dict())
            else:
                relation_data.append(rel)
                
        return {
            "id": self.id,
            "type": self.type.value,
            "relation": relation_data
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将RelationPageProperty对象转换为请求格式的字典"""
        relation_data = []
        for rel in self.relation:
            if hasattr(rel, 'to_request_dict'):
                relation_data.append(rel.to_request_dict())
            else:
                relation_data.append(rel)
                
        return {
            "relation": relation_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RelationPageProperty':
        """从字典数据创建RelationPageProperty对象（响应格式）"""
        relation_data = []
        if "relation" in data:
            for item in data["relation"]:
                if isinstance(item, dict):
                    relation_data.append(RelationObject.from_dict(item))
                else:
                    relation_data.append(item)
                
        return cls(
            id=data.get("id", ""),
            relation=relation_data
        )


@dataclass
class RollupPageProperty(PagePropertyValue):
    """汇总页面属性值"""
    type: PropertyType = PropertyType.ROLLUP
    rollup: Optional[RollupObject] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将RollupPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.rollup is not None:
            result["rollup"] = self.rollup.to_dict()
        else:
            result["rollup"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将RollupPageProperty对象转换为请求格式的字典"""
        # Rollup是只读属性，不能在请求中设置
        raise NotImplementedError("Rollup property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RollupPageProperty':
        """从字典数据创建RollupPageProperty对象（响应格式）"""
        rollup_obj = None
        if data.get("rollup") is not None:
            rollup_obj = RollupObject.from_dict(data["rollup"])
            
        return cls(
            id=data.get("id", ""),
            rollup=rollup_obj
        )


@dataclass
class CreatedTimePageProperty(PagePropertyValue):
    """创建时间页面属性值"""
    type: PropertyType = PropertyType.CREATED_TIME
    created_time: str = ""
    
    def __post_init__(self):
        """验证日期格式"""
        if self.created_time and not ISO8601DateTime.is_valid_iso8601(self.created_time):
            # 尝试规范化日期字符串
            normalized_time = ISO8601DateTime.to_iso_format(self.created_time)
            if ISO8601DateTime.is_valid_iso8601(normalized_time):
                self.created_time = normalized_time
            else:
                raise ValueError(f"Invalid created_time format: {self.created_time}")
    
    def to_dict(self) -> Dict[str, Any]:
        """将CreatedTimePageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "created_time": self.created_time
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将CreatedTimePageProperty对象转换为请求格式的字典"""
        # 创建时间是只读属性，不能在请求中设置
        raise NotImplementedError("Created time property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CreatedTimePageProperty':
        """从字典数据创建CreatedTimePageProperty对象（响应格式）"""
        created_time = data.get("created_time", "")
        # 自动规范化日期格式
        if created_time:
            created_time = ISO8601DateTime.to_iso_format(created_time)
        return cls(
            id=data.get("id", ""),
            created_time=created_time
        )


@dataclass
class CreatedByPageProperty(PagePropertyValue):
    """创建者页面属性值"""
    type: PropertyType = PropertyType.CREATED_BY
    created_by: Optional[User] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将CreatedByPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.created_by is not None:
            result["created_by"] = self.created_by.to_dict()
        else:
            result["created_by"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将CreatedByPageProperty对象转换为请求格式的字典"""
        # 创建者是只读属性，不能在请求中设置
        raise NotImplementedError("Created by property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CreatedByPageProperty':
        """从字典数据创建CreatedByPageProperty对象（响应格式）"""
        created_by_obj = None
        if data.get("created_by") is not None:
            created_by_obj = User.from_dict(data["created_by"])
            
        return cls(
            id=data.get("id", ""),
            created_by=created_by_obj
        )


@dataclass
class LastEditedTimePageProperty(PagePropertyValue):
    """最后编辑时间页面属性值"""
    type: PropertyType = PropertyType.LAST_EDITED_TIME
    last_edited_time: str = ""
    
    def __post_init__(self):
        """验证日期格式"""
        if self.last_edited_time and not ISO8601DateTime.is_valid_iso8601(self.last_edited_time):
            # 尝试规范化日期字符串
            normalized_time = ISO8601DateTime.to_iso_format(self.last_edited_time)
            if ISO8601DateTime.is_valid_iso8601(normalized_time):
                self.last_edited_time = normalized_time
            else:
                raise ValueError(f"Invalid last_edited_time format: {self.last_edited_time}")
    
    def to_dict(self) -> Dict[str, Any]:
        """将LastEditedTimePageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "last_edited_time": self.last_edited_time
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将LastEditedTimePageProperty对象转换为请求格式的字典"""
        # 最后编辑时间是只读属性，不能在请求中设置
        raise NotImplementedError("Last edited time property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LastEditedTimePageProperty':
        """从字典数据创建LastEditedTimePageProperty对象（响应格式）"""
        last_edited_time = data.get("last_edited_time", "")
        # 自动规范化日期格式
        if last_edited_time:
            last_edited_time = ISO8601DateTime.to_iso_format(last_edited_time)
        return cls(
            id=data.get("id", ""),
            last_edited_time=last_edited_time
        )


@dataclass
class LastEditedByPageProperty(PagePropertyValue):
    """最后编辑者页面属性值"""
    type: PropertyType = PropertyType.LAST_EDITED_BY
    last_edited_by: Optional[User] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将LastEditedByPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.last_edited_by is not None:
            result["last_edited_by"] = self.last_edited_by.to_dict()
        else:
            result["last_edited_by"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将LastEditedByPageProperty对象转换为请求格式的字典"""
        # 最后编辑者是只读属性，不能在请求中设置
        raise NotImplementedError("Last edited by property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LastEditedByPageProperty':
        """从字典数据创建LastEditedByPageProperty对象（响应格式）"""
        last_edited_by_obj = None
        if data.get("last_edited_by") is not None:
            last_edited_by_obj = User.from_dict(data["last_edited_by"])
            
        return cls(
            id=data.get("id", ""),
            last_edited_by=last_edited_by_obj
        )


@dataclass
class StatusPageProperty(PagePropertyValue):
    """状态页面属性值"""
    type: PropertyType = PropertyType.STATUS
    status: Optional[StatusObject] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将StatusPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.status is not None:
            result["status"] = self.status.to_dict()
        else:
            result["status"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将StatusPageProperty对象转换为请求格式的字典"""
        result = {}
        if self.status is not None:
            result["status"] = self.status.to_request_dict()
        else:
            result["status"] = None
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StatusPageProperty':
        """从字典数据创建StatusPageProperty对象（响应格式）"""
        status_obj = None
        if data.get("status") is not None:
            status_obj = StatusObject.from_dict(data["status"])
            
        return cls(
            id=data.get("id", ""),
            status=status_obj
        )


@dataclass
class UniqueIdPageProperty(PagePropertyValue):
    """唯一ID页面属性值"""
    type: PropertyType = PropertyType.UNIQUE_ID
    unique_id: Optional[UniqueIdObject] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将UniqueIdPageProperty对象转换为字典格式（响应格式）"""
        result = {
            "id": self.id,
            "type": self.type.value
        }
        if self.unique_id is not None:
            result["unique_id"] = self.unique_id.to_dict()
        else:
            result["unique_id"] = None
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将UniqueIdPageProperty对象转换为请求格式的字典
        
        Unique IDs是只读属性，不能通过API更新，但可以在创建时指定前缀。
        """
        result = {}
        if self.unique_id is not None:
            result["unique_id"] = self.unique_id.to_request_dict()
        else:
            result["unique_id"] = None
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'UniqueIdPageProperty':
        """从字典数据创建UniqueIdPageProperty对象（响应格式）"""
        unique_id_obj = None
        if data.get("unique_id") is not None:
            unique_id_obj = UniqueIdObject.from_dict(data["unique_id"])
            
        return cls(
            id=data.get("id", ""),
            unique_id=unique_id_obj
        )


@dataclass
class VerificationPageProperty(PagePropertyValue):
    """验证页面属性值（仅适用于wiki数据库中的页面）
    
    验证状态不能通过公共API设置或更新。页面可以是已验证或未验证状态，
    并且验证可以设置可选的过期日期。
    
    字段:
        state (string): 验证状态，"verified" 或 "unverified"
    """
    type: PropertyType = PropertyType.VERIFICATION
    verification: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """将VerificationPageProperty对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "type": self.type.value,
            "verification": self.verification
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将VerificationPageProperty对象转换为请求格式的字典"""
        # 验证是只读属性，不能在请求中设置
        raise NotImplementedError("Verification property is read-only and cannot be set in requests")
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'VerificationPageProperty':
        """从字典数据创建VerificationPageProperty对象（响应格式）"""
        return cls(
            id=data.get("id", ""),
            verification=data.get("verification", {})
        )