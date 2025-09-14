# data_source.py
# 基于 https://developers.notion.com/reference/data-source 实现
from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass, field
from enum import Enum
from rich_text import RichText
from parent import Parent, DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent

class DataSourceType(Enum):
    """数据源类型枚举"""
    DATABASE = "database"

@dataclass
class DataSource:
    """数据源对象
    
    数据源是位于Notion数据库下的单个数据表。页面是数据源中的项目（或子项）。
    页面属性值必须符合父数据源对象中列出的属性对象。
    """
    # 必需字段
    object: str = "data_source"
    id: str = ""
    properties: Dict[str, Any] = field(default_factory=dict)
    
    # 可选字段
    parent: Optional[Union[DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent]] = None
    database_parent: Optional[Union[DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent]] = None
    created_time: Optional[str] = None
    created_by: Optional[Dict[str, Any]] = None
    last_edited_time: Optional[str] = None
    last_edited_by: Optional[Dict[str, Any]] = None
    title: List[RichText] = field(default_factory=list)
    description: List[RichText] = field(default_factory=list)
    icon: Optional[Dict[str, Any]] = None
    archived: bool = False
    in_trash: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """将DataSource对象转换为字典格式（用于API请求）"""
        result = {
            "object": self.object,
            "id": self.id,
            "properties": self.properties
        }
        
        # 只有当字段有值时才添加到结果中
        if self.parent is not None:
            result["parent"] = self.parent.to_dict()
        if self.database_parent is not None:
            result["database_parent"] = self.database_parent.to_dict()
        if self.created_time is not None:
            result["created_time"] = self.created_time
        if self.created_by is not None:
            result["created_by"] = self.created_by
        if self.last_edited_time is not None:
            result["last_edited_time"] = self.last_edited_time
        if self.last_edited_by is not None:
            result["last_edited_by"] = self.last_edited_by
        if self.title:
            result["title"] = self.title
        if self.description:
            result["description"] = self.description
        if self.icon is not None:
            result["icon"] = self.icon
        if self.archived:
            result["archived"] = self.archived
        if self.in_trash:
            result["in_trash"] = self.in_trash
            
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DataSource':
        """从字典数据创建DataSource对象（用于解析API响应）"""
        # 处理title字段
        title = []
        if "title" in data and data["title"]:
            # 简化处理，实际项目中可能需要更复杂的转换逻辑
            title = data["title"]
            
        # 处理description字段
        description = []
        if "description" in data and data["description"]:
            # 简化处理，实际项目中可能需要更复杂的转换逻辑
            description = data["description"]
            
        # 处理parent字段
        parent = None
        if "parent" in data and data["parent"]:
            parent_type = data["parent"].get("type")
            if parent_type == "database_id":
                parent = DatabaseParent.from_dict(data["parent"])
            elif parent_type == "data_source_id":
                parent = DataSourceParent.from_dict(data["parent"])
            elif parent_type == "page_id":
                parent = PageParent.from_dict(data["parent"])
            elif parent_type == "workspace":
                parent = WorkspaceParent.from_dict(data["parent"])
            elif parent_type == "block_id":
                parent = BlockParent.from_dict(data["parent"])
            
        # 处理database_parent字段
        database_parent = None
        if "database_parent" in data and data["database_parent"]:
            db_parent_type = data["database_parent"].get("type")
            if db_parent_type == "database_id":
                database_parent = DatabaseParent.from_dict(data["database_parent"])
            elif db_parent_type == "data_source_id":
                database_parent = DataSourceParent.from_dict(data["database_parent"])
            elif db_parent_type == "page_id":
                database_parent = PageParent.from_dict(data["database_parent"])
            elif db_parent_type == "workspace":
                database_parent = WorkspaceParent.from_dict(data["database_parent"])
            elif db_parent_type == "block_id":
                database_parent = BlockParent.from_dict(data["database_parent"])
            
        return cls(
            object=data.get("object", "data_source"),
            id=data.get("id", ""),
            properties=data.get("properties", {}),
            parent=parent,
            database_parent=database_parent,
            created_time=data.get("created_time"),
            created_by=data.get("created_by"),
            last_edited_time=data.get("last_edited_time"),
            last_edited_by=data.get("last_edited_by"),
            title=title,
            description=description,
            icon=data.get("icon"),
            archived=data.get("archived", False),
            in_trash=data.get("in_trash", False)
        )