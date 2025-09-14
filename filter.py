# filter.py
"""Notion API过滤器对象，用于构建和验证数据源查询过滤条件"""
from typing import Dict, Any, List, Union, Optional
from dataclasses import dataclass, field
from enum import Enum
import re


class FilterConditionType(Enum):
    """过滤条件类型枚举"""
    CHECKBOX = "checkbox"
    DATE = "date"
    FILES = "files"
    FORMULA = "formula"
    MULTI_SELECT = "multi_select"
    NUMBER = "number"
    PEOPLE = "people"
    PHONE_NUMBER = "phone_number"
    RELATION = "relation"
    RICH_TEXT = "rich_text"
    SELECT = "select"
    STATUS = "status"
    TITLE = "title"
    URL = "url"
    EMAIL = "email"
    CREATED_TIME = "created_time"
    LAST_EDITED_TIME = "last_edited_time"


@dataclass
class Filter:
    """Notion数据源过滤器对象"""
    
    # 复合过滤器字段
    and_filters: Optional[List['Filter']] = None
    or_filters: Optional[List['Filter']] = None
    
    # 属性过滤器字段
    property_name: Optional[str] = None
    condition_type: Optional[FilterConditionType] = None
    condition_value: Optional[Dict[str, Any]] = None
    
    def __post_init__(self):
        """初始化后验证过滤器对象"""
        # 只有在需要时才自动验证
        pass
    
    def validate(self) -> None:
        """验证过滤器对象是否符合Notion API规范"""
        # 检查是否为复合过滤器
        is_compound = self.and_filters is not None or self.or_filters is not None
        # 检查是否为属性过滤器
        is_property = self.property_name is not None and self.condition_type is not None
        
        # 必须是复合过滤器或属性过滤器之一，但不能同时是
        if is_compound == is_property:
            raise ValueError("Filter must be either a compound filter or a property filter, but not both")
            
        # 如果是复合过滤器
        if is_compound:
            if self.and_filters is not None:
                if not isinstance(self.and_filters, list):
                    raise ValueError("and_filters must be a list of Filter objects")
                for f in self.and_filters:
                    if not isinstance(f, Filter):
                        raise ValueError("All items in and_filters must be Filter objects")
                    f.validate()
            elif self.or_filters is not None:
                if not isinstance(self.or_filters, list):
                    raise ValueError("or_filters must be a list of Filter objects")
                for f in self.or_filters:
                    if not isinstance(f, Filter):
                        raise ValueError("All items in or_filters must be Filter objects")
                    f.validate()
        
        # 如果是属性过滤器
        if is_property:
            if not isinstance(self.property_name, str):
                raise ValueError("property_name must be a string")
            
            if not isinstance(self.condition_type, FilterConditionType):
                raise ValueError("condition_type must be a FilterConditionType enum")
                
            if not isinstance(self.condition_value, dict):
                raise ValueError("condition_value must be a dictionary")
    
    @classmethod
    def from_dict(cls, filter_dict: Dict[str, Any]) -> 'Filter':
        """从字典创建Filter对象
        
        Args:
            filter_dict (Dict[str, Any]): 过滤器字典
            
        Returns:
            Filter: Filter对象
        """
        # 复合过滤器
        if "and" in filter_dict:
            and_filters = [cls.from_dict(f) for f in filter_dict["and"]]
            return cls(and_filters=and_filters)
        elif "or" in filter_dict:
            or_filters = [cls.from_dict(f) for f in filter_dict["or"]]
            return cls(or_filters=or_filters)
        
        # 属性过滤器
        if "property" in filter_dict:
            property_name = filter_dict["property"]
            condition_type = None
            condition_value = None
            
            # 查找条件类型和值
            valid_types = {t.value for t in FilterConditionType}
            for key, value in filter_dict.items():
                if key in valid_types:
                    condition_type = FilterConditionType(key)
                    condition_value = value
                    break
            
            if condition_type is None:
                raise ValueError(f"Invalid filter condition type in {filter_dict}")
                
            return cls(
                property_name=property_name,
                condition_type=condition_type,
                condition_value=condition_value
            )
        
        raise ValueError(f"Invalid filter dictionary: {filter_dict}")
    
    def to_dict(self) -> Dict[str, Any]:
        """将Filter对象转换为字典
        
        Returns:
            Dict[str, Any]: 过滤器字典
        """
        # 复合过滤器
        if self.and_filters is not None:
            return {
                "and": [f.to_dict() for f in self.and_filters]
            }
        elif self.or_filters is not None:
            return {
                "or": [f.to_dict() for f in self.or_filters]
            }
        
        # 属性过滤器
        if self.property_name is not None and self.condition_type is not None:
            return {
                "property": self.property_name,
                self.condition_type.value: self.condition_value
            }
        
        raise ValueError("Filter is not properly initialized")
    
    @classmethod
    def and_filter(cls, filters: List['Filter']) -> 'Filter':
        """创建AND复合过滤器
        
        Args:
            filters (List[Filter]): 过滤器列表
            
        Returns:
            Filter: AND复合过滤器
        """
        return cls(and_filters=filters)
    
    @classmethod
    def or_filter(cls, filters: List['Filter']) -> 'Filter':
        """创建OR复合过滤器
        
        Args:
            filters (List[Filter]): 过滤器列表
            
        Returns:
            Filter: OR复合过滤器
        """
        return cls(or_filters=filters)
    
    @classmethod
    def property_filter(cls, property_name: str, condition_type: FilterConditionType, 
                       condition_value: Dict[str, Any]) -> 'Filter':
        """创建属性过滤器
        
        Args:
            property_name (str): 属性名称
            condition_type (FilterConditionType): 条件类型
            condition_value (Dict[str, Any]): 条件值
            
        Returns:
            Filter: 属性过滤器
        """
        return cls(
            property_name=property_name,
            condition_type=condition_type,
            condition_value=condition_value
        )
    
    def validate_api_compliance(self) -> None:
        """验证过滤器是否符合Notion API规范
        
        Raises:
            ValueError: 当过滤器不符合规范时抛出异常
        """
        # 复合过滤器验证
        if self.and_filters is not None:
            for filter_obj in self.and_filters:
                filter_obj.validate_api_compliance()
        elif self.or_filters is not None:
            for filter_obj in self.or_filters:
                filter_obj.validate_api_compliance()
        else:
            # 属性过滤器验证
            if self.property_name is None:
                raise ValueError("Property filter must contain 'property' field")
                
            if not isinstance(self.property_name, str):
                raise ValueError("'property' field must be a string")
                
            # 检查是否包含有效的属性类型过滤条件
            valid_property_types = {t.value for t in FilterConditionType}
            
            if self.condition_type is None or self.condition_type.value not in valid_property_types:
                raise ValueError(f"Filter must contain one of the valid property types: {valid_property_types}")
            
            # 验证特定类型的条件值
            self._validate_condition_value()
    
    def _validate_condition_value(self) -> None:
        """验证特定类型的条件值是否符合Notion API规范"""
        if self.condition_type == FilterConditionType.CHECKBOX:
            self._validate_checkbox_condition()
        elif self.condition_type == FilterConditionType.DATE:
            self._validate_date_condition()
        elif self.condition_type == FilterConditionType.FILES:
            self._validate_files_condition()
        elif self.condition_type == FilterConditionType.MULTI_SELECT:
            self._validate_multi_select_condition()
        elif self.condition_type == FilterConditionType.NUMBER:
            self._validate_number_condition()
        elif self.condition_type in [FilterConditionType.RICH_TEXT, FilterConditionType.TITLE, 
                                    FilterConditionType.URL, FilterConditionType.EMAIL, 
                                    FilterConditionType.PHONE_NUMBER, FilterConditionType.SELECT]:
            self._validate_text_condition()
        elif self.condition_type == FilterConditionType.PEOPLE:
            self._validate_people_condition()
        elif self.condition_type == FilterConditionType.RELATION:
            self._validate_relation_condition()
        elif self.condition_type == FilterConditionType.STATUS:
            self._validate_status_condition()
        elif self.condition_type in [FilterConditionType.CREATED_TIME, FilterConditionType.LAST_EDITED_TIME]:
            self._validate_timestamp_condition()
        elif self.condition_type == FilterConditionType.FORMULA:
            self._validate_formula_condition()
    
    def _validate_checkbox_condition(self) -> None:
        """验证checkbox类型的条件值"""
        valid_fields = {"equals", "does_not_equal"}
        for field in self.condition_value.keys():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for checkbox filter. Valid fields: {valid_fields}")
            
            if not isinstance(self.condition_value[field], bool):
                raise ValueError(f"Field '{field}' must be a boolean value")
    
    def _validate_date_condition(self) -> None:
        """验证date类型的条件值"""
        valid_fields = {
            "after", "before", "equals", "on_or_before", "on_or_after",
            "is_empty", "is_not_empty", "past_week", "past_month", "past_year",
            "next_week", "next_month", "next_year", "this_week"
        }
        date_fields = {"after", "before", "equals", "on_or_before", "on_or_after"}
        boolean_fields = {"is_empty", "is_not_empty"}
        empty_object_fields = {
            "past_week", "past_month", "past_year", "next_week", 
            "next_month", "next_year", "this_week"
        }
        
        for field, value in self.condition_value.items():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for date filter. Valid fields: {valid_fields}")
            
            if field in date_fields:
                if not isinstance(value, str):
                    raise ValueError(f"Field '{field}' must be a string (ISO 8601 date)")
                # 简单的日期格式验证
                if not re.match(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}(\.\d{3})?([+-]\d{2}:\d{2})?)?$", value):
                    print(f"Warning: Date format '{value}' may not be valid ISO 8601 format")
            
            elif field in boolean_fields:
                if value is not True:
                    raise ValueError(f"Field '{field}' must be true")
            
            elif field in empty_object_fields:
                if value != {}:
                    raise ValueError(f"Field '{field}' must be an empty object {{}}")
    
    def _validate_files_condition(self) -> None:
        """验证files类型的条件值"""
        valid_fields = {"is_empty", "is_not_empty"}
        for field in self.condition_value.keys():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for files filter. Valid fields: {valid_fields}")
            
            if self.condition_value[field] is not True:
                raise ValueError(f"Field '{field}' must be true")
    
    def _validate_multi_select_condition(self) -> None:
        """验证multi_select类型的条件值"""
        valid_fields = {"contains", "does_not_contain", "is_empty", "is_not_empty"}
        string_fields = {"contains", "does_not_contain"}
        boolean_fields = {"is_empty", "is_not_empty"}
        
        for field, value in self.condition_value.items():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for multi_select filter. Valid fields: {valid_fields}")
            
            if field in string_fields:
                if not isinstance(value, str):
                    raise ValueError(f"Field '{field}' must be a string")
            
            elif field in boolean_fields:
                if value is not True:
                    raise ValueError(f"Field '{field}' must be true")
    
    def _validate_number_condition(self) -> None:
        """验证number类型的条件值"""
        valid_fields = {
            "equals", "does_not_equal", "greater_than", 
            "greater_than_or_equal_to", "is_empty", "is_not_empty"
        }
        numeric_fields = {"equals", "does_not_equal", "greater_than", "greater_than_or_equal_to"}
        boolean_fields = {"is_empty", "is_not_empty"}
        
        for field, value in self.condition_value.items():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for number filter. Valid fields: {valid_fields}")
            
            if field in numeric_fields:
                if not isinstance(value, (int, float)):
                    raise ValueError(f"Field '{field}' must be a number")
            
            elif field in boolean_fields:
                if value is not True:
                    raise ValueError(f"Field '{field}' must be true")
    
    def _validate_text_condition(self) -> None:
        """验证文本类型（rich_text, title, url, email, phone_number, select）的条件值"""
        valid_fields = {
            "equals", "does_not_equal", "contains", "does_not_contain",
            "starts_with", "ends_with", "is_empty", "is_not_empty"
        }
        string_fields = {"equals", "does_not_equal", "contains", "does_not_contain", "starts_with", "ends_with"}
        boolean_fields = {"is_empty", "is_not_empty"}
        
        for field, value in self.condition_value.items():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for {self.condition_type.value} filter. Valid fields: {valid_fields}")
            
            if field in string_fields:
                if not isinstance(value, str):
                    raise ValueError(f"Field '{field}' must be a string")
            
            elif field in boolean_fields:
                if value is not True:
                    raise ValueError(f"Field '{field}' must be true")
    
    def _validate_people_condition(self) -> None:
        """验证people类型的条件值"""
        valid_fields = {"is_empty", "is_not_empty"}
        for field in self.condition_value.keys():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for people filter. Valid fields: {valid_fields}")
            
            if self.condition_value[field] is not True:
                raise ValueError(f"Field '{field}' must be true")
    
    def _validate_relation_condition(self) -> None:
        """验证relation类型的条件值"""
        valid_fields = {"is_empty", "is_not_empty"}
        for field in self.condition_value.keys():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for relation filter. Valid fields: {valid_fields}")
            
            if self.condition_value[field] is not True:
                raise ValueError(f"Field '{field}' must be true")
    
    def _validate_status_condition(self) -> None:
        """验证status类型的条件值"""
        valid_fields = {"equals", "does_not_equal", "is_empty", "is_not_empty"}
        string_fields = {"equals", "does_not_equal"}
        boolean_fields = {"is_empty", "is_not_empty"}
        
        for field, value in self.condition_value.items():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for status filter. Valid fields: {valid_fields}")
            
            if field in string_fields:
                if not isinstance(value, str):
                    raise ValueError(f"Field '{field}' must be a string")
            
            elif field in boolean_fields:
                if value is not True:
                    raise ValueError(f"Field '{field}' must be true")
    
    def _validate_timestamp_condition(self) -> None:
        """验证timestamp类型（created_time, last_edited_time）的条件值"""
        valid_fields = {"is_empty", "is_not_empty"}
        for field in self.condition_value.keys():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for {self.condition_type.value} filter. Valid fields: {valid_fields}")
            
            if self.condition_value[field] is not True:
                raise ValueError(f"Field '{field}' must be true")
    
    def _validate_formula_condition(self) -> None:
        """验证formula类型的条件值"""
        valid_fields = {"checkbox", "date", "number", "string"}
        for field in self.condition_value.keys():
            if field not in valid_fields:
                raise ValueError(f"Invalid field '{field}' for formula filter. Valid fields: {valid_fields}")
            
            # 对于formula，我们不深入验证子条件，因为它们可能很复杂
            # 用户需要确保子条件是有效的