# file.py
# 基于 https://developers.notion.com/reference/file-object 实现
from typing import Optional, Dict, Any
from dataclasses import dataclass
from enum import Enum


class FileType(Enum):
    """文件类型枚举"""
    FILE = "file"  # Notion托管的文件
    FILE_UPLOAD = "file_upload"  # 通过API上传的文件
    EXTERNAL = "external"  # 外部文件


@dataclass
class File:
    """文件对象类，表示Notion API中的File object
    
    根据Notion API文档定义:
    https://developers.notion.com/reference/file-object
    """
    type: FileType
    file: Optional[Dict[str, str]] = None  # Notion托管文件的信息
    file_upload: Optional[Dict[str, str]] = None  # API上传文件的信息
    external: Optional[Dict[str, str]] = None  # 外部文件的信息
    
    def to_dict(self) -> Dict[str, Any]:
        """将File对象转换为字典格式
        
        Returns:
            Dict[str, Any]: 符合Notion API格式的字典
        """
        result = {"type": self.type.value}
        
        if self.type == FileType.FILE and self.file is not None:
            result["file"] = self.file
        elif self.type == FileType.FILE_UPLOAD and self.file_upload is not None:
            result["file_upload"] = self.file_upload
        elif self.type == FileType.EXTERNAL and self.external is not None:
            result["external"] = self.external
            
        return result
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'File':
        """从字典数据创建File对象
        
        Args:
            data (Dict[str, Any]): 字典数据
            
        Returns:
            File: 创建的File实例
        """
        file_type = FileType(data["type"])
        
        return cls(
            type=file_type,
            file=data.get("file"),
            file_upload=data.get("file_upload"),
            external=data.get("external")
        )
    
    @classmethod
    def notion_hosted(cls, url: str, expiry_time: str) -> 'File':
        """创建Notion托管的文件对象
        
        Args:
            url (str): 文件的临时URL
            expiry_time (str): URL过期时间 (ISO 8601格式)
            
        Returns:
            File: Notion托管的文件对象
        """
        return cls(
            type=FileType.FILE,
            file={
                "url": url,
                "expiry_time": expiry_time
            },
            file_upload=None,
            external=None
        )
    
    @classmethod
    def api_uploaded(cls, id: str) -> 'File':
        """创建通过API上传的文件对象
        
        Args:
            id (str): 文件上传ID
            
        Returns:
            File: API上传的文件对象
        """
        return cls(
            type=FileType.FILE_UPLOAD,
            file=None,
            file_upload={
                "id": id
            },
            external=None
        )
    
    @classmethod
    def external(cls, url: str) -> 'File':
        """创建外部文件对象
        
        Args:
            url (str): 外部文件的URL
            
        Returns:
            File: 外部文件对象
        """
        return cls(
            type=FileType.EXTERNAL,
            file=None,
            file_upload=None,
            external={
                "url": url
            }
        )