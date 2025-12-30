# 🐧 企鹅种类预测项目

这是一个基于机器学习的企鹅种类预测应用，使用 Streamlit 构建交互式界面。

## 🚀 在线演示

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

## 项目功能

- **企鹅种类预测**：根据企鹅的身体特征（嘴峰长度、嘴峰深度、翅膀长度、身体质量）预测企鹅种类
- **支持三种企鹅**：阿德利企鹅、帽带企鹅、巴布亚企鹅
- **机器学习模型**：使用随机森林算法，准确率约97%
- **交互式界面**：基于 Streamlit 的用户友好界面
- **数据可视化**：提供数据探索和统计分析功能

## 本地运行

### 1. 克隆项目
```bash
git clone https://github.com/your-username/penguin-prediction.git
cd penguin-prediction
```

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 运行应用
```bash
streamlit run app.py
```

### 4. 访问应用
打开浏览器访问：http://localhost:8501

## 部署到 Streamlit Cloud

1. 将项目推送到 GitHub
2. 访问 [Streamlit Cloud](https://streamlit.io/cloud)
3. 连接你的 GitHub 仓库
4. 选择 `app.py` 作为主文件
5. 点击部署

## 使用说明

1. **训练模型**：首先点击侧边栏的"训练模型"按钮
2. **输入特征**：在主界面输入企鹅的身体特征数据
3. **预测结果**：点击"预测企鹅种类"按钮获得预测结果
4. **查看概率**：查看各种企鹅的预测概率
5. **数据探索**：选择"数据探索分析"查看数据集信息

## 项目文件

- `app.py` - 主应用文件
- `penguins_clean.csv` - 清洁的企鹅数据集
- `requirements.txt` - 项目依赖
- `.streamlit/config.toml` - Streamlit 配置文件
- `阿德利企鹅.png` - 阿德利企鹅图片
- `帽带企鹅.png` - 帽带企鹅图片  
- `巴布亚企鹅.png` - 巴布亚企鹅图片

## 技术栈

- **Python 3.8+**
- **Streamlit** - Web 应用框架
- **Pandas** - 数据处理
- **NumPy** - 数值计算
- **Scikit-learn** - 机器学习

## 数据集说明

数据集包含企鹅的以下特征：
- 嘴峰长度（毫米）
- 嘴峰深度（毫米）
- 翅膀长度（毫米）
- 身体质量（克）
- 性别
- 栖息岛屿
- 观测年份

## 模型性能

- 算法：随机森林 (Random Forest)
- 准确率：约 97%
- 特征数量：4个主要身体特征
- 分类数量：3种企鹅种类

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！