# type_objects.py
# 定义Notion API中的Type objects
# 基于 https://developers.notion.com/reference/page-property-values
# Type Objects包括 Date, User, Files, SelectOption, Formula, Status, UniqueId等,其中：
# 1. Date: 日期属性
# 2. User: 用户属性，关联User对象
# 3. Files: 文件属性, 关联File对象array
# 4. SelectOption: 选择选项属性
# 5. Formula: 公式计算结果，无法修改
# 6. Status: 状态属性, 关联SelectOption对象array
# 7. UniqueId: 唯一ID属性,无法修改
# 8. Rollup: 聚合属性，计算结果，无法修改
# 9. Relation: 关系属性
# 10. RichText: 富文本属性
# 11. Title: 标题属性
# 12. Number: 数字属性
# 13. Checkbox: 复选框属性
# 14. URL: URL属性
# 15. Email: 邮箱属性
# 16. PhoneNumber: 电话号码属性
# 17. CreatedTime: 创建时间属性
# 18. CreatedBy: 创建者属性, 关联User对象
# 19. LastEditedTime: 最后编辑时间属性
# 20. LastEditedBy: 最后编辑者属性, 关联User对象
# 21. Icon: 图标属性，关联Icon对象
# 22. MultiSelect: 多选属性， 关联SelectOption对象array
# 23. People: 人员属性， 关联User对象array

import re
from typing import Optional, Dict, Any, List, Union
from dataclasses import dataclass, field
from datetime import datetime

# 导入相关类以建立关联
from user import User
from file import File
from icon import Icon, CustomEmoji


class ISO8601DateTime:
    """处理ISO 8601日期时间格式的工具类"""
    
    # ISO 8601日期时间格式的正则表达式
    ISO8601_REGEX = re.compile(
        r'^\d{4}-\d{2}-\d{2}'  # 日期部分: YYYY-MM-DD
        r'(?:T\d{2}:\d{2}:\d{2}(?:\.\d{3})?(?:Z|[+-]\d{2}:\d{2}))?$'  # 可选时间部分
    )
    
    @classmethod
    def is_valid_iso8601(cls, date_string: str) -> bool:
        """验证字符串是否为有效的ISO 8601格式"""
        if not isinstance(date_string, str):
            return False
        return bool(cls.ISO8601_REGEX.match(date_string))
    
    @classmethod
    def parse(cls, date_string: str) -> datetime:
        """解析ISO 8601格式的日期时间字符串"""
        # 自动补全年月日格式
        normalized_date_string = cls._normalize_date_string(date_string)
        
        if not cls.is_valid_iso8601(normalized_date_string):
            raise ValueError(f"Invalid ISO 8601 format: {date_string}")
        
        # 根据不同的格式解析日期时间
        try:
            # 尝试解析完整的时间戳格式
            if 'T' in normalized_date_string:
                if normalized_date_string.endswith('Z'):
                    # UTC时间
                    return datetime.fromisoformat(normalized_date_string.replace('Z', '+00:00'))
                else:
                    # 带时区信息的时间
                    return datetime.fromisoformat(normalized_date_string)
            else:
                # 仅日期格式
                return datetime.fromisoformat(normalized_date_string)
        except ValueError:
            raise ValueError(f"Failed to parse ISO 8601 date string: {date_string}")
    
    @classmethod
    def _normalize_date_string(cls, date_string: str) -> str:
        """规范化日期字符串，对只有年月日信息的字符串自动按ISO8601格式补齐
        
        Args:
            date_string (str): 输入的日期字符串
            
        Returns:
            str: 规范化后的ISO 8601格式日期字符串
        """
        if not isinstance(date_string, str):
            return date_string
            
        # 检查是否只有日期部分 (YYYY-MM-DD格式)
        date_only_match = re.match(r'^\d{4}-\d{2}-\d{2}$', date_string)
        if date_only_match:
            # 已经是完整的ISO 8601日期格式，直接返回
            return date_string
            
        # 检查是否是简化的日期格式 (如 2023-1-1)
        simplified_date_match = re.match(r'^(\d{4})-(\d{1,2})-(\d{1,2})$', date_string)
        if simplified_date_match:
            year, month, day = simplified_date_match.groups()
            # 补全为标准的ISO 8601格式 (YYYY-MM-DD)
            return f"{year}-{int(month):02d}-{int(day):02d}"
            
        # 如果已经是完整格式或其他格式，直接返回
        return date_string
    
    @classmethod
    def to_iso_format(cls, date_string: str) -> str:
        """将日期字符串转换为标准的ISO 8601格式
        
        Args:
            date_string (str): 输入的日期字符串
            
        Returns:
            str: 标准的ISO 8601格式日期字符串
        """
        return cls._normalize_date_string(date_string)

@dataclass
class DateObject:
    """Date对象，表示Date属性值中的日期信息
    
    根据Notion API文档定义:
    https://developers.notion.com/reference/page-property-values#date
    
    支持两种格式：
    1. GET返回格式：包含完整的start、end和time_zone字段
    2. POST/PATCH请求格式：只需要start字段
    """
    start: str  # ISO 8601格式的日期时间字符串
    end: Optional[str] = None  # ISO 8601格式的日期时间字符串，可选
    time_zone: Optional[str] = None  # 时区标识符，如"America/New_York"
    
    def __post_init__(self):
        """验证日期格式"""
        if not ISO8601DateTime.is_valid_iso8601(self.start):
            raise ValueError(f"Invalid start date format: {self.start}")
        
        if self.end is not None and not ISO8601DateTime.is_valid_iso8601(self.end):
            raise ValueError(f"Invalid end date format: {self.end}")
    
    def to_dict(self) -> Dict[str, Any]:
        """将DateObject对象转换为字典格式（响应格式）
        
        Returns:
            Dict[str, Any]: 符合Notion API响应格式的字典
        """
        return {
            "start": self.start,
            "end": self.end,
            "time_zone": self.time_zone
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将DateObject对象转换为请求格式的字典
        
        Returns:
            Dict[str, Any]: 符合Notion API请求格式的字典
        """
        return {
            "start": self.start
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DateObject':
        """从字典数据创建DateObject对象（响应格式）
        
        Args:
            data (Dict[str, Any]): 字典数据
            
        Returns:
            DateObject: 创建的DateObject实例
        """
        return cls(
            start=data["start"],
            end=data.get("end"),
            time_zone=data.get("time_zone")
        )
    
    @classmethod
    def for_request(cls, start: str) -> 'DateObject':
        """创建用于POST/PATCH请求的DateObject
        
        Args:
            start (str): ISO 8601格式的开始日期时间
            
        Returns:
            DateObject: 用于请求的DateObject实例
        """
        return cls(start=start)


@dataclass
class SelectOptionObject:
    """Select选项对象，表示单选或多选选项"""
    id: Optional[str] = None
    name: Optional[str] = None
    color: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将SelectOptionObject对象转换为字典格式（响应格式）"""
        result = {}
        if self.id:
            result["id"] = self.id
        if self.name:
            result["name"] = self.name
        if self.color:
            result["color"] = self.color
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将SelectOptionObject对象转换为请求格式的字典"""
        result = {}
        # 在请求中，通常只需要name字段来指定选项
        if self.name:
            result["name"] = self.name
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SelectOptionObject':
        """从字典数据创建SelectOptionObject对象（响应格式）"""
        return cls(
            id=data.get("id"),
            name=data.get("name"),
            color=data.get("color")
        )
    
    @classmethod
    def for_request(cls, name: str) -> 'SelectOptionObject':
        """创建用于POST/PATCH请求的SelectOptionObject
        
        Args:
            name (str): 选项名称
            
        Returns:
            SelectOptionObject: 用于请求的SelectOptionObject实例
        """
        return cls(name=name)


@dataclass
class FormulaObject:
    """Formula对象，表示公式计算结果"""
    type: str  # 结果类型: "boolean", "date", "number", "string"
    boolean: Optional[bool] = None
    date: Optional[DateObject] = None
    number: Optional[Union[int, float]] = None
    string: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将FormulaObject对象转换为字典格式"""
        result = {"type": self.type}
        
        if self.type == "boolean" and self.boolean is not None:
            result["boolean"] = self.boolean
        elif self.type == "date" and self.date is not None:
            result["date"] = self.date.to_dict()
        elif self.type == "number" and self.number is not None:
            result["number"] = self.number
        elif self.type == "string" and self.string is not None:
            result["string"] = self.string
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'FormulaObject':
        """从字典数据创建FormulaObject对象"""
        date_obj = None
        if "date" in data and data["date"] is not None:
            date_obj = DateObject.from_dict(data["date"])
            
        return cls(
            type=data["type"],
            boolean=data.get("boolean"),
            date=date_obj,
            number=data.get("number"),
            string=data.get("string")
        )


@dataclass
class RelationObject:
    """Relation对象，表示关系属性值"""
    id: str
    
    def to_dict(self) -> Dict[str, Any]:
        """将RelationObject对象转换为字典格式（响应格式）"""
        return {"id": self.id}
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将RelationObject对象转换为请求格式的字典"""
        return {"id": self.id}
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RelationObject':
        """从字典数据创建RelationObject对象（响应格式）"""
        return cls(id=data["id"])
    
    @classmethod
    def for_request(cls, id: str) -> 'RelationObject':
        """创建用于POST/PATCH请求的RelationObject
        
        Args:
            id (str): 关联页面ID
            
        Returns:
            RelationObject: 用于请求的RelationObject实例
        """
        return cls(id=id)


@dataclass
class RollupObject:
    """Rollup对象，表示汇总属性值"""
    type: str
    number: Optional[Union[int, float]] = None
    date: Optional[DateObject] = None
    string: Optional[str] = None
    array: Optional[List[Any]] = None
    function: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将RollupObject对象转换为字典格式"""
        result = {"type": self.type}
        
        if self.type == "number" and self.number is not None:
            result["number"] = self.number
        elif self.type == "date" and self.date is not None:
            result["date"] = self.date.to_dict()
        elif self.type == "string" and self.string is not None:
            result["string"] = self.string
        elif self.type == "array" and self.array is not None:
            result["array"] = self.array
        if self.function is not None:
            result["function"] = self.function
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RollupObject':
        """从字典数据创建RollupObject对象"""
        date_obj = None
        if "date" in data and data["date"] is not None:
            date_obj = DateObject.from_dict(data["date"])
            
        return cls(
            type=data["type"],
            number=data.get("number"),
            date=date_obj,
            string=data.get("string"),
            array=data.get("array"),
            function=data.get("function")
        )


@dataclass
class StatusObject:
    """Status对象，表示状态属性值"""
    id: str
    name: str
    color: str
    
    def to_dict(self) -> Dict[str, Any]:
        """将StatusObject对象转换为字典格式（响应格式）"""
        return {
            "id": self.id,
            "name": self.name,
            "color": self.color
        }
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将StatusObject对象转换为请求格式的字典"""
        # 在请求中，通常只需要name字段来指定状态
        return {
            "name": self.name
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StatusObject':
        """从字典数据创建StatusObject对象（响应格式）"""
        return cls(
            id=data["id"],
            name=data["name"],
            color=data["color"]
        )
    
    @classmethod
    def for_request(cls, name: str) -> 'StatusObject':
        """创建用于POST/PATCH请求的StatusObject
        
        Args:
            name (str): 状态名称
            
        Returns:
            StatusObject: 用于请求的StatusObject实例
        """
        # 在请求中只需要name，但为了满足dataclass要求，需要提供默认值
        return cls(id="", name=name, color="")


@dataclass
class UniqueIdObject:
    """Unique ID对象，表示唯一ID属性值
    
    根据Notion API文档，Unique IDs可以通过API读取，但不能通过API更新，
    因为它们是自动递增的。
    """
    prefix: Optional[str] = None
    number: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """将UniqueIdObject对象转换为字典格式（响应格式）"""
        result = {"number": self.number}
        if self.prefix:
            result["prefix"] = self.prefix
        return result
    
    def to_request_dict(self) -> Dict[str, Any]:
        """将UniqueIdObject对象转换为请求格式的字典
        
        Unique IDs是只读属性，不能通过API更新，因此在请求中只包含前缀（如果有的话）。
        """
        result = {}
        if self.prefix:
            result["prefix"] = self.prefix
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'UniqueIdObject':
        """从字典数据创建UniqueIdObject对象（响应格式）"""
        return cls(
            prefix=data.get("prefix"),
            number=data["number"]
        )
    
    @classmethod
    def for_request(cls, prefix: Optional[str] = None) -> 'UniqueIdObject':
        """创建用于POST/PATCH请求的UniqueIdObject
        
        Args:
            prefix (Optional[str]): 前缀，这是唯一可以在请求中指定的部分
            
        Returns:
            UniqueIdObject: 用于请求的UniqueIdObject实例
        """
        return cls(prefix=prefix, number=0)
