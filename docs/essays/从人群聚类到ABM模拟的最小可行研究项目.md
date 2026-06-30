# 最小可行研究项目：从人群聚类到 ABM 模拟

> 项目目标：通过真实数据将人群聚类为若干"代表性人群组"，用深度学习方法提取关键因子，再用多智能体模型（ABM）模拟这些人群组在关键因子变化下的宏观市场涌现。

---

## 一、项目定位

### 核心问题

**"城市中存在哪些典型消费者人群？他们的关键购买驱动因子是什么？当这些因子发生变化时，市场整体需求会如何涌现？"**

这是一个简化但完整的研究闭环：

```
真实数据 → 聚类分群 → 因子提取 → ABM 模拟 → 宏观规律涌现
```

### 为什么选"消费市场"作为切入点

- 数据容易获取（公开数据集或合成数据）
- 人群特征清晰（年龄、收入、偏好、价格敏感度等）
- 市场结果可量化（总销量、价格弹性、市场份额）
- ABM 模拟直观易懂

### 项目产出

1. 3-5 个有解释性的消费者人群组
2. 每个群组的关键购买驱动因子
3. 一个可运行的 ABM 模拟器
4. 关键因子变化对市场总需求的敏感性分析

---

## 二、数据准备

### 2.1 推荐数据集

| 数据集 | 来源 | 特点 |
|--------|------|------|
| **Online Retail Dataset** | UCI Machine Learning Repository | 英国电商交易数据，含用户ID、产品、数量、价格、时间 |
| **Brazilian E-Commerce Public Dataset** | Kaggle | 包含订单、客户、产品、评价，适合做客户分群 |
| **Instacart Market Basket Analysis** | Kaggle | 美国杂货电商，适合做购买行为分析 |
| **Mall Customer Segmentation** | Kaggle | 极简数据集，仅含年龄、收入、消费评分，适合快速验证 |
| **合成数据（自行生成）** | 自己写代码生成 | 可控、可解释，适合做机制验证 |

**推荐起步**：先用 **Mall Customer Segmentation** 跑通流程，再切换到更复杂的电商数据。

### 2.2 特征工程

对每个消费者构造以下特征：

```python
# 示例特征
features = {
    'age': 年龄,
    'income': 年收入,
    'purchase_frequency': 购买频次,
    'avg_order_value': 平均订单金额,
    'price_sensitivity': 价格敏感度（基于促销响应计算）,
    'brand_loyalty': 品牌忠诚度,
    'category_diversity': 购买品类数量,
    'online_ratio': 线上购买比例,
    'recency': 最近一次购买距今天数,
    'lifetime_value': 客户生命周期价值
}
```

---

## 三、阶段一：人群聚类

### 3.1 目标

把消费者分成 3-5 个可解释的人群组，例如：
- 价格敏感型
- 品质追求型
- 便利导向型
- 低频高客单型

### 3.2 推荐算法

| 算法 | 适用场景 | Python工具 |
|------|---------|-----------|
| **K-Means** | 快速 baseline | scikit-learn |
| **高斯混合模型（GMM）** | 软聚类，得到概率 | scikit-learn |
| **层次聚类** | 探索层次结构 | scipy, scikit-learn |
| **DBSCAN** | 发现不规则形状群组 | scikit-learn |
| **PCA + K-Means** | 先降维再聚类 | scikit-learn |

### 3.3 评估与解释

```python
# 关键步骤
1. 肘部法则 / 轮廓系数确定聚类数
2. 对每个聚类计算特征均值
3. 用雷达图或柱状图可视化各组特征
4. 给每个组起一个有意义的标签
```

### 3.4 代码框架

```python
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import pandas as pd

# 1. 加载数据
df = pd.read_csv('customers.csv')
features = ['age', 'income', 'purchase_frequency', 
            'avg_order_value', 'price_sensitivity']
X = df[features]

# 2. 标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. 聚类
kmeans = KMeans(n_clusters=4, random_state=42)
df['cluster'] = kmeans.fit_predict(X_scaled)

# 4. 可视化
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
df['pca1'], df['pca2'] = X_pca[:, 0], X_pca[:, 1]

# 5. 分析每个聚类的特征
cluster_profile = df.groupby('cluster')[features].mean()
print(cluster_profile)
```

---

## 四、阶段二：关键因子提取

### 4.1 目标

从原始特征中提取 2-3 个**低维关键因子**，这些因子要能解释消费行为，并且可以在 ABM 中作为参数调节。

### 4.2 推荐方法

| 方法 | 用途 | Python工具 |
|------|------|-----------|
| **PCA / 因子分析** | 线性降维，找主成分 | scikit-learn |
| **自编码器（Autoencoder）** | 非线性降维 | PyTorch / Keras |
| **变分自编码器（VAE）** | 概率化隐变量 | PyTorch / Keras |
| **SHAP / 特征重要性** | 解释聚类和预测 | shap, xgboost |
| **因果发现（PC算法等）** | 找因果结构 | gcastle, causal-learn |

### 4.3 推荐的最小可行方案

先用 **PCA + SHAP** 做一个可解释的基线：

1. 用 PCA 提取 2-3 个主成分
2. 查看每个主成分的载荷，解释其含义
3. 用 XGBoost 预测"是否高价值客户"，用 SHAP 解释各特征贡献
4. 结合聚类结果，确定每个群组的关键因子

### 4.4 关键因子示例

| 因子 | 含义 | 可能影响的 ABM 参数 |
|------|------|------------------|
| 价格敏感度 | 对价格变化的反应强度 | 需求价格弹性 |
| 品质偏好 | 愿意为高品质支付的溢价 | 品牌选择权重 |
| 购买便利性 | 对购买渠道便利程度的重视 | 渠道偏好概率 |
| 社交影响 | 受他人购买行为影响的程度 | 从众系数 |

### 4.5 代码框架

```python
from sklearn.decomposition import PCA
import xgboost as xgb
import shap

# 1. PCA 提取因子
pca = PCA(n_components=3)
factors = pca.fit_transform(X_scaled)
df[['f1_price_sensitivity', 'f2_quality_pref', 'f3_convenience']] = factors

print("主成分载荷：")
print(pd.DataFrame(pca.components_, columns=features))

# 2. XGBoost + SHAP 解释高价值客户
y = (df['lifetime_value'] > df['lifetime_value'].median()).astype(int)
model = xgb.XGBClassifier().fit(X_scaled, y)
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_scaled)
shap.summary_plot(shap_values, X_scaled, feature_names=features)
```

---

## 五、阶段三：ABM 模拟

### 5.1 目标

把聚类得到的每个消费者群组建模为一类 Agent，让这些 Agent 在市场中互动，观察宏观需求如何随关键因子变化而涌现。

### 5.2 ABM 的核心要素

| 要素 | 说明 | 本项目设计 |
|------|------|-----------|
| **Agent** | 模拟的个体 | 4 类消费者人群组 |
| **状态** | Agent 的属性 | 收入、价格敏感度、品质偏好、库存、满意度 |
| **规则** | Agent 的行为逻辑 | 每月根据价格和偏好决定是否购买 |
| **环境** | Agent 互动的空间 | 单一市场，包含价格、产品、广告等信息 |
| **涌现** | 宏观结果 | 总销量、市场份额、价格波动 |

### 5.3 Agent 购买决策规则（简化版）

```python
# 每个时间步，Agent 决定是否购买
def decide_to_buy(agent, market_price, product_quality, ad_exposure):
    # 效用 = 品质偏好 × 质量 - 价格敏感度 × 价格 + 便利性 + 社交影响
    utility = (agent.quality_pref * product_quality 
               - agent.price_sensitivity * market_price
               + agent.convenience_bias
               + agent.social_influence * ad_exposure)
    
    # 效用大于阈值则购买
    if utility > agent.purchase_threshold:
        return True
    return False
```

### 5.4 宏观涌现指标

- 总市场需求量
- 不同人群组的市场份额
- 平均成交价
- 市场饱和度随时间变化
- 价格弹性的涌现值

---

## 六、推荐 Python 工具与框架

### 6.1 数据处理与聚类

| 工具 | 用途 |
|------|------|
| **pandas** | 数据清洗与处理 |
| **numpy** | 数值计算 |
| **scikit-learn** | 聚类、降维、预处理、机器学习基线 |
| **scipy** | 统计分析、层次聚类 |

### 6.2 深度学习方法

| 工具 | 用途 |
|------|------|
| **PyTorch** | 自编码器、VAE 等自定义神经网络 |
| **TensorFlow / Keras** | 快速搭建深度学习模型 |
| **PyTorch Lightning** | 简化训练流程 |

### 6.3 可解释性与因果推断

| 工具 | 用途 |
|------|------|
| **SHAP** | 模型解释 |
| **LIME** | 局部解释 |
| **gcastle / causal-learn** | 因果发现算法 |
| **DoWhy** | 因果效应估计 |

### 6.4 ABM 模拟框架

| 工具 | 特点 | 适用场景 |
|------|------|---------|
| **Mesa** | Python 原生，灵活，文档好 | 最推荐，适合本项目 |
| **NetLogo** | 可视化强，教育领域常用 | 适合教学和快速原型 |
| **Repast** | 功能强大，Java/Python 支持 | 大型复杂模拟 |
| **Agents.jl** | Julia 语言，高性能 | 大规模模拟 |

**推荐：Mesa**。

原因：
- 纯 Python，与数据科学生态无缝集成
- 有清晰的 Agent-Model-Scheduler 架构
- 内置数据收集和可视化工具
- 学习曲线平缓

### 6.5 可视化

| 工具 | 用途 |
|------|------|
| **matplotlib / seaborn** | 统计图表 |
| **plotly** | 交互式可视化 |
| **networkx** | 网络结构可视化 |

---

## 七、完整项目代码骨架

### 7.1 项目结构

```
market_abm/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_clustering.ipynb
│   ├── 03_factor_extraction.ipynb
│   └── 04_abm_simulation.ipynb
├── src/
│   ├── data_prep.py
│   ├── clustering.py
│   ├── factor_extraction.py
│   ├── abm_model.py
│   └── visualization.py
├── results/
│   ├── cluster_profiles.csv
│   ├── factor_loadings.csv
│   └── simulation_results.csv
└── requirements.txt
```

### 7.2 ABM 模型核心代码（Mesa）

```python
from mesa import Agent, Model
from mesa.time import RandomActivation
from mesa.datacollection import DataCollector
import numpy as np

class ConsumerAgent(Agent):
    def __init__(self, unique_id, model, 
                 price_sensitivity, quality_pref, 
                 convenience_bias, social_influence,
                 segment_name):
        super().__init__(unique_id, model)
        self.price_sensitivity = price_sensitivity
        self.quality_pref = quality_pref
        self.convenience_bias = convenience_bias
        self.social_influence = social_influence
        self.segment_name = segment_name
        self.purchase_threshold = np.random.normal(0, 0.5)
        
    def step(self):
        market_price = self.model.market_price
        quality = self.model.product_quality
        ad_exposure = self.model.ad_exposure
        
        # 社会影响：邻居购买比例
        neighbor_buy_rate = self.model.last_step_buy_rate
        
        utility = (self.quality_pref * quality
                   - self.price_sensitivity * market_price
                   + self.convenience_bias
                   + self.social_influence * neighbor_buy_rate)
        
        if utility > self.purchase_threshold:
            self.model.buy_count += 1
            self.model.segment_buy_count[self.segment_name] += 1

class MarketModel(Model):
    def __init__(self, n_agents, segment_params, 
                 market_price=10.0, product_quality=5.0, 
                 ad_exposure=0.3):
        super().__init__()
        self.n_agents = n_agents
        self.market_price = market_price
        self.product_quality = product_quality
        self.ad_exposure = ad_exposure
        self.schedule = RandomActivation(self)
        
        self.buy_count = 0
        self.last_step_buy_rate = 0.0
        self.segment_buy_count = {k: 0 for k in segment_params.keys()}
        
        # 按人群组比例生成 Agent
        agent_id = 0
        for segment, params in segment_params.items():
            n = int(n_agents * params['proportion'])
            for _ in range(n):
                agent = ConsumerAgent(
                    agent_id, self,
                    price_sensitivity=params['price_sensitivity'],
                    quality_pref=params['quality_pref'],
                    convenience_bias=params['convenience_bias'],
                    social_influence=params['social_influence'],
                    segment_name=segment
                )
                self.schedule.add(agent)
                agent_id += 1
        
        self.datacollector = DataCollector(
            model_reporters={
                "Total_Buy": lambda m: m.buy_count,
                "Buy_Rate": lambda m: m.buy_count / m.n_agents,
            },
            agent_reporters={}
        )
    
    def step(self):
        self.buy_count = 0
        for k in self.segment_buy_count:
            self.segment_buy_count[k] = 0
            
        self.schedule.step()
        self.last_step_buy_rate = self.buy_count / self.n_agents
        self.datacollector.collect(self)

# 运行模拟
segment_params = {
    "价格敏感型": {
        "proportion": 0.4,
        "price_sensitivity": 0.8,
        "quality_pref": 0.2,
        "convenience_bias": 0.1,
        "social_influence": 0.2
    },
    "品质追求型": {
        "proportion": 0.25,
        "price_sensitivity": 0.2,
        "quality_pref": 0.9,
        "convenience_bias": 0.3,
        "social_influence": 0.4
    },
    "便利导向型": {
        "proportion": 0.2,
        "price_sensitivity": 0.4,
        "quality_pref": 0.3,
        "convenience_bias": 0.9,
        "social_influence": 0.1
    },
    "低频高客单型": {
        "proportion": 0.15,
        "price_sensitivity": 0.3,
        "quality_pref": 0.6,
        "convenience_bias": 0.2,
        "social_influence": 0.1
    }
}

model = MarketModel(n_agents=1000, segment_params=segment_params)
for i in range(50):
    model.step()

results = model.datacollector.get_model_vars_dataframe()
print(results.tail())
```

---

## 八、敏感性分析实验

### 8.1 实验设计

改变关键因子，观察宏观市场变化：

| 实验 | 变化参数 | 观察指标 |
|------|---------|---------|
| 价格弹性实验 | market_price 从 5 到 20 | 总购买量、各组购买量 |
| 品质提升实验 | product_quality 从 3 到 8 | 品质追求型购买量变化 |
| 广告投放实验 | ad_exposure 从 0 到 1 | 社交影响型购买量变化 |
| 人群结构实验 | 改变各人群组比例 | 市场规模和结构 |

### 8.2 分析方法

```python
import itertools

# 参数网格
prices = [5, 10, 15, 20]
qualities = [3, 5, 7]

results = []
for price, quality in itertools.product(prices, qualities):
    model = MarketModel(n_agents=1000, 
                       segment_params=segment_params,
                       market_price=price,
                       product_quality=quality)
    for _ in range(50):
        model.step()
    
    final_buy_rate = model.last_step_buy_rate
    results.append({
        'price': price,
        'quality': quality,
        'buy_rate': final_buy_rate
    })

results_df = pd.DataFrame(results)
print(results_df)
```

---

## 九、项目里程碑

| 阶段 | 时间 | 可交付成果 |
|------|------|-----------|
| 第1周 | 数据准备与探索 | 清洗后的数据集、基础统计描述 |
| 第2周 | 聚类分析 | 3-5 个人群组及特征画像 |
| 第3周 | 因子提取 | 关键因子及其解释、降维可视化 |
| 第4周 | ABM 建模 | 可运行的 Mesa 模型 |
| 第5周 | 敏感性分析 | 参数扫描结果、涌现规律总结 |
| 第6周 | 报告与扩展 | 项目报告、可改进方向 |

---

## 十、可扩展方向

完成 MVP 后，可以向以下方向扩展：

1. **引入竞争**：多个品牌/产品竞争同一市场
2. **网络效应**：Agent 之间存在社交网络，购买行为相互影响
3. **动态定价**：价格根据供需关系自动调整
4. **产品扩散**：新产品如何在人群中扩散
5. **因果推断**：验证模拟结果与真实数据的因果一致性
6. **强化学习**：让厂商 Agent 学习最优定价策略

---

## 十一、关键学习资源

### 书籍

- 《Python数据科学手册》Jake VanderPlas
- 《Hands-On Machine Learning》Aurélien Géron
- 《Complexity: A Guided Tour》Melanie Mitchell
- 《Agent-Based and Individual-Based Modeling》Railsback & Grimm

### 在线课程

- Coursera: Machine Learning（Andrew Ng）
- Fast.ai: Practical Deep Learning for Coders
- Santa Fe Institute: Introduction to Complexity
- Mesa 官方文档和教程

### 数据集

- Kaggle 消费者分群数据集
- UCI Machine Learning Repository
- 中国政府开放数据平台（人口、消费数据）

---

这个项目设计用 4-6 周可以跑通第一个完整闭环。最重要的不是追求复杂模型，而是**把聚类、因子、ABM 三个环节真正连接起来，让每一环的输出成为下一环的输入**。

如果你想，我可以进一步帮你把某个阶段展开成可执行的代码。