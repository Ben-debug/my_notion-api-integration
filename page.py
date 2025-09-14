# page.py
# 基于 https://developers.notion.com/reference/page 实现
from typing import Dict, Any, Optional, List, Union
from dataclasses import dataclass, field
from rich_text import RichText
from page_property_value import PagePropertyValue
from parent import Parent, DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent

@dataclass
class Page:
    """页面对象
    
    页面对象包含单个Notion页面的页面属性值。
    所有页面都有一个父级。如果父级是数据源，则属性值符合数据源属性中列出的模式。
    否则，唯一的属性值是标题。
    """
    # 必需字段
    object: str = "page"
    id: str = ""
    
    # 可选字段
    created_time: Optional[str] = None
    created_by: Optional[Dict[str, Any]] = None
    last_edited_time: Optional[str] = None
    last_edited_by: Optional[Dict[str, Any]] = None
    archived: bool = False
    in_trash: bool = False
    icon: Optional[Dict[str, Any]] = None
    cover: Optional[Dict[str, Any]] = None
    properties: Dict[str, PagePropertyValue] = field(default_factory=dict)
    parent: Optional[Union[DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent]] = None
    url: Optional[str] = None
    public_url: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """将Page对象转换为字典格式（用于API请求）"""
        result = {
            "object": self.object,
            "id": self.id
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
        if self.archived:
            result["archived"] = self.archived
        if self.in_trash:
            result["in_trash"] = self.in_trash
        if self.icon is not None:
            result["icon"] = self.icon
        if self.cover is not None:
            result["cover"] = self.cover
        if self.properties:
            result["properties"] = {k: v for k, v in self.properties.items()}
        if self.parent is not None:
            result["parent"] = self.parent.to_dict()
        if self.url is not None:
            result["url"] = self.url
        if self.public_url is not None:
            result["public_url"] = self.public_url
            
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Page':
        """从字典数据创建Page对象（用于解析API响应）"""
        # 处理属性值
        properties = {}
        if "properties" in data and data["properties"]:
            # 简化处理，实际项目中可能需要更复杂的转换逻辑
            properties = data["properties"]
            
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
            object=data.get("object", "page"),
            id=data.get("id", ""),
            created_time=data.get("created_time"),
            created_by=data.get("created_by"),
            last_edited_time=data.get("last_edited_time"),
            last_edited_by=data.get("last_edited_by"),
            archived=data.get("archived", False),
            in_trash=data.get("in_trash", False),
            icon=data.get("icon"),
            cover=data.get("cover"),
            properties=properties,
            parent=parent,
            url=data.get("url"),
            public_url=data.get("public_url")
        )