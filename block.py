# block.py
# 基于 https://developers.notion.com/reference/block 实现
from typing import Dict, Any, Optional, List, Union
from dataclasses import dataclass, field
from enum import Enum
from rich_text import RichText
from parent import Parent, DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent

class BlockType(Enum):
    """块类型枚举"""
    PARAGRAPH = "paragraph"
    HEADING_1 = "heading_1"
    HEADING_2 = "heading_2"
    HEADING_3 = "heading_3"
    BULLETED_LIST_ITEM = "bulleted_list_item"
    NUMBERED_LIST_ITEM = "numbered_list_item"
    TO_DO = "to_do"
    TOGGLE = "toggle"
    CHILD_PAGE = "child_page"
    CHILD_DATABASE = "child_database"
    EMBED = "embed"
    IMAGE = "image"
    VIDEO = "video"
    FILE = "file"
    PDF = "pdf"
    BOOKMARK = "bookmark"
    EQUATION = "equation"
    DIVIDER = "divider"
    TABLE_OF_CONTENTS = "table_of_contents"
    BREADCRUMB = "breadcrumb"
    COLUMN = "column"
    COLUMN_LIST = "column_list"
    LINK_PREVIEW = "link_preview"
    SYNCED_BLOCK = "synced_block"
    TEMPLATE = "template"
    CALLOUT = "callout"
    QUOTE = "quote"
    TABLE = "table"
    TABLE_ROW = "table_row"
    UNSUPPORTED = "unsupported"

@dataclass
class Block:
    """块对象
    
    块对象代表Notion中的一个内容片段。API将标题、切换、段落、列表、媒体等在Notion UI中可交互的内容
    翻译为不同的块类型对象。
    """
    # 必需字段
    object: str = "block"
    id: str = ""
    type: BlockType = BlockType.PARAGRAPH
    
    # 可选字段
    parent: Optional[Union[DatabaseParent, DataSourceParent, PageParent, WorkspaceParent, BlockParent]] = None
    created_time: Optional[str] = None
    created_by: Optional[Dict[str, Any]] = None
    last_edited_time: Optional[str] = None
    last_edited_by: Optional[Dict[str, Any]] = None
    archived: bool = False
    in_trash: bool = False
    has_children: bool = False
    
    # 块类型特定字段
    paragraph: Optional[Dict[str, Any]] = None
    heading_1: Optional[Dict[str, Any]] = None
    heading_2: Optional[Dict[str, Any]] = None
    heading_3: Optional[Dict[str, Any]] = None
    bulleted_list_item: Optional[Dict[str, Any]] = None
    numbered_list_item: Optional[Dict[str, Any]] = None
    to_do: Optional[Dict[str, Any]] = None
    toggle: Optional[Dict[str, Any]] = None
    child_page: Optional[Dict[str, Any]] = None
    child_database: Optional[Dict[str, Any]] = None
    embed: Optional[Dict[str, Any]] = None
    image: Optional[Dict[str, Any]] = None
    video: Optional[Dict[str, Any]] = None
    file: Optional[Dict[str, Any]] = None
    pdf: Optional[Dict[str, Any]] = None
    bookmark: Optional[Dict[str, Any]] = None
    equation: Optional[Dict[str, Any]] = None
    divider: Optional[Dict[str, Any]] = None
    table_of_contents: Optional[Dict[str, Any]] = None
    breadcrumb: Optional[Dict[str, Any]] = None
    column: Optional[Dict[str, Any]] = None
    column_list: Optional[Dict[str, Any]] = None
    link_preview: Optional[Dict[str, Any]] = None
    synced_block: Optional[Dict[str, Any]] = None
    template: Optional[Dict[str, Any]] = None
    callout: Optional[Dict[str, Any]] = None
    quote: Optional[Dict[str, Any]] = None
    table: Optional[Dict[str, Any]] = None
    table_row: Optional[Dict[str, Any]] = None
    unsupported: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        """将Block对象转换为字典格式（用于API请求）"""
        result = {
            "object": self.object,
            "id": self.id,
            "type": self.type.value
        }
        
        # 只有当字段有值时才添加到结果中
        if self.parent is not None:
            result["parent"] = self.parent.to_dict()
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
        if self.has_children:
            result["has_children"] = self.has_children
            
        # 添加块类型特定的字段
        block_type_field = self.type.value
        if getattr(self, block_type_field) is not None:
            result[block_type_field] = getattr(self, block_type_field)
            
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Block':
        """从字典数据创建Block对象（用于解析API响应）"""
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
                
        # 处理块类型特定字段
        block_type_value = data.get("type", "paragraph")
        block_type = BlockType(block_type_value)
        
        kwargs = {
            "object": data.get("object", "block"),
            "id": data.get("id", ""),
            "type": block_type,
            "parent": parent,
            "created_time": data.get("created_time"),
            "created_by": data.get("created_by"),
            "last_edited_time": data.get("last_edited_time"),
            "last_edited_by": data.get("last_edited_by"),
            "archived": data.get("archived", False),
            "in_trash": data.get("in_trash", False),
            "has_children": data.get("has_children", False)
        }
        
        # 设置块类型特定的字段
        if block_type_value in data:
            kwargs[block_type_value] = data[block_type_value]
            
        return cls(**kwargs)