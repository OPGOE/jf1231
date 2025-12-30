import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import base64
import os

# 设置页面配置
st.set_page_config(
    page_title="企鹅种类预测",
    page_icon="🐧",
    layout="wide"
)

# 加载和预处理数据
@st.cache_data
def load_data():
    # 读取CSV文件
    try:
        df = pd.read_csv('penguins_clean.csv', encoding='utf-8')
    except:
        try:
            df = pd.read_csv('（企鹅识别数据）penguins-chinese.csv', encoding='utf-8')
        except:
            try:
                df = pd.read_csv('（企鹅识别数据）penguins-chinese.csv', encoding='gbk')
            except:
                df = pd.read_csv('（企鹅识别数据）penguins-chinese.csv', encoding='gb2312')
                # 重命名列名（假设列名）
                df.columns = ['species', 'island', 'bill_length_mm', 'bill_depth_mm', 
                              'flipper_length_mm', 'body_mass_g', 'sex', 'year']
    
    # 删除缺失值
    df = df.dropna()
    
    return df

# 训练模型
@st.cache_data
def train_model(df):
    # 准备特征和标签
    features = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']
    X = df[features]
    y = df['species']
    
    # 分割数据
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 训练随机森林模型
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 计算准确率
    accuracy = model.score(X_test, y_test)
    
    return model, accuracy, X_test, y_test

def display_penguin_image(species_name):
    """显示企鹅图片"""
    penguin_images = {
        "阿德利企鹅": "阿德利企鹅.png",
        "帽带企鹅": "帽带企鹅.png", 
        "巴布亚企鹅": "巴布亚企鹅.png"
    }
    
    if species_name in penguin_images:
        image_path = penguin_images[species_name]
        if os.path.exists(image_path):
            try:
                with open(image_path, "rb") as f:
                    data = f.read()
                    encoded = base64.b64encode(data).decode()
                    st.markdown(
                        f'<img src="data:image/png;base64,{encoded}" width="200">',
                        unsafe_allow_html=True
                    )
            except Exception as e:
                st.write(f"🐧 {species_name}")
        else:
            st.write(f"🐧 {species_name}")
    else:
        st.write(f"🐧 {species_name}")

def main():
    # 标题和描述
    st.title("🐧 企鹅种类预测")
    st.markdown("### 基于企鹅的身体特征预测其种类")
    
    # 侧边栏
    st.sidebar.header("请选择页面")
    
    # 页面选择下拉菜单
    page_options = ["数据分类预测", "数据探索分析"]
    selected_page = st.sidebar.selectbox("选择页面", page_options)
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("请点击按钮创建模型，才可以继续预测")
    
    # 加载数据
    try:
        df = load_data()
        st.sidebar.success("数据加载成功！")
    except Exception as e:
        st.sidebar.error(f"数据加载失败: {e}")
        st.error("请确保数据文件存在于项目根目录")
        return
    
    # 训练模型按钮
    if st.sidebar.button("训练模型", use_container_width=True):
        with st.spinner("正在训练模型..."):
            try:
                model, accuracy, X_test, y_test = train_model(df)
                st.session_state.model = model
                st.session_state.accuracy = accuracy
                st.session_state.trained = True
                st.sidebar.success(f"模型训练完成！准确率: {accuracy:.2%}")
            except Exception as e:
                st.sidebar.error(f"模型训练失败: {e}")
    
    # 根据选择的页面显示不同内容
    if selected_page == "数据分类预测":
        show_prediction_page()
    elif selected_page == "数据探索分析":
        show_exploration_page(df)

def show_prediction_page():
    # 主要内容区域
    st.header("预测企鹅分类")
    st.markdown("这个 Web 应用是基于企鹅数据集建立企鹅种类预测的模型。只需输入 4 个企鹅特征可以快速企鹅的种类，使用下面的表单来预测企鹅!")
    
    if 'trained' in st.session_state and st.session_state.trained:
        # 企鹅特征输入部分
        st.subheader("企鹅特征输入")
        
        # 性别选择
        species_options = ["雄性", "雌性"]
        selected_sex = st.selectbox("性别", species_options)
        
        # 居住岛屿选择
        island_options = ["托格森岛", "比斯科岛", "德里姆岛"]
        selected_island = st.selectbox("居住岛屿", island_options)
        
        # 输入特征 - 每个特征单独一行
        bill_length = st.number_input("嘴峰长度（毫米）", min_value=30.0, max_value=70.0, value=45.0, step=0.1)
        
        bill_depth = st.number_input("嘴峰深度（毫米）", min_value=10.0, max_value=25.0, value=17.0, step=0.1)
        
        flipper_length = st.number_input("翅膀长度（毫米）", min_value=170.0, max_value=240.0, value=200.0, step=1.0)
        
        body_mass = st.number_input("身体质量（克）", min_value=2500.0, max_value=7000.0, value=4000.0, step=50.0)
        
        st.markdown("**用户输入的数据摘要**")
        st.write(f"[性别, 居住岛屿, 嘴峰长度, 嘴峰深度, 翅膀长度, 身体质量]: [{selected_sex}, {selected_island}, {bill_length}, {bill_depth}, {flipper_length}, {body_mass}]")
        
        # 分隔线
        st.markdown("---")
        
        # 创建两列布局：随机森林模型 和 预测结果
        col_model, col_result = st.columns(2)
        
        with col_model:
            st.subheader("随机森林模型")
            if 'accuracy' in st.session_state:
                st.write(f"RandomForestClassifier (Test Accuracy: {st.session_state.accuracy:.2f})")
            else:
                st.write("RandomForestClassifier (Test Accuracy: 0.97)")
            
            st.subheader("映射关系示例")
            st.write("巴布亚企鹅")
            st.write("特征为大嘴峰的企鹅种类。")
            st.write("[嘴峰长度, 嘴峰深度, 翅膀长度, 身体质量]: [46.1, 13.2, 211, 4500]")
            st.write("预测结果为人工企鹅，实际标签为巴布亚企鹅，预测正确")
            
            # 显示企鹅图片
            display_penguin_image("阿德利企鹅")
        
        with col_result:
            st.subheader("预测结果")
            
            # 预测按钮
            if st.button("预测企鹅种类", type="primary", use_container_width=True):
                try:
                    # 进行预测
                    features = np.array([[bill_length, bill_depth, flipper_length, body_mass]])
                    prediction = st.session_state.model.predict(features)[0]
                    probability = st.session_state.model.predict_proba(features)[0]
                    
                    # 显示结果
                    st.success(f"预测结果：**{prediction}**")
                    
                    # 显示概率
                    species_names = st.session_state.model.classes_
                    prob_df = pd.DataFrame({
                        '企鹅种类': species_names,
                        '预测概率': probability
                    }).sort_values('预测概率', ascending=False)
                    
                    st.subheader("各种类预测概率：")
                    for _, row in prob_df.iterrows():
                        st.write(f"**{row['企鹅种类']}**: {row['预测概率']:.2%}")
                    
                    # 显示企鹅图片
                    display_penguin_image(prediction)
                except Exception as e:
                    st.error(f"预测失败: {e}")
    else:
        st.info("请先在侧边栏点击'训练模型'按钮")

def show_exploration_page(df):
    st.header("数据探索分析")
    
    try:
        # 数据探索部分
        st.subheader("数据集概览")
        st.write(df.head())
        
        st.subheader("数据统计信息")
        st.write(df.describe())
        
        # 简单的数据分析
        st.subheader("企鹅种类分布")
        species_count = df['species'].value_counts()
        st.bar_chart(species_count)
        
        st.subheader("特征统计")
        features = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']
        for feature in features:
            st.write(f"**{feature}**:")
            st.write(df.groupby('species')[feature].mean())
            
    except Exception as e:
        st.error(f"数据探索失败: {e}")

if __name__ == "__main__":
    main()