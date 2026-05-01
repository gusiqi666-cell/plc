# Smart Marketing Content Platform

基于多Agent协作的智能营销文案创作平台，利用AI技术自动生成高质量的营销内容。

## 功能特性

- **需求分析Agent**: 自动分析产品特性、目标受众和营销目标
- **创意生成Agent**: 根据需求生成多种风格的创意文案
- **平台适配Agent**: 将文案适配到不同社交媒体平台
- **优化建议Agent**: 提供A/B测试方案和改进建议
- **多平台支持**: 微信、微博、小红书、抖音、知乎、Twitter
- **多风格支持**: 专业、休闲、幽默、情感、技术、故事性

## 技术架构

```
┌─────────────────────────────────────────────────────────────┐
│                    API Layer (FastAPI)                      │
├─────────────────────────────────────────────────────────────┤
│                    Service Layer                            │
│           MarketingService (多Agent协调节点)                 │
├─────────────────────────────────────────────────────────────┤
│                      Agent Layer                            │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │ DemandAgent │→│CreativeAgent│→│PlatformAgent│→          │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
│                                   │                         │
│                                   ↓                         │
│                          ┌─────────────┐                    │
│                          │OptimizeAgent│                    │
│                          └─────────────┘                    │
├─────────────────────────────────────────────────────────────┤
│                     LLM Provider (GPT-4)                    │
└─────────────────────────────────────────────────────────────┘
```

## 快速开始

### 环境要求

- Python 3.10+
- OpenAI API Key

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的 OpenAI API Key：

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4-turbo-preview
MAX_TOKENS=4096
TEMPERATURE=0.7
```

### 运行服务

```bash
python app.py
```

服务启动后访问 http://localhost:8000/docs 查看API文档。

### 运行示例

```bash
python main.py
```

## API接口

### 生成营销文案

**POST** `/marketing/generate`

请求示例：

```json
{
    "product_name": "智能AI写作助手",
    "product_description": "一款基于GPT-4的智能写作工具",
    "key_selling_points": ["AI智能生成", "多场景适配", "一键导出"],
    "target_audience": "市场营销人员、内容创作者",
    "marketing_goal": "提升产品知名度",
    "platforms": ["wechat", "xiaohongshu", "douyin"],
    "content_styles": ["professional", "casual"],
    "tone": "friendly",
    "word_count": 200
}
```

响应示例：

```json
{
    "request_id": "uuid",
    "product_name": "智能AI写作助手",
    "original_content": "生成的创意文案...",
    "platform_contents": [
        {"platform": "wechat", "content": "适配后的文案..."},
        {"platform": "xiaohongshu", "content": "适配后的文案..."}
    ],
    "optimization_suggestions": ["建议1", "建议2"],
    "token_usage": {"total": 1200, ...},
    "created_at": "2024-01-01T00:00:00Z"
}
```

### 获取支持的平台

**GET** `/marketing/platforms`

### 获取支持的内容风格

**GET** `/marketing/styles`

## 项目结构

```
.
├── agents/                 # Agent模块
│   ├── __init__.py
│   ├── demand_agent.py     # 需求分析Agent
│   ├── creative_agent.py   # 创意生成Agent
│   ├── platform_agent.py   # 平台适配Agent
│   └── optimization_agent.py # 优化建议Agent
├── schemas/               # 数据模型
│   ├── __init__.py
│   ├── request.py         # 请求模型
│   └── response.py        # 响应模型
├── services/              # 服务层
│   └── marketing_service.py # 营销服务
├── routes/               # 路由层
│   └── marketing.py      # 营销路由
├── app.py                # FastAPI应用入口
├── main.py               # 命令行示例
├── config.py             # 配置管理
├── requirements.txt      # 依赖列表
└── .env.example          # 环境变量模板
```

## 核心工作流程

1. **需求分析**: 解析产品信息、目标受众和营销目标
2. **创意生成**: 基于分析结果生成多种风格的文案
3. **平台适配**: 根据各平台特性调整文案格式和风格
4. **优化建议**: 提供数据驱动的改进建议和A/B测试方案

## License

MIT