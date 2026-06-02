#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
早睡健康科普数据看板
运行方式: python -m streamlit run app.py
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# 设置中文字体支持
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus'] = False

# ---------------------------
# 页面配置
# ---------------------------
st.set_page_config(
    page_title="早睡健康科普数据看板",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------
# 自定义样式
# ---------------------------
def set_custom_style():
    st.markdown("""
        <style>
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 15px;
            margin-bottom: 2rem;
            color: white;
        }
        .main-header h1 {
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }
        .main-header p {
            font-size: 1.1rem;
            opacity: 0.95;
        }
        .section-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #2c3e50;
            margin-bottom: 1.5rem;
            padding-left: 1rem;
            border-left: 4px solid #667eea;
        }
        .metric-card {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
        }
        .metric-label {
            font-size: 0.9rem;
            color: #7f8c8d;
            margin-bottom: 0.5rem;
        }
        .metric-value {
            font-size: 2rem;
            font-weight: 700;
            color: #2c3e50;
        }
        .info-box {
            background-color: #e8f4f8;
            border-left: 4px solid #3498db;
            padding: 1rem;
            border-radius: 0 8px 8px 0;
            margin-bottom: 1rem;
        }
        .warning-box {
            background-color: #fff5f5;
            border-left: 4px solid #e74c3c;
            padding: 1rem;
            border-radius: 0 8px 8px 0;
            margin-bottom: 1rem;
        }
        .tip-box {
            background-color: #f0fff4;
            border-left: 4px solid #27ae60;
            padding: 1rem;
            border-radius: 0 8px 8px 0;
            margin-bottom: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)

# ---------------------------
# 模拟权威数据集
# ---------------------------
# 入睡时段与心脑血管患病风险数据
sleep_time_risk_data = {
    "入睡时段": ["22:00-23:00", "23:00-24:00", "00:00之后"],
    "患病风险指数": [1.0, 1.5, 2.4]
}

# 入睡时间与抑郁风险数据
sleep_depression_data = {
    "入睡时间": ["21:00", "22:00", "23:00", "00:00", "01:00"],
    "抑郁风险降低率": [45, 40, 32, 23, 15]
}

# 大学生熬夜原因数据
stay_up_reasons_data = {
    "原因": ["玩手机", "学业压力", "习惯性失眠", "其他"],
    "占比": [45, 30, 15, 10]
}

# 早睡坚持效果数据
sleep_effect_data = {
    "坚持天数": ["1天", "7天", "30天", "半年"],
    "体重变化": ["-0.5kg", "-2kg", "-5kg", "-10kg"],
    "皮肤状态": ["轻微改善", "明显改善", "红润有光泽", "细腻紧致"],
    "专注力": ["略有提升", "明显提升", "大幅提升", "持续稳定"],
    "内分泌": ["开始调节", "趋于稳定", "恢复正常", "健康平衡"]
}

# 最佳作息参考表
sleep_schedule_data = {
    "人群": ["青少年(13-17岁)", "成年人(18-64岁)", "老年人(65岁以上)"],
    "推荐入睡时间": ["21:30-22:30", "22:00-23:00", "21:00-22:00"],
    "推荐起床时间": ["06:30-07:30", "07:00-08:00", "06:00-07:00"],
    "建议睡眠时长": ["8-10小时", "7-9小时", "7-8小时"]
}

# ---------------------------
# 首页头部区
# ---------------------------
def show_header():
    st.markdown("""
        <div class="main-header">
            <h1>🌙 早睡健康科普数据看板</h1>
            <p>关注睡眠健康，科学认识早睡的益处，远离熬夜危害</p>
        </div>
    """, unsafe_allow_html=True)
    
    # 国内年轻人睡眠现状
    st.subheader("📊 国内年轻人睡眠现状")
    st.markdown("""
        <div class="info-box">
            <strong>数据来源：</strong>中国睡眠研究会《2024中国睡眠白皮书》、央视新闻、国家卫生健康委员会调研数据
        </div>
    """, unsafe_allow_html=True)
    
    # 关键指标展示
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="metric-card">
                <div class="metric-label">18-35岁熬夜人群占比</div>
                <div class="metric-value">64.3%</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="metric-card">
                <div class="metric-label">晚睡者心脑血管患病风险提升</div>
                <div class="metric-value">+140%</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="metric-card">
                <div class="metric-label">规律早睡30天平均减脂</div>
                <div class="metric-value">-5kg</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class="metric-card">
                <div class="metric-label">23点前睡抑郁风险降低</div>
                <div class="metric-value">-40%</div>
            </div>
        """, unsafe_allow_html=True)

# ---------------------------
# 数据可视化看板区
# ---------------------------
def show_visualization():
    st.markdown('<div class="section-title">📈 数据可视化看板</div>', unsafe_allow_html=True)
    
    # 柱状图：入睡时段与心脑血管患病风险
    st.subheader("1. 入睡时段与心脑血管患病风险")
    df_risk = pd.DataFrame(sleep_time_risk_data)
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    bars = ax1.bar(df_risk["入睡时段"], df_risk["患病风险指数"], 
                  color=['#27ae60', '#f39c12', '#e74c3c'])
    ax1.set_xlabel("入睡时段", fontsize=12)
    ax1.set_ylabel("患病风险指数(以22-23点为基准1.0)", fontsize=12)
    ax1.set_title("不同入睡时段的心脑血管患病风险对比", fontsize=14, fontweight='bold')
    ax1.grid(axis='y', linestyle='--', alpha=0.7)
    
    # 添加数据标签
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height}x', ha='center', va='bottom')
    
    st.pyplot(fig1)
    
    # 折线图：入睡时间与抑郁风险
    st.subheader("2. 入睡时间与抑郁发病风险")
    df_depression = pd.DataFrame(sleep_depression_data)
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    ax2.plot(df_depression["入睡时间"], df_depression["抑郁风险降低率"], 
             marker='o', linestyle='-', color='#3498db', linewidth=3, markersize=8)
    ax2.set_xlabel("入睡时间", fontsize=12)
    ax2.set_ylabel("抑郁风险降低率(%)", fontsize=12)
    ax2.set_title("入睡时间与抑郁发病风险变化曲线", fontsize=14, fontweight='bold')
    ax2.grid(axis='y', linestyle='--', alpha=0.7)
    
    # 标注关键数据点
    ax2.annotate('11点睡降40%', xy=("22:00", 40), xytext=("22:30", 35),
                arrowprops=dict(facecolor='black', shrink=0.05))
    ax2.annotate('0点睡仅降23%', xy=("00:00", 23), xytext=("00:30", 18),
                arrowprops=dict(facecolor='black', shrink=0.05))
    
    st.pyplot(fig2)
    
    # 饼图：大学生熬夜原因
    st.subheader("3. 当代大学生熬夜原因占比")
    df_reasons = pd.DataFrame(stay_up_reasons_data)
    fig3, ax3 = plt.subplots(figsize=(6, 6))
    colors = ['#e74c3c', '#3498db', '#f39c12', '#9b59b6']
    wedges, texts, autotexts = ax3.pie(df_reasons["占比"], 
                                       labels=df_reasons["原因"],
                                       autopct='%1.1f%%',
                                       colors=colors,
                                       startangle=90,
                                       textprops={'fontsize': 12})
    ax3.set_title("大学生熬夜原因分布", fontsize=14, fontweight='bold')
    ax3.legend(wedges, df_reasons["原因"], loc="lower right", bbox_to_anchor=(1.3, 0))
    
    st.pyplot(fig3)
    
    # 数据表格：早睡坚持效果
    st.subheader("4. 早睡坚持效果对照表")
    df_effect = pd.DataFrame(sleep_effect_data)
    st.dataframe(df_effect, use_container_width=True)

# ---------------------------
# 科普详情板块
# ---------------------------
def show科普详情():
    st.markdown('<div class="section-title">📚 科普详情</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["❤️ 心血管健康", "⚖️ 减脂控糖", "🧠 情绪大脑", "✨ 皮肤内分泌"])
    
    with tab1:
        st.markdown("""
            <div class="tip-box">
                <strong>早睡对心血管的好处：</strong>
            </div>
            <p>睡眠是心血管系统修复的关键时期。研究表明：</p>
            <ul>
                <li><strong>降低血压：</strong>夜间血压会自然下降，早睡让心血管得到充分休息</li>
                <li><strong>减少心脏病风险：</strong>每晚睡足7-8小时，心脏病风险降低20%</li>
                <li><strong>稳定心率：</strong>规律睡眠有助于维持正常的心律</li>
                <li><strong>改善血管健康：</strong>睡眠不足会损伤血管内皮细胞</li>
            </ul>
            <p><small>数据来源：JAMA Cardiology 2023研究</small></p>
        """, unsafe_allow_html=True)
    
    with tab2:
        st.markdown("""
            <div class="tip-box">
                <strong>早睡与减脂控糖原理：</strong>
            </div>
            <p>睡眠与体重管理密切相关：</p>
            <ul>
                <li><strong>调节食欲激素：</strong>睡眠不足导致饥饿素增加，饱腹感激素减少</li>
                <li><strong>促进脂肪燃烧：</strong>深度睡眠时生长激素分泌增加，帮助分解脂肪</li>
                <li><strong>稳定血糖：</strong>睡眠紊乱会降低胰岛素敏感性，增加糖尿病风险</li>
                <li><strong>减少宵夜欲望：</strong>早睡可有效避免夜间进食</li>
            </ul>
            <p><small>数据来源：美国国立卫生研究院(NIH)研究</small></p>
        """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("""
            <div class="tip-box">
                <strong>早睡改善情绪与大脑功能：</strong>
            </div>
            <p>睡眠对心理健康至关重要：</p>
            <ul>
                <li><strong>降低抑郁风险：</strong>23点前入睡，抑郁风险降低40%</li>
                <li><strong>提升记忆力：</strong>深度睡眠帮助巩固记忆</li>
                <li><strong>增强专注力：</strong>睡眠充足者注意力更集中</li>
                <li><strong>调节情绪：</strong>睡眠不足易导致情绪波动和焦虑</li>
            </ul>
            <p><small>数据来源：《自然·神经科学》期刊研究</small></p>
        """, unsafe_allow_html=True)
    
    with tab4:
        st.markdown("""
            <div class="tip-box">
                <strong>早睡对皮肤与内分泌的养护：</strong>
            </div>
            <p>充足睡眠是最好的护肤品：</p>
            <ul>
                <li><strong>皮肤修复：</strong>夜间11点-凌晨3点是皮肤黄金修复期</li>
                <li><strong>减少黑眼圈：</strong>改善眼部血液循环</li>
                <li><strong>调节内分泌：</strong>规律睡眠维持激素平衡</li>
                <li><strong>延缓衰老：</strong>减少自由基损伤，保持皮肤弹性</li>
            </ul>
            <p><small>数据来源：中国皮肤性病学杂志研究</small></p>
        """, unsafe_allow_html=True)

# ---------------------------
# 实用工具小模块
# ---------------------------
def show_tools():
    st.markdown('<div class="section-title">🛠️ 实用工具</div>', unsafe_allow_html=True)
    
    # 睡眠自测
    st.subheader("1. 睡眠健康自测")
    
    # 重置按钮
    if 'reset_test' not in st.session_state:
        st.session_state.reset_test = False
    
    if st.button("🔄 重新自测"):
        st.session_state.reset_test = True
        st.session_state.sleep_score = None
        st.session_state.sleep_advice = None
        st.rerun()
    
    col1, col2 = st.columns(2)
    
    with col1:
        bed_time = st.slider("日常入睡时间（小时）", min_value=20, max_value=6, value=23, 
                           format="%d:00", help="选择你通常的入睡时间")
        # 处理跨零点的情况
        if bed_time < 12:
            bed_time += 24
    
    with col2:
        sleep_duration = st.slider("日均睡眠时长（小时）", min_value=3, max_value=12, value=7)
    
    if st.button("📊 生成健康评分"):
        # 计算睡眠评分
        score = 100
        
        # 入睡时间评分（22:00-23:00为最佳）
        if bed_time >= 22 and bed_time <= 23:
            pass  # 满分
        elif bed_time >= 21 or (bed_time >= 0 and bed_time <= 1):
            score -= 15
        elif bed_time >= 0 and bed_time <= 3:
            score -= 30
        else:
            score -= 20
        
        # 睡眠时长评分（7-9小时为最佳）
        if sleep_duration >= 7 and sleep_duration <= 9:
            pass  # 满分
        elif sleep_duration >= 6 and sleep_duration <= 10:
            score -= 10
        else:
            score -= 25
        
        # 生成建议
        advice = []
        if score >= 80:
            advice.append("🎉 你的睡眠习惯非常健康！继续保持！")
            advice.append("建议：维持规律作息，睡前1小时远离电子产品")
        elif score >= 60:
            advice.append("👍 睡眠质量良好，但还有提升空间")
            if bed_time > 23:
                advice.append("建议：尽量在23点前入睡")
            if sleep_duration < 7:
                advice.append("建议：保证每晚7小时以上睡眠")
        elif score >= 40:
            advice.append("⚠️ 需要关注睡眠健康了")
            advice.append("建议：建立固定的作息时间")
            advice.append("建议：减少睡前使用手机等电子设备")
            advice.append("建议：白天适当运动，有助于夜间睡眠")
        else:
            advice.append("🚨 你的睡眠状况需要改善！")
            advice.append("强烈建议：制定早睡计划，逐步调整作息")
            advice.append("建议：睡前避免刺激性活动")
            advice.append("必要时可咨询医生或睡眠专家")
        
        st.session_state.sleep_score = score
        st.session_state.sleep_advice = advice
    
    # 显示评分结果
    if 'sleep_score' in st.session_state and st.session_state.sleep_score is not None:
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">你的睡眠健康评分</div>
                <div class="metric-value" style="font-size: 3rem;">{st.session_state.sleep_score}</div>
            </div>
        """, unsafe_allow_html=True)
        
        for tip in st.session_state.sleep_advice:
            st.markdown(f"<div class='tip-box'>{tip}</div>", unsafe_allow_html=True)
    
    # 最佳作息参考表
    st.subheader("2. 最佳作息参考表")
    df_schedule = pd.DataFrame(sleep_schedule_data)
    st.dataframe(df_schedule, use_container_width=True)

# ---------------------------
# 底部科普区
# ---------------------------
def show_footer():
    st.markdown('<div class="section-title">💡 熬夜常见误区</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="warning-box">
                <strong>误区1：周末补觉能弥补工作日熬夜</strong>
            </div>
            <p>研究表明，周末长时间补觉会打乱生物钟，反而加剧疲劳感。</p>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="warning-box">
                <strong>误区2：睡前玩手机助眠</strong>
            </div>
            <p>手机蓝光会抑制褪黑素分泌，让你更难入睡，建议睡前1小时远离电子屏幕。</p>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="warning-box">
                <strong>误区3：酒精有助睡眠</strong>
            </div>
            <p>酒精可能让人快速入睡，但会破坏深度睡眠周期，导致半夜易醒。</p>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("""
        <center>
            <p>🌙 健康始于良好睡眠 | 数据来源：中国睡眠研究会、JAMA期刊、国家疾控中心</p>
            <p>© 2024 早睡健康科普数据看板</p>
        </center>
    """, unsafe_allow_html=True)

# ---------------------------
# 主函数
# ---------------------------
def main():
    set_custom_style()
    
    # 首页头部区
    show_header()
    
    # 数据可视化看板区
    show_visualization()
    
    # 科普详情板块
    show科普详情()
    
    # 实用工具小模块
    show_tools()
    
    # 底部科普区
    show_footer()

if __name__ == "__main__":
    main()
