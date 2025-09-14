# database.py
# 基于 https://developers.notion.com/reference/database 实现
from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass, field
from rich_text import RichText
from parent import Parent, DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent

@dataclass
class Database:
    """数据库对象
    
    数据库是一个包含一个或多个数据源的对象。数据库可以以内联方式显示在父页面中（is_inline: true），
    也可以作为完整页面显示（is_inline: false）。每个数据源下的属性（模式）可以独立维护，
    每个数据源都有自己的行集（页面）。
    """
    # 必需字段
    object: str = "database"
    id: str = ""
    data_sources: List[Dict[str, Any]] = field(default_factory=list)
    
    # 可选字段
    created_time: Optional[str] = None
    created_by: Optional[Dict[str, Any]] = None
    last_edited_time: Optional[str] = None
    last_edited_by: Optional[Dict[str, Any]] = None
    title: List[RichText] = field(default_factory=list)
    description: List[RichText] = field(default_factory=list)
    icon: Optional[Dict[str, Any]] = None
    cover: Optional[Dict[str, Any]] = None
    parent: Optional[Union[DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent]] = None
    url: Optional[str] = None
    archived: bool = False
    in_trash: bool = False
    is_inline: bool = False
    public_url: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """将Database对象转换为字典格式（用于API请求）"""
        result = {
            "object": self.object,
            "id": self.id,
            "data_sources": self.data_sources
        }
        
        # 只有当字段有值时才添加到结果中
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
        if self.cover is not None:
            result["cover"] = self.cover
        if self.parent is not None:
            result["parent"] = self.parent.to_dict()
        if self.url is not None:
            result["url"] = self.url
        if self.archived:
            result["archived"] = self.archived
        if self.in_trash:
            result["in_trash"] = self.in_trash
        if self.is_inline:
            result["is_inline"] = self.is_inline
        if self.public_url is not None:
            result["public_url"] = self.public_url
            
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Database':
        """从字典数据创建Database对象（用于解析API响应）"""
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
            
        return cls(
            object=data.get("object", "database"),
            id=data.get("id", ""),
            data_sources=data.get("data_sources", []),
            created_time=data.get("created_time"),
            created_by=data.get("created_by"),
            last_edited_time=data.get("last_edited_time"),
            last_edited_by=data.get("last_edited_by"),
            title=title,
            description=description,
            icon=data.get("icon"),
            cover=data.get("cover"),
            parent=parent,
            url=data.get("url"),
            archived=data.get("archived", False),
            in_trash=data.get("in_trash", False),
            is_inline=data.get("is_inline", False),
            public_url=data.get("public_url")
        )