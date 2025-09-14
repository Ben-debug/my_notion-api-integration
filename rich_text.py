# rich_text.py
# https://developers.notion.com/reference/rich-text
from typing import Optional, Union, Dict, Any, List
from dataclasses import dataclass
from enum import Enum

class RichTextType(Enum):
    TEXT = "text"
    MENTION = "mention"
    EQUATION = "equation"

class Color(Enum):
    DEFAULT = "default"
    GRAY = "gray"
    BROWN = "brown"
    ORANGE = "orange"
    YELLOW = "yellow"
    GREEN = "green"
    BLUE = "blue"
    PURPLE = "purple"
    PINK = "pink"
    RED = "red"
    GRAY_BACKGROUND = "gray_background"
    BROWN_BACKGROUND = "brown_background"
    ORANGE_BACKGROUND = "orange_background"
    YELLOW_BACKGROUND = "yellow_background"
    GREEN_BACKGROUND = "green_background"
    BLUE_BACKGROUND = "blue_background"
    PURPLE_BACKGROUND = "purple_background"
    PINK_BACKGROUND = "pink_background"
    RED_BACKGROUND = "red_background"

@dataclass
class Annotations:
    bold: Optional[bool] = False
    italic: Optional[bool] = False
    strikethrough: Optional[bool] = False
    underline: Optional[bool] = False
    code: Optional[bool] = False
    color: Optional[Color] = Color.DEFAULT
    
    def to_dict(self) -> Dict[str, Any]:
        """将Annotations对象转换为字典格式"""
        return {
            "bold": self.bold or False,
            "italic": self.italic or False,
            "strikethrough": self.strikethrough or False,
            "underline": self.underline or False,
            "code": self.code or False,
            "color": (self.color.value if self.color else Color.DEFAULT.value)
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Annotations':
        """从字典数据创建Annotations对象"""
        color = Color.DEFAULT
        if "color" in data:
            try:
                color = Color(data["color"])
            except ValueError:
                color = Color.DEFAULT
                
        return cls(
            bold=data.get("bold", False),
            italic=data.get("italic", False),
            strikethrough=data.get("strikethrough", False),
            underline=data.get("underline", False),
            code=data.get("code", False),
            color=color
        )

@dataclass
class TextContent:
    content: str
    link: Optional[Dict[str, str]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将TextContent对象转换为字典格式"""
        result = {"content": self.content}
        # 即使link为None，也要包含在结果中
        result["link"] = self.link
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TextContent':
        """从字典数据创建TextContent对象"""
        return cls(
            content=data.get("content", ""),
            link=data.get("link")
        )

@dataclass
class TextRichText:
    type: RichTextType = RichTextType.TEXT
    text: TextContent = None
    annotations: Optional[Annotations] = None
    plain_text: Optional[str] = None
    href: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将TextRichText对象转换为字典格式"""
        result = {"type": self.type.value}
        
        if self.text is not None:
            result["text"] = self.text.to_dict()
            
        if self.annotations is not None:
            result["annotations"] = self.annotations.to_dict()
        else:
            result["annotations"] = Annotations().to_dict()
            
        if self.plain_text is not None:
            result["plain_text"] = self.plain_text
        else:
            result["plain_text"] = self.text.content if self.text else ""
            
        # 即使href为None，也要包含在结果中
        result["href"] = self.href
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TextRichText':
        """从字典数据创建TextRichText对象"""
        text = None
        if "text" in data:
            text = TextContent.from_dict(data["text"])
            
        annotations = None
        if "annotations" in data:
            annotations = Annotations.from_dict(data["annotations"])
            
        return cls(
            type=RichTextType.TEXT,
            text=text,
            annotations=annotations,
            plain_text=data.get("plain_text"),
            href=data.get("href")
        )

@dataclass
class Equation:
    expression: str
    
    def to_dict(self) -> Dict[str, Any]:
        """将Equation对象转换为字典格式"""
        return {"expression": self.expression}
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Equation':
        """从字典数据创建Equation对象"""
        return cls(expression=data.get("expression", ""))

@dataclass
class EquationRichText:
    type: RichTextType = RichTextType.EQUATION
    equation: Equation = None
    annotations: Optional[Annotations] = None
    plain_text: Optional[str] = None
    href: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将EquationRichText对象转换为字典格式"""
        result = {"type": self.type.value}
        
        if self.equation is not None:
            result["equation"] = self.equation.to_dict()
            
        if self.annotations is not None:
            result["annotations"] = self.annotations.to_dict()
        else:
            result["annotations"] = Annotations().to_dict()
            
        if self.plain_text is not None:
            result["plain_text"] = self.plain_text
        else:
            result["plain_text"] = self.equation.expression if self.equation else ""
            
        # 即使href为None，也要包含在结果中
        result["href"] = self.href
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'EquationRichText':
        """从字典数据创建EquationRichText对象"""
        equation = None
        if "equation" in data:
            equation = Equation.from_dict(data["equation"])
            
        annotations = None
        if "annotations" in data:
            annotations = Annotations.from_dict(data["annotations"])
            
        return cls(
            type=RichTextType.EQUATION,
            equation=equation,
            annotations=annotations,
            plain_text=data.get("plain_text"),
            href=data.get("href")
        )

class MentionType(Enum):
    USER = "user"
    PAGE = "page"
    DATABASE = "database"
    DATE = "date"
    LINK_PREVIEW = "link_preview"
    TEMPLATE_MENTION = "template_mention"

class TemplateMentionType(Enum):
    TEMPLATE_MENTION_DATE = "template_mention_date"
    TEMPLATE_MENTION_USER = "template_mention_user"

class TemplateMentionDateType(Enum):
    TODAY = "today"
    NOW = "now"

class TemplateMentionUserType(Enum):
    ME = "me"

@dataclass
class Mention:
    type: MentionType
    # 根据不同类型，这里会包含不同的属性
    # 如 user, page, database, date, link_preview 等
    
    def to_dict(self) -> Dict[str, Any]:
        """将Mention对象转换为字典格式"""
        result = {"type": self.type.value}
        
        # 根据具体子类类型添加相应的字段
        if isinstance(self, UserMention) and self.user is not None:
            result["user"] = self.user
        elif isinstance(self, PageMention) and self.page is not None:
            result["page"] = self.page
        elif isinstance(self, DatabaseMention) and self.database is not None:
            result["database"] = self.database
        elif isinstance(self, DateMention) and self.date is not None:
            result["date"] = self.date
        elif isinstance(self, LinkPreviewMention) and self.link_preview is not None:
            result["link_preview"] = self.link_preview
        elif isinstance(self, TemplateMention) and self.template_mention is not None:
            result["template_mention"] = self.template_mention
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Mention':
        """从字典数据创建Mention对象"""
        mention_type = None
        if "type" in data:
            try:
                mention_type = MentionType(data["type"])
            except ValueError:
                return cls(type=MentionType.USER)  # 默认返回USER类型
        
        # 根据类型创建相应的子类实例
        if mention_type == MentionType.USER:
            return UserMention.from_dict(data)
        elif mention_type == MentionType.PAGE:
            return PageMention.from_dict(data)
        elif mention_type == MentionType.DATABASE:
            return DatabaseMention.from_dict(data)
        elif mention_type == MentionType.DATE:
            return DateMention.from_dict(data)
        elif mention_type == MentionType.LINK_PREVIEW:
            return LinkPreviewMention.from_dict(data)
        elif mention_type == MentionType.TEMPLATE_MENTION:
            return TemplateMention.from_dict(data)
        else:
            # 默认返回基类实例
            return cls(type=mention_type)

@dataclass
class UserMention(Mention):
    user: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将UserMention对象转换为字典格式"""
        result = super().to_dict()
        if self.user is not None:
            result["user"] = self.user
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'UserMention':
        """从字典数据创建UserMention对象"""
        return cls(
            type=MentionType.USER,
            user=data.get("user")
        )

@dataclass
class PageMention(Mention):
    page: Dict[str, str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将PageMention对象转换为字典格式"""
        result = super().to_dict()
        if self.page is not None:
            result["page"] = self.page
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'PageMention':
        """从字典数据创建PageMention对象"""
        return cls(
            type=MentionType.PAGE,
            page=data.get("page")
        )

@dataclass
class DatabaseMention(Mention):
    database: Dict[str, str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将DatabaseMention对象转换为字典格式"""
        result = super().to_dict()
        if self.database is not None:
            result["database"] = self.database
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DatabaseMention':
        """从字典数据创建DatabaseMention对象"""
        return cls(
            type=MentionType.DATABASE,
            database=data.get("database")
        )

@dataclass
class DateMention(Mention):
    date: Dict[str, Any] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将DateMention对象转换为字典格式"""
        result = super().to_dict()
        if self.date is not None:
            result["date"] = self.date
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DateMention':
        """从字典数据创建DateMention对象"""
        return cls(
            type=MentionType.DATE,
            date=data.get("date")
        )

@dataclass
class LinkPreviewMention(Mention):
    link_preview: Dict[str, str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将LinkPreviewMention对象转换为字典格式"""
        result = super().to_dict()
        if self.link_preview is not None:
            result["link_preview"] = self.link_preview
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LinkPreviewMention':
        """从字典数据创建LinkPreviewMention对象"""
        return cls(
            type=MentionType.LINK_PREVIEW,
            link_preview=data.get("link_preview")
        )

@dataclass
class TemplateMention(Mention):
    template_mention: Dict[str, Any] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将TemplateMention对象转换为字典格式"""
        result = super().to_dict()
        if self.template_mention is not None:
            result["template_mention"] = self.template_mention
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TemplateMention':
        """从字典数据创建TemplateMention对象"""
        return cls(
            type=MentionType.TEMPLATE_MENTION,
            template_mention=data.get("template_mention")
        )

@dataclass
class MentionRichText:
    type: RichTextType = RichTextType.MENTION
    mention: Mention = None
    annotations: Optional[Annotations] = None
    plain_text: Optional[str] = None
    href: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """将MentionRichText对象转换为字典格式"""
        result = {"type": self.type.value}
        
        if self.mention is not None:
            result["mention"] = self.mention.to_dict()
            
        if self.annotations is not None:
            result["annotations"] = self.annotations.to_dict()
        else:
            result["annotations"] = Annotations().to_dict()
            
        if self.plain_text is not None:
            result["plain_text"] = self.plain_text
            
        # 即使href为None，也要包含在结果中
        result["href"] = self.href
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'MentionRichText':
        """从字典数据创建MentionRichText对象"""
        mention = None
        if "mention" in data:
            mention = Mention.from_dict(data["mention"])
            
        annotations = None
        if "annotations" in data:
            annotations = Annotations.from_dict(data["annotations"])
            
        return cls(
            type=RichTextType.MENTION,
            mention=mention,
            annotations=annotations,
            plain_text=data.get("plain_text"),
            href=data.get("href")
        )

# RichText可以是三种类型中的任意一种
RichText = Union[TextRichText, MentionRichText, EquationRichText]

class RichTextBuilder:
    """
    用于构建RichText对象的辅助类
    """
    
    @staticmethod
    def text(content: str, link: Optional[str] = None, annotations: Optional[Annotations] = None) -> TextRichText:
        text_content = TextContent(content=content, link={"url": link} if link else None)
        return TextRichText(
            type=RichTextType.TEXT,
            text=text_content,
            annotations=annotations,
            plain_text=content
        )
    
    @staticmethod
    def equation(expression: str, annotations: Optional[Annotations] = None) -> EquationRichText:
        equation = Equation(expression=expression)
        return EquationRichText(
            type=RichTextType.EQUATION,
            equation=equation,
            annotations=annotations,
            plain_text=expression
        )
    
    @staticmethod
    def mention(mention: Mention, annotations: Optional[Annotations] = None) -> MentionRichText:
        return MentionRichText(
            type=RichTextType.MENTION,
            mention=mention,
            annotations=annotations,
            plain_text="Mention"  # 默认plain_text
        )

# 使用示例
if __name__ == "__main__":
    # 创建普通文本
    simple_text = RichTextBuilder.text("Hello world")
    
    # 创建带链接的文本
    linked_text = RichTextBuilder.text("Notion", "https://notion.so")
    
    # 创建带注释的文本
    bold_text = RichTextBuilder.text(
        "Bold text", 
        annotations=Annotations(bold=True, color=Color.BLUE)
    )
    
    # 创建公式
    equation = RichTextBuilder.equation("E = mc^2")
    
    # 创建页面提及
    page_mention = RichTextBuilder.mention(
        PageMention(type=MentionType.PAGE, page={"id": "some-page-id"})
    )