import asyncio
from services.marketing_service import MarketingService
from schemas.request import MarketingRequest

async def main():
    service = MarketingService()
    
    request = MarketingRequest(
        product_name="智能AI写作助手",
        product_description="一款基于GPT-4的智能写作工具，支持多种场景的内容创作，包括营销文案、报告撰写、文章生成等",
        key_selling_points=["AI智能生成", "多场景适配", "一键导出", "支持多种语言"],
        target_audience="市场营销人员、内容创作者、企业白领",
        marketing_goal="提升产品知名度，促进用户注册",
        platforms=["wechat", "xiaohongshu", "douyin"],
        content_styles=["professional", "casual"],
        tone="friendly",
        word_count=200
    )
    
    print("正在生成营销文案...")
    response = await service.generate_marketing_content(request)
    
    print(f"\n=== 创意文案 ===")
    print(response.original_content)
    
    print("\n=== 平台适配内容 ===")
    for pc in response.platform_contents:
        print(f"\n【{pc.platform}】")
        print(pc.content)
        print(f"预估效果: {pc.estimated_engagement}")
    
    print("\n=== 优化建议 ===")
    for i, suggestion in enumerate(response.optimization_suggestions, 1):
        print(f"{i}. {suggestion}")
    
    print(f"\n=== Token使用统计 ===")
    for key, value in response.token_usage.items():
        print(f"{key}: {value} tokens")
    print(f"总计: {response.token_usage['total']} tokens")

if __name__ == "__main__":
    asyncio.run(main())