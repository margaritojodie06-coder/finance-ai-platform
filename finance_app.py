# finance_app.py - 完整的AI金融分析平台
import streamlit as st
import plotly.graph_objects as go
import numpy as np
import time
import random
from datetime import datetime

# ========== 页面配置 ==========
st.set_page_config(
    page_title="AI金融分析平台 - 孙颖暄",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",  # 设置侧边栏初始为展开状态
    menu_items={
        'Get Help': None,
        'Report a bug': None,
        'About': None
    }
)

# ========== 自定义样式 ==========
st.markdown("""
<style>
    /* 隐藏最上面的白色工具栏 */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* 修复侧边栏展开按钮样式 */
    .st-emotion-cache-1dtefog {
        background: transparent !important;
    }
    
    /* 侧边栏展开按钮颜色 */
    button[title="View fullscreen"] {
        background: transparent !important;
    }
    
    button[title="View fullscreen"]:hover {
        background: rgba(100, 150, 255, 0.1) !important;
    }
    
    /* 侧边栏折叠按钮 */
    button[kind="header"] {
        background: rgba(15, 23, 42, 0.9) !important;
        color: #ffffff !important;
        border: 1px solid rgba(100, 150, 255, 0.2) !important;
    }
    
    button[kind="header"]:hover {
        background: rgba(100, 150, 255, 0.2) !important;
    }
    
    /* 主背景 - 深色背景配浅色文字 */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 确保所有文本元素都是浅色且使用楷体 */
    * {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 覆盖Streamlit默认的深色文本 */
    .stMarkdown, .stText, .stTitle, .stHeader, .stSubheader {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 标题样式 */
    .main-title {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 3rem !important;
        font-weight: bold !important;
        text-align: center !important;
        color: #ffffff !important;
        margin-bottom: 20px !important;
        letter-spacing: 1px !important;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3) !important;
    }
    
    /* 卡片样式 */
    .card {
        background: rgba(20, 20, 40, 0.7) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 16px !important;
        padding: 25px !important;
        margin: 15px 0 !important;
        border: 1px solid rgba(100, 150, 255, 0.2) !important;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        color: #ffffff !important;
    }
    
    /* 确保卡片内所有文字都是白色 */
    .card h1, .card h2, .card h3, .card h4, .card p, .card div {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 副标题样式 */
    .card h2, .card h3 {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        color: #c8e1ff !important;
        border-left: 4px solid #4facfe !important;
        padding-left: 15px !important;
        margin-top: 0 !important;
    }
    
    /* 按钮样式 */
    .stButton > button {
        background: linear-gradient(90deg, #1a2980 0%, #26d0ce 100%) !important;
        color: #ffffff !important;
        border: none !important;
        padding: 14px 35px !important;
        border-radius: 30px !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 18px !important;
        font-weight: bold !important;
        letter-spacing: 1px !important;
        transition: all 0.3s !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 6px 20px rgba(38, 208, 206, 0.4) !important;
        background: linear-gradient(90deg, #26d0ce 0%, #1a2980 100%) !important;
        color: #ffffff !important;
    }
    
    /* 指标卡片 */
    .metric-card {
        background: rgba(30, 40, 80, 0.6) !important;
        border-radius: 12px !important;
        padding: 20px !important;
        text-align: center !important;
        border: 1px solid rgba(100, 150, 255, 0.3) !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        transition: all 0.3s !important;
        color: #ffffff !important;
    }
    
    .metric-card:hover {
        transform: translateY(-5px) !important;
        border-color: #4facfe !important;
        box-shadow: 0 5px 20px rgba(79, 172, 254, 0.3) !important;
    }
    
    /* 确保指标卡内文字都是白色 */
    .metric-card div {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 文本区域 */
    .stTextArea textarea {
        background: rgba(20, 30, 60, 0.7) !important;
        color: #ffffff !important;
        border: 1px solid #4facfe !important;
        border-radius: 10px !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 16px !important;
    }
    
    /* 确保文本区域占位符也是浅色 */
    .stTextArea textarea::placeholder {
        color: #cccccc !important;
    }
    
    /* ========== 标签页样式 ========== */
    /* 标签页容器 */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(20, 30, 60, 0.5) !important;
        border-radius: 10px !important;
        padding: 5px !important;
        gap: 5px !important;
    }
    
    /* 单个标签按钮 */
    .stTabs [data-baseweb="tab"] {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 18px !important;
        font-weight: bold !important;
        color: #c8e1ff !important;
        background: transparent !important;
        border: none !important;
        padding: 10px 20px !important;
        border-radius: 8px !important;
        transition: all 0.3s !important;
    }
    
    /* 鼠标悬停效果 */
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(100, 150, 255, 0.2) !important;
        color: #ffffff !important;
    }
    
    /* 选中标签 */
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(90deg, #1a2980 0%, #26d0ce 100%) !important;
        color: #ffffff !important;
        font-weight: bold !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3) !important;
    }
    
    /* 标签内容 */
    .stTabs [data-baseweb="tab-panel"] {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 移除标签上的小图标 */
    .stTabs [data-baseweb="tab"] div {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 8px !important;
    }
    
    /* ========== 数字输入框样式 ========== */
    .stNumberInput {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    .stNumberInput label {
        color: #c8e1ff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 16px !important;
        font-weight: bold !important;
    }
    
    .stNumberInput input {
        background: rgba(20, 30, 60, 0.7) !important;
        color: #ffffff !important;
        border: 1px solid #4facfe !important;
        border-radius: 8px !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 16px !important;
        padding: 8px 12px !important;
    }
    
    .stNumberInput button {
        background: rgba(100, 150, 255, 0.3) !important;
        color: #ffffff !important;
        border: 1px solid #4facfe !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 18px !important;
        font-weight: bold !important;
    }
    
    .stNumberInput button:hover {
        background: rgba(100, 150, 255, 0.5) !important;
        color: #ffffff !important;
    }
    
    /* 进度条 */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #1a2980 0%, #26d0ce 100%) !important;
    }
    
    /* 侧边栏 */
    section[data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.9) !important;
        border-right: 1px solid rgba(100, 150, 255, 0.2) !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 确保侧边栏文字是白色 */
    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 侧边栏的文本输入框 */
    section[data-testid="stSidebar"] .stTextInput input {
        background: rgba(20, 30, 60, 0.7) !important;
        color: #ffffff !important;
        border: 1px solid #4facfe !important;
        border-radius: 8px !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 分割线 - 修改为更细更透明的样式 */
    hr {
        border: none !important;
        height: 1px !important;
        background: rgba(100, 150, 255, 0.1) !important;
        margin: 20px 0 !important;
    }
    
    /* 移除主页中的深蓝色条 */
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
    }
    
    /* 表格样式 */
    .stDataFrame {
        background: rgba(20, 30, 60, 0.5) !important;
        border-radius: 10px !important;
    }
    
    /* 确保表格文字是白色 */
    .stDataFrame th, .stDataFrame td {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 链接样式 */
    a {
        color: #7bc8ff !important;
        text-decoration: none !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    a:hover {
        color: #a6e2ff !important;
        text-decoration: underline !important;
    }
    
    /* 输入框标签 */
    .stTextInput label, .stSelectbox label, .stSlider label {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        color: #c8e1ff !important;
        font-size: 16px !important;
        font-weight: bold !important;
    }
    
    /* 选择框 */
    .stSelectbox [data-baseweb="select"] {
        background: rgba(20, 30, 60, 0.7) !important;
        color: #ffffff !important;
        border: 1px solid #4facfe !important;
        border-radius: 8px !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 下拉菜单选项 */
    [data-baseweb="popover"] {
        background: rgba(20, 30, 60, 0.9) !important;
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 滑动条 */
    .stSlider [data-baseweb="slider"] {
        color: #4facfe !important;
    }
    
    /* 滑动条标签 */
    .stSlider label {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* Streamlit默认组件文本颜色覆盖 */
    .stAlert, .stSuccess, .stWarning, .stError, .stInfo {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 扩展面板 */
    .streamlit-expanderHeader {
        color: #ffffff !important;
        background: rgba(30, 40, 80, 0.5) !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-weight: bold !important;
    }
    
    /* 扩展内容 */
    .streamlit-expanderContent {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 确保所有段落文字是白色 */
    p {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 16px !important;
        line-height: 1.6 !important;
    }
    
    /* 确保所有列表项文字是白色 */
    li {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        font-size: 16px !important;
        line-height: 1.6 !important;
    }
    
    /* 确保所有小标题文字是白色 */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 特别处理Streamlit的metric组件 */
    [data-testid="stMetricValue"], [data-testid="stMetricLabel"] {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 覆盖Streamlit的markdown容器 */
    .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #ffffff !important;
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 处理代码块 */
    code, pre {
        background: rgba(30, 40, 80, 0.5) !important;
        color: #ffcc99 !important;
        font-family: "Consolas", "Monaco", monospace !important;
    }
    
    /* 修复滑块数字输入 */
    .stSlider input[type="number"] {
        background: rgba(20, 30, 60, 0.7) !important;
        color: #ffffff !important;
        border: 1px solid #4facfe !important;
    }
    
    /* 修复所有按钮的文字 */
    button {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
    }
    
    /* 修复所有输入框文字 */
    input, textarea, select {
        font-family: "楷体", "STKaiti", "KaiTi", serif !important;
        color: #ffffff !important;
    }
    
    /* 移除streamlit默认的padding */
    .main .block-container {
        padding-top: 0.5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-bottom: 1rem !important;
    }
    
    /* 移除顶部空白 */
    .stApp > header {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)

# ========== 侧边栏 ==========
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <div style="font-size: 28px; font-weight: bold;">🏦</div>
        <div style="font-size: 20px; font-weight: bold; margin: 10px 0;">AI金融分析平台</div>
        <div style="color: rgba(255,255,255,0.8); font-family: '楷体', 'STKaiti', 'KaiTi', serif;">中央财经大学</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("### 👤 学生信息")
    st.write("**姓名**: 孙颖暄")
    st.write("**课程**: 人工智能发展与财经应用A")
    st.write("**时间**: " + datetime.now().strftime("%Y-%m-%d"))
    
    st.divider()
    
    # 模拟天数选择
    sim_days = st.slider("模拟天数", 10, 30, 15, 
                         help="选择模拟价格走势的天数")
    
    st.divider()
    
    # 基准价格输入 - 现在应该能看清了
    base_price = st.number_input(
        "基准价格(元)", 
        min_value=1.0, 
        max_value=10000.0, 
        value=100.0, 
        step=10.0,
        help="输入股票当前价格或设定模拟基准价",
        format="%.2f"  # 确保显示两位小数
    )
    
    st.divider()
    
    st.markdown("### 📊 平台说明")
    st.write("""
    本平台基于AI技术分析财经新闻：
    1. 智能识别事件性质
    2. 预测价格走势影响
    3. 生成投资策略建议
    4. 提供风险管理方案
    """)

# ========== 主页面 ==========
st.markdown('<h1 class="main-title">AI金融事件分析平台</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; color: rgba(255,255,255,0.9); font-family: 楷体, STKaiti, KaiTi, serif;">中央财经大学 | 人工智能发展与财经应用A | 孙颖暄</p>', unsafe_allow_html=True)

# ========== 输入区域 ==========
st.markdown("""
<div class="card">
    <div style="display: flex; align-items: center; margin-bottom: 20px;">
        <div style="font-size: 28px; margin-right: 15px;">📝</div>
        <div>
            <h2 style="margin: 0; font-size: 24px; font-family: 楷体, STKaiti, KaiTi, serif;">事件输入与分析</h2>
            <p style="margin: 5px 0 0 0; color: rgba(255,255,255,0.8); font-family: 楷体, STKaiti, KaiTi, serif;">输入财经新闻，AI将智能分析事件影响</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 新闻输入 - 没有预设示例
news = st.text_area(
    " ",
    height=150,
    placeholder="在此输入或粘贴财经新闻...\n例如：贵州茅台发布财报：净利润同比增长25%，营收超预期\n或：特斯拉宣布全球降价8%，电动车市场竞争加剧\n或：苹果Vision Pro首日预订量突破50万台",
    label_visibility="collapsed"
)

# 按钮
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    analyze_btn = st.button("🚀 启动AI智能分析", use_container_width=True)

# ========== 辅助函数：提取公司名称 ==========
def extract_company_from_news(news_text):
    """从新闻中智能提取公司名称"""
    company_keywords = {
        '茅台': '贵州茅台',
        '贵州茅台': '贵州茅台',
        '特斯拉': '特斯拉',
        'Tesla': '特斯拉',
        '苹果': '苹果公司',
        'Apple': '苹果公司',
        '比亚迪': '比亚迪',
        '工商银行': '工商银行',
        '中国平安': '中国平安',
        '腾讯': '腾讯控股',
        '阿里': '阿里巴巴',
        '百度': '百度',
        '京东': '京东',
        '美团': '美团',
        '宁德时代': '宁德时代',
        '华为': '华为',
        '小米': '小米集团',
        '谷歌': '谷歌',
        '微软': '微软',
        '亚马逊': '亚马逊',
        '英伟达': '英伟达',
        '英特尔': '英特尔',
        '台积电': '台积电'
    }
    
    for keyword, company_name in company_keywords.items():
        if keyword in news_text:
            return company_name
    
    # 如果没有识别到特定公司，尝试从新闻开头提取
    words = news_text[:50].split()
    if words:
        first_word = words[0].replace('：', '').replace(':', '').replace('，', '').replace(',', '')
        if len(first_word) > 1:  # 避免单个字
            return first_word
    
    return "相关公司"

# ========== 分析逻辑 ==========
if analyze_btn and news:
    # 提取公司名称
    company = extract_company_from_news(news)
    
    # 加载动画
    with st.spinner("🤖 AI正在深度分析中，请稍候..."):
        progress_bar = st.progress(0)
        for i in range(100):
            progress_bar.progress(i + 1)
            time.sleep(0.02)
        progress_bar.empty()
    
    # 分析逻辑
    positive_words = ['增长', '利好', '上涨', '突破', '成功', '盈利', '超预期', '创新高', '扩张', '增长', 
                     '提升', '改善', '强劲', '复苏', '反弹', '涨停', '牛股', '热门', '大涨', '飙升',
                     '盈利', '赚钱', '收益', '丰收', '翻倍', '暴涨', '利好消息', '业绩', '增持', '买入评级']
    
    negative_words = ['下跌', '利空', '亏损', '下滑', '风险', '警告', '处罚', '调查', '裁员', '下跌',
                     '暴跌', '崩盘', '衰退', '危机', '警告', '违规', '调查', '退市', '跌停', '大跌',
                     '亏损', '赔钱', '损失', '下滑', '疲软', '下跌趋势', '利空消息', '减持', '卖出评级', '破产']
    
    event_type = "中性"
    score = 0
    detected_positive = []
    detected_negative = []
    
    for word in positive_words:
        if word in news:
            event_type = "利好"
            score += 1
            detected_positive.append(word)
    
    for word in negative_words:
        if word in news:
            event_type = "利空"
            score -= 1
            detected_negative.append(word)
    
    # 如果同时检测到正负面词汇，根据数量决定
    if detected_positive and detected_negative:
        if len(detected_positive) > len(detected_negative):
            score = len(detected_positive) - len(detected_negative)
        elif len(detected_negative) > len(detected_positive):
            score = len(detected_positive) - len(detected_negative)
            event_type = "利空"
        else:
            event_type = "中性"
            score = 0
    
    # 确定交易建议
    if event_type == "利好":
        color = "#00d4aa"
        if score >= 3:
            action = "强烈买入"
        else:
            action = "买入"
        impact = min(10, max(6, 5 + score))
    elif event_type == "利空":
        color = "#ff6b6b"
        if score <= -3:
            action = "强烈卖出"
        else:
            action = "卖出"
        impact = min(10, max(1, 5 + score))
    else:
        color = "#94a3b8"
        action = "持有"
        impact = 5
    
    # ========== 结果显示 ==========
    st.success("✅ AI分析完成！生成专业报告")
    
    # 关键指标
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### 📊 关键分析指标")
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_keywords = len(detected_positive) + len(detected_negative)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: rgba(255,255,255,0.8); font-family: 楷体, STKaiti, KaiTi, serif;">事件类型</div>
            <div style="font-size: 28px; font-weight: bold; color: {color}; margin: 8px 0; font-family: 楷体, STKaiti, KaiTi, serif;">{event_type}</div>
            <div style="font-size: 12px; color: rgba(255,255,255,0.7); font-family: 楷体, STKaiti, KaiTi, serif;">检测到{total_keywords}个关键词</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: rgba(255,255,255,0.8); font-family: 楷体, STKaiti, KaiTi, serif;">影响强度</div>
            <div style="font-size: 28px; font-weight: bold; color: #ffa726; margin: 8px 0; font-family: 楷体, STKaiti, KaiTi, serif;">{impact}/10</div>
            <div style="height: 6px; background: rgba(255,255,255,0.2); border-radius: 3px; margin-top: 8px;">
                <div style="width: {impact*10}%; height: 100%; background: linear-gradient(90deg, #ffa726, #ff6b6b); border-radius: 3px;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        # 根据影响程度决定持续时间
        if impact >= 8:
            duration = "长期(3月+)"
        elif impact >= 5:
            duration = "中期(1-3月)"
        else:
            duration = "短期(1-2周)"
            
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: rgba(255,255,255,0.8); font-family: 楷体, STKaiti, KaiTi, serif;">持续时间</div>
            <div style="font-size: 28px; font-weight: bold; color: #4ecdc4; margin: 8px 0; font-family: 楷体, STKaiti, KaiTi, serif;">{duration.split('(')[0]}</div>
            <div style="font-size: 12px; color: rgba(255,255,255,0.7); font-family: 楷体, STKaiti, KaiTi, serif;">{duration.split('(')[1][:-1]}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        confidence = min(95, max(70, 70 + abs(score) * 5))
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: rgba(255,255,255,0.8); font-family: 楷体, STKaiti, KaiTi, serif;">交易建议</div>
            <div style="font-size: 28px; font-weight: bold; color: {color}; margin: 8px 0; font-family: 楷体, STKaiti, KaiTi, serif;">{action}</div>
            <div style="font-size: 12px; color: rgba(255,255,255,0.7); font-family: 楷体, STKaiti, KaiTi, serif;">置信度: {confidence}%</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # ========== 标签页 ==========
    tab1, tab2, tab3 = st.tabs(["价格模拟走势", "详细分析报告", "投资策略建议"])
    
    with tab1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 📈 模拟价格走势")
        
        # 生成价格数据 - 基于用户输入的基准价格
        np.random.seed(42)
        prices = [base_price]
        
        for i in range(sim_days - 1):
            if event_type == "利好":
                trend = 0.0015 * (impact / 10)  # 根据影响强度调整趋势
                if i == 0:
                    shock = 0.03 * (impact / 10)
                elif i < 5:
                    shock = 0.03 * np.exp(-i/2) * (impact / 10)
                else:
                    shock = 0
            elif event_type == "利空":
                trend = -0.0015 * (impact / 10)
                if i == 0:
                    shock = -0.03 * (impact / 10)
                elif i < 5:
                    shock = -0.03 * np.exp(-i/2) * (impact / 10)
                else:
                    shock = 0
            else:
                trend = 0
                shock = 0
            
            change = trend + shock + np.random.normal(0, 0.01)
            prices.append(prices[-1] * (1 + change))
        
        # 创建图表
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            y=prices,
            mode='lines+markers',
            name='模拟价格',
            line=dict(color='#00d4aa', width=3),
            marker=dict(size=6),
            fill='tozeroy',
            fillcolor='rgba(0, 212, 170, 0.1)'
        ))
        
        # 标记事件点
        fig.add_vline(x=0, line_dash="dash", line_color="#ff6b6b",
                     annotation_text="事件发生", annotation_position="top right")
        
        fig.update_layout(
            xaxis_title="交易日 (0=事件日)",
            yaxis_title="价格(元)",
            height=400,
            template="plotly_white",
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=14, family="楷体, STKaiti, KaiTi"),
            title=f"{company}事件影响模拟"
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # 统计信息
        col1, col2, col3 = st.columns(3)
        price_change = ((prices[-1] - prices[0]) / prices[0]) * 100
        
        with col1:
            st.metric("起始价格", f"¥{prices[0]:.2f}")
        with col2:
            st.metric("结束价格", f"¥{prices[-1]:.2f}")
        with col3:
            st.metric("模拟涨跌幅", f"{price_change:+.2f}%", delta_color="normal")
        
        st.info(f"📊 模拟基于基准价格: ¥{base_price:.2f} (可在左侧调整)")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 📋 AI详细分析报告")
        
        # 分析内容
        st.markdown("#### 🔍 事件分析")
        st.write(f"""
        基于对新闻内容的深度分析，识别到事件涉及 **{company}**，事件性质属于 **{event_type}**。
        
        **智能判断结果**：
        1. 新闻中检测到 **{total_keywords}** 个情绪关键词
        2. 事件影响强度评级为 **{impact}/10** 级
        3. 预计市场影响将持续 **{duration}**
        4. 分析置信度：**{confidence}%**
        """)
        
        st.markdown("#### 📝 关键词识别")
        
        # 显示识别到的关键词
        if detected_positive:
            st.write(f"**利好关键词 ({len(detected_positive)}个)**：" + "、".join(detected_positive[:10]))
        if detected_negative:
            st.write(f"**利空关键词 ({len(detected_negative)}个)**：" + "、".join(detected_negative[:10]))
        if not detected_positive and not detected_negative:
            st.write("未检测到明显情绪关键词，事件影响中性")
        
        st.markdown("#### 📊 原始新闻摘要")
        st.write(f"**输入文本长度**: {len(news)} 字符")
        if len(news) > 200:
            st.write(f"**新闻摘要**: {news[:200]}...")
        else:
            st.write(f"**新闻内容**: {news}")
        
        st.markdown("#### ⚠️ 风险提示")
        st.write("""
        1. **市场风险**：大盘整体走势可能影响个股表现
        2. **信息风险**：可能存在信息不完整或滞后
        3. **政策风险**：宏观政策变化带来不确定性
        4. **流动性风险**：市场流动性影响交易执行
        5. **模型风险**：AI分析基于历史模式，未来可能变化
        6. **过度拟合风险**：关键词分析可能忽略上下文
        """)
        
        st.markdown("#### 👁️ 监控要点")
        st.write("""
        • **公司层面**：关注后续公告、财务数据、管理层动向
        • **行业层面**：竞争格局、技术发展、政策变化
        • **市场层面**：资金流向、投资者情绪、宏观经济指标
        • **技术层面**：成交量、价格突破、支撑阻力位
        • **时间维度**：事件发酵周期、市场反应速度
        """)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🎯 投资策略建议")
        
        if action in ["强烈买入", "买入"]:
            st.info(f"""
            #### 📊 {action}策略方案 - {company}
            
            **💼 仓位配置建议**：
            - 建议配置总资金：**{5 + impact}%**
            - 首仓 (40%)：事件确认后1-3个交易日
            - 加仓 (30%)：突破关键技术位时
            - 预备金 (30%)：留作风险缓冲
            
            **🛡️ 风险控制方案**：
            - 止损设置：**-{10 - impact}%** (硬性止损)
            - 移动止损：上涨后调整至成本价
            - 最大单笔亏损：≤ 总资金1.5%
            - 仓位调整：根据市场情况动态调整
            
            **🎯 目标管理**：
            - 短期目标：+{10 + impact}%~+{15 + impact}%
            - 中期目标：+{20 + impact * 2}%~+{30 + impact * 2}%
            - 持有周期：{duration.split('(')[1][:-1]}
            - 退出条件：目标达成或出现反向信号
            
            **📈 执行要点**：
            1. 分批建仓，避免一次性投入
            2. 关注成交量配合情况
            3. 设置价格提醒，及时跟进
            4. 定期复盘，调整策略
            """)
        
        elif action in ["卖出", "强烈卖出"]:
            st.warning(f"""
            #### ⚠️ {action}策略方案 - {company}
            
            **📉 操作建议**：
            - 现有仓位：**逐步减仓至{10 - impact}%以下**
            - 减仓节奏：反弹时分批卖出
            - 清仓时机：跌破关键技术支撑
            - 做空考虑：仅限专业投资者，需谨慎
            
            **🛡️ 风险控制**：
            - 止损设置：移动止损或硬性止损
            - 空仓观望：至少观察1个月
            - 替代方案：考虑相关ETF或行业轮动
            - 对冲策略：可使用期权等工具对冲风险
            
            **👀 后续关注**：
            - 风险释放程度与速度
            - 估值修复机会出现信号
            - 基本面改善明确证据
            - 技术面底部确认信号
            
            **🚨 注意事项**：
            1. 避免恐慌性抛售
            2. 注意交易成本控制
            3. 关注市场整体情绪
            4. 保留部分现金等待机会
            """)
        
        else:
            st.info(f"""
            #### 📋 持有策略方案 - {company}
            
            **🤔 操作建议**：
            - 维持现有仓位：**{3}~{5}%**
            - 观望市场反应：等待更多信息确认
            - 准备调整：设定明确调整触发条件
            - 现金储备：保持适度现金等待机会
            
            **🎯 关注要点**：
            - **公司层面**：后续公告、财报数据、业务进展
            - **行业层面**：政策动向、竞争变化、技术突破
            - **技术层面**：关键位突破、成交量变化、趋势确认
            
            **📊 调整时机判断**：
            - **向上突破**：放量突破阻力位，考虑加仓
            - **向下突破**：跌破支撑位，考虑减仓
            - **横盘整理**：持续观察，等待方向选择
            
            **⏰ 调整信号**：
            1. 事件影响明确化
            2. 出现新的重大信息
            3. 技术面给出明确方向
            4. 市场环境发生重大变化
            
            **📝 执行纪律**：
            - 保持耐心，避免频繁操作
            - 定期复盘策略有效性
            - 记录决策依据备查
            - 保持灵活性，及时应对变化
            """)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # ========== 底部信息 ==========
    st.markdown("""
    <div style="text-align: center; padding: 30px 0; color: rgba(255,255,255,0.8); font-family: 楷体, STKaiti, KaiTi, serif;">
        <hr style="border: none; height: 1px; background: rgba(255,255,255,0.1); margin: 20px 0;">
        <div>🔒 本分析基于AI模型生成，仅供学术研究参考，不构成任何投资建议</div>
        <div style="margin-top: 10px; font-size: 0.9rem;">
            中央财经大学 | 人工智能发展与财经应用A | 孙颖暄 | 分析时间：""" + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """
        </div>
    </div>
    """, unsafe_allow_html=True)

else:
    # ========== 初始页面 ==========
    st.markdown('<div class="card">', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="text-align: center; font-family: 楷体, STKaiti, KaiTi, serif;">
            <div style="font-size: 60px; margin-bottom: 15px;">🤖</div>
            <h3 style="margin: 0 0 10px 0; font-family: 楷体, STKaiti, KaiTi, serif;">智能分析</h3>
            <p style="color: rgba(255,255,255,0.8); margin: 0; font-family: 楷体, STKaiti, KaiTi, serif;">自动识别新闻情绪关键词</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="text-align: center; font-family: 楷体, STKaiti, KaiTi, serif;">
            <div style="font-size: 60px; margin-bottom: 15px;">📈</div>
            <h3 style="margin: 0 0 10px 0; font-family: 楷体, STKaiti, KaiTi, serif;">价格模拟</h3>
            <p style="color: rgba(255,255,255,0.8); margin: 0; font-family: 楷体, STKaiti, KaiTi, serif;">基于事件的价格走势预测</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="text-align: center; font-family: 楷体, STKaiti, KaiTi, serif;">
            <div style="font-size: 60px; margin-bottom: 15px;">🎯</div>
            <h3 style="margin: 0 0 10px 0; font-family: 楷体, STKaiti, KaiTi, serif;">策略建议</h3>
            <p style="color: rgba(255,255,255,0.8); margin: 0; font-family: 楷体, STKaiti, KaiTi, serif;">个性化投资策略生成</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # 使用指南
    with st.expander("📖 使用指南", expanded=True):
        st.markdown("""
        ### 🚀 快速开始
        
        1. **输入新闻**：在下方输入框粘贴或输入财经新闻
        2. **设置参数**：在左侧设置基准价格和模拟天数
        3. **启动分析**：点击"启动AI智能分析"按钮
        4. **查看结果**：在三个标签页查看完整分析
        
        ### 🔧 核心功能
        
        - **智能事件分析**：自动识别新闻情绪（利好/利空/中性）
        - **价格走势模拟**：基于事件影响的价格预测
        - **专业分析报告**：多维度深度分析报告
        - **投资策略建议**：具体的操作方案和风控措施
        
        ### 📊 技术原理
        
        1. **关键词识别技术**：检测新闻中的情绪关键词
        2. **影响量化模型**：将事件影响转化为数值评分
        3. **价格模拟算法**：基于金融数学的蒙特卡洛模拟
        4. **策略生成逻辑**：根据风险收益比生成投资策略
        
        ### ⚠️ 注意事项
        
        - 分析结果基于AI模型，仅供参考学习
        - 实际投资决策需结合多方面信息
        - 市场有风险，投资需谨慎
        - 本平台为学术研究项目，不构成投资建议
        
        ### 🎓 学术价值
        
        本项目展示了人工智能在金融领域的应用：
        - 自然语言处理在财经分析中的应用
        - 量化分析方法在投资决策中的实践
        - 风险管理框架的构建与实施
        - 交互式金融分析平台的设计与实现
        """)

# ========== 运行说明 ==========
# 运行命令：python -m streamlit run finance_app.py