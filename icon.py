# icon.py
# 基于 https://developers.notion.com/reference/emoji-object 实现
from typing import Optional, Dict, Any
from dataclasses import dataclass
from enum import Enum


class IconType(Enum):
    """图标类型枚举"""
    EMOJI = "emoji"  # 标准emoji
    CUSTOM_EMOJI = "custom_emoji"  # 自定义emoji


@dataclass
class CustomEmoji:
    """自定义emoji对象"""
    id: str
    name: Optional[str] = None
    url: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将CustomEmoji对象转换为字典格式
        
        Returns:
            Dict[str, Any]: 符合Notion API格式的字典
        """
        result = {"id": self.id}
        if self.name is not None:
            result["name"] = self.name
        if self.url is not None:
            result["url"] = self.url
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'CustomEmoji':
        """从字典数据创建CustomEmoji对象
        
        Args:
            data (Dict[str, Any]): 字典数据
            
        Returns:
            CustomEmoji: 创建的CustomEmoji实例
        """
        return cls(
            id=data["id"],
            name=data.get("name"),
            url=data.get("url")
        )


@dataclass
class Icon:
    """图标对象类，表示Notion API中的Emoji object
    
    根据Notion API文档定义:
    https://developers.notion.com/reference/emoji-object
    """
    type: IconType
    emoji: Optional[str] = None  # 标准emoji字符
    custom_emoji: Optional[CustomEmoji] = None  # 自定义emoji对象
    
    def to_dict(self) -> Dict[str, Any]:
        """将Icon对象转换为字典格式
        
        Returns:
            Dict[str, Any]: 符合Notion API格式的字典
        """
        result = {"type": self.type.value}
        
        if self.type == IconType.EMOJI and self.emoji is not None:
            result["emoji"] = self.emoji
        elif self.type == IconType.CUSTOM_EMOJI and self.custom_emoji is not None:
            result["custom_emoji"] = self.custom_emoji.to_dict()
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Icon':
        """从字典数据创建Icon对象
        
        Args:
            data (Dict[str, Any]): 字典数据
            
        Returns:
            Icon: 创建的Icon实例
        """
        icon_type = IconType(data["type"])
        
        if icon_type == IconType.EMOJI:
            return cls(
                type=icon_type,
                emoji=data["emoji"]
            )
        elif icon_type == IconType.CUSTOM_EMOJI:
            custom_emoji = CustomEmoji.from_dict(data["custom_emoji"])
            return cls(
                type=icon_type,
                custom_emoji=custom_emoji
            )
        else:
            raise ValueError(f"Unsupported icon type: {icon_type}")
    
    @classmethod
    def emoji_icon(cls, emoji: str) -> 'Icon':
        """创建标准emoji图标对象
        
        Args:
            emoji (str): emoji字符
            
        Returns:
            Icon: 标准emoji图标对象
        """
        return cls(
            type=IconType.EMOJI,
            emoji=emoji
        )
    
    @classmethod
    def custom_emoji_icon(cls, id: str, name: Optional[str] = None, url: Optional[str] = None) -> 'Icon':
        """创建自定义emoji图标对象
        
        Args:
            id (str): 自定义emoji的ID
            name (Optional[str]): 自定义emoji的名称
            url (Optional[str]): 自定义emoji的URL
            
        Returns:
            Icon: 自定义emoji图标对象
        """
        custom_emoji = CustomEmoji(id=id, name=name, url=url)
        return cls(
            type=IconType.CUSTOM_EMOJI,
            custom_emoji=custom_emoji
        )