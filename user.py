# user.py
# 基于 https://developers.notion.com/reference/user 实现
from typing import Dict, Any, Optional
from dataclasses import dataclass

class UserType:
    """用户类型常量类（而非枚举）
    
    使用常量类而不是枚举是为了与项目中其他部分保持一致
    """
    PERSON = "person"
    BOT = "bot"

@dataclass
class User:
    """用户对象
    
    用户对象代表Notion工作区中的用户。用户包括完整的工作区成员、访客和集成。
    """
    # 始终存在的字段
    object: str = "user"
    id: str = ""
    
    # 可选字段
    type: Optional[str] = None
    name: Optional[str] = None
    avatar_url: Optional[str] = None
    person: Optional[Dict[str, Any]] = None
    bot: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        """将User对象转换为字典格式（用于API请求）"""
        result = {
            "object": self.object,
            "id": self.id
        }
        
        # 只有当字段有值时才添加到结果中
        if self.type is not None:
            result["type"] = self.type
        if self.name is not None:
            result["name"] = self.name
        if self.avatar_url is not None:
            result["avatar_url"] = self.avatar_url
        if self.person is not None:
            result["person"] = self.person
        if self.bot is not None:
            result["bot"] = self.bot
            
        return result

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        """从字典数据创建User对象（用于解析API响应）"""
        return cls(
            object=data.get("object", "user"),
            id=data.get("id", ""),
            type=data.get("type"),
            name=data.get("name"),
            avatar_url=data.get("avatar_url"),
            person=data.get("person"),
            bot=data.get("bot")
        )