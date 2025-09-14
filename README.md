# Notion API Integration

这是一个用于与Notion API交互的Python客户端库。该库提供了对Notion各种功能的封装，包括页面、数据库、块等操作。

## 功能特性

- 页面操作（创建、更新、检索、归档）
- 数据库操作（创建、更新、检索）
- 块操作（创建、更新、检索）
- 搜索功能
- 认证支持
- 异常处理
- 数据模型封装

## 安装

```bash
# 克隆仓库
git clone <repository-url>

# 安装依赖（如果有的话）
pip install -r requirements.txt
```

## 使用示例

```python
from notion_api_client import NotionAPIClient
from notion_page_api import NotionPageAPI

# 初始化客户端
client = NotionAPIClient("your-api-key")

# 创建页面API实例
page_api = NotionPageAPI("your-api-key")

# 创建页面
page_data = {
    "parent": {"type": "page_id", "page_id": "parent-page-id"},
    "properties": {
        "title": {
            "title": [
                {
                    "text": {
                        "content": "New Page Title"
                    }
                }
            ]
        }
    }
}

new_page = page_api.create_page(page_data)
print(f"Created page with ID: {new_page['id']}")
```

## 运行测试

```bash
# 运行所有测试
python -m unittest discover

# 运行特定测试文件
python -m unittest test_notion_page_api.py
```

## 项目结构

```
.
├── api/                    # API封装模块
├── exceptions/             # 异常处理模块
├── models/                 # 数据模型
├── tests/                  # 测试文件
├── README.md              # 项目说明
└── requirements.txt       # 依赖列表
```

## 开发

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情