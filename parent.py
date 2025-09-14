# parent.py
# 基于 https://developers.notion.com/reference/parent-object 实现
from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum

class ParentType(Enum):
    """父对象类型枚举"""
    DATABASE = "database_id"
    DATA_SOURCE = "data_source_id"
    PAGE = "page_id"
    WORKSPACE = "workspace"
    BLOCK = "block_id"

@dataclass
class Parent:
    """父对象基类"""
    type: ParentType

@dataclass
class DatabaseParent(Parent):
    """数据库父对象
    
    数据库父对象通常出现在数据源对象中。
    """
    type: ParentType = ParentType.DATABASE
    database_id: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """将DatabaseParent对象转换为字典格式"""
        return {
            "type": self.type.value,
            "database_id": self.database_id
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DatabaseParent':
        """从字典数据创建DatabaseParent对象"""
        return cls(
            type=ParentType(data.get("type", "database_id")),
            database_id=data.get("database_id", "")
        )

@dataclass
class DataSourceParent(Parent):
    """数据源父对象
    
    数据源父对象通常出现在页面对象中。
    """
    type: ParentType = ParentType.DATA_SOURCE
    data_source_id: str = ""
    database_id: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """将DataSourceParent对象转换为字典格式"""
        result = {
            "type": self.type.value,
            "data_source_id": self.data_source_id
        }
        
        if self.database_id is not None:
            result["database_id"] = self.database_id
            
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DataSourceParent':
        """从字典数据创建DataSourceParent对象"""
        return cls(
            type=ParentType(data.get("type", "data_source_id")),
            data_source_id=data.get("data_source_id", ""),
            database_id=data.get("database_id")
        )

@dataclass
class PageParent(Parent):
    """页面父对象"""
    type: ParentType = ParentType.PAGE
    page_id: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """将PageParent对象转换为字典格式"""
        return {
            "type": self.type.value,
            "page_id": self.page_id
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PageParent':
        """从字典数据创建PageParent对象"""
        return cls(
            type=ParentType(data.get("type", "page_id")),
            page_id=data.get("page_id", "")
        )

@dataclass
class WorkspaceParent(Parent):
    """工作区父对象"""
    type: ParentType = ParentType.WORKSPACE
    workspace: bool = True

    def to_dict(self) -> Dict[str, Any]:
        """将WorkspaceParent对象转换为字典格式"""
        return {
            "type": self.type.value,
            "workspace": self.workspace
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'WorkspaceParent':
        """从字典数据创建WorkspaceParent对象"""
        return cls(
            type=ParentType(data.get("type", "workspace")),
            workspace=data.get("workspace", True)
        )

@dataclass
class BlockParent(Parent):
    """块父对象"""
    type: ParentType = ParentType.BLOCK
    block_id: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """将BlockParent对象转换为字典格式"""
        return {
            "type": self.type.value,
            "block_id": self.block_id
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'BlockParent':
        """从字典数据创建BlockParent对象"""
        return cls(
            type=ParentType(data.get("type", "block_id")),
            block_id=data.get("block_id", "")
        )