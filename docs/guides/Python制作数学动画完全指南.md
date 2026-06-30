# Python 制作数学动画完全指南

> 版本：动态动画版
> 工具：Python + matplotlib.animation
> 目标：把数学概念用动画逐步呈现

---

## 一、为什么需要数学动画

静态图像展示的是"结果"，动画展示的是"过程"。动画特别适合：

- 函数图像是如何一笔一笔画出来的
- 几何图形是逐步构造出来的
- 变量变化时曲线如何连续变形
- 极限、微分、积分等概念的动态演示

本指南使用 `matplotlib.animation.FuncAnimation`，它内置于 matplotlib，无需额外安装复杂依赖，适合快速上手。

---

## 二、动画基本原理

### 核心思想

动画不是"视频"，而是**一系列连续更新的静态画面**。`FuncAnimation` 会按固定时间间隔重复调用一个更新函数，每次更新函数修改图像中的对象，就形成动画效果。

```python
from matplotlib.animation import FuncAnimation

anim = FuncAnimation(
    fig,           # 画布
    update,        # 每帧调用的更新函数
    frames=120,    # 总帧数
    init_func=init,# 初始化函数
    interval=50,   # 每帧间隔（毫秒）
    blit=True      # 只重绘变化部分，性能更好
)
```

### 动画流程

```
初始化画布 → 创建可更新对象 → 逐帧修改对象属性 → 保存为 MP4/GIF
```

---

## 三、示例 1：函数图像的逐点绘制

动画效果：从左到右逐步绘制 sinc 函数曲线，同时显示进度百分比。

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(figsize=(9, 6), facecolor='white')
ax.set_facecolor('white')

x_full = np.linspace(-20, 20, 2000)
y_full = np.sinc(x_full / np.pi)

ax.set_xlim(-20, 20)
ax.set_ylim(-0.5, 1.2)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.set_xlabel('x', fontsize=12)
ax.set_ylabel('f(x)', fontsize=12)
ax.set_title(r'Animation: Drawing $f(x)=\frac{\sin x}{x}$',
             fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3)

# 创建可更新的对象
line, = ax.plot([], [], color='#2E86AB', linewidth=2.2)
point, = ax.plot([], [], 'o', color='#d62728', markersize=7)
text = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=11,
               verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.6))

n_frames = 120

def init():
    """初始化：清空所有动态对象"""
    line.set_data([], [])
    point.set_data([], [])
    text.set_text('')
    return line, point, text

def update(frame):
    """每一帧的更新逻辑"""
    idx = int((frame + 1) / n_frames * len(x_full))
    x = x_full[:idx]
    y = y_full[:idx]
    line.set_data(x, y)
    if idx > 0:
        point.set_data([x_full[idx-1]], [y_full[idx-1]])
        progress = (frame + 1) / n_frames * 100
        text.set_text(f'Progress: {progress:.0f}%')
    return line, point, text

anim = FuncAnimation(fig, update, frames=n_frames, init_func=init,
                     blit=True, interval=50)

# 保存为 MP4（需要 ffmpeg）
anim.save('math_animations/sinc_drawing.mp4', writer='ffmpeg', fps=30, dpi=120)

# 保存为 GIF
anim.save('math_animations/sinc_drawing.gif', writer='pillow', fps=30, dpi=80)

plt.close()
```

### 关键技巧

| 技巧 | 说明 |
|------|------|
| `line, = ax.plot(...)` | 末尾逗号表示只取返回列表的第一个元素，便于更新 |
| `set_data(x, y)` | 更新曲线数据，实现"绘制"效果 |
| 进度计算 | 用 `(frame + 1) / n_frames` 计算当前进度 |
| 尾随点 | 用 `point` 标记当前绘制到的位置 |

---

## 四、示例 2：几何图形的逐步构造

动画效果：依次画出三角形三边、内切圆、中线、高线，每个阶段显示说明文字。

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle

# 三角形顶点
A = np.array([0, 5])
B = np.array([-4, 0])
C = np.array([4, 0])

# 计算内切圆
a = np.linalg.norm(C - B)
b_len = np.linalg.norm(C - A)
c_len = np.linalg.norm(A - B)
perimeter = a + b_len + c_len
incenter = (a*A + b_len*B + c_len*C) / perimeter
r = abs(np.cross(B - A, C - A)) / perimeter

fig, ax = plt.subplots(figsize=(9, 8), facecolor='white')
ax.set_facecolor('white')
ax.set_xlim(-5.5, 5.5)
ax.set_ylim(-1.5, 6.5)
ax.set_aspect('equal')
ax.axis('off')

ax.set_title('Animation: Constructing Triangle Geometry',
             fontsize=14, fontweight='bold', pad=15)
status = ax.text(0, -1.2, '', ha='center', fontsize=12, color='#555555')

# 创建可更新对象
side_AB, = ax.plot([], [], color='#1f77b4', linewidth=2.5)
side_BC, = ax.plot([], [], color='#1f77b4', linewidth=2.5)
side_CA, = ax.plot([], [], color='#1f77b4', linewidth=2.5)

incircle = Circle(incenter, 0, fill=False, color='#d62728',
                  linewidth=2, linestyle='--')
ax.add_patch(incircle)

radius_line, = ax.plot([], [], color='#d62728', linewidth=1, linestyle=':')
median, = ax.plot([], [], color='#2ca02c', linewidth=1.8,
                  linestyle='-.', alpha=0.8)
altitude, = ax.plot([], [], color='#ff7f0e', linewidth=1.8,
                    linestyle=':', alpha=0.8)

n_frames = 150

def init():
    side_AB.set_data([], [])
    side_BC.set_data([], [])
    side_CA.set_data([], [])
    incircle.set_radius(0)
    radius_line.set_data([], [])
    median.set_data([], [])
    altitude.set_data([], [])
    status.set_text('')
    return (side_AB, side_BC, side_CA, incircle, radius_line,
            median, altitude, status)

def update(frame):
    # 阶段1：画 AB (0-30)
    if frame < 30:
        t = frame / 30
        p = A + t * (B - A)
        side_AB.set_data([A[0], p[0]], [A[1], p[1]])
        status.set_text('Step 1: Draw side AB')

    # 阶段2：画 BC (30-60)
    elif frame < 60:
        side_AB.set_data([A[0], B[0]], [A[1], B[1]])
        t = (frame - 30) / 30
        p = B + t * (C - B)
        side_BC.set_data([B[0], p[0]], [B[1], p[1]])
        status.set_text('Step 2: Draw side BC')

    # 阶段3：画 CA (60-90)
    elif frame < 90:
        side_AB.set_data([A[0], B[0]], [A[1], B[1]])
        side_BC.set_data([B[0], C[0]], [B[1], C[1]])
        t = (frame - 60) / 30
        p = C + t * (A - C)
        side_CA.set_data([C[0], p[0]], [C[1], p[1]])
        status.set_text('Step 3: Draw side CA')

    # 阶段4：画内切圆 (90-110)
    elif frame < 110:
        side_AB.set_data([A[0], B[0]], [A[1], B[1]])
        side_BC.set_data([B[0], C[0]], [B[1], C[1]])
        side_CA.set_data([C[0], A[0]], [C[1], A[1]])
        t = (frame - 90) / 20
        incircle.set_radius(r * t)
        t_a = (incenter[0], 0)
        radius_line.set_data([incenter[0], t_a[0]], [incenter[1], t_a[1]])
        status.set_text('Step 4: Construct incircle')

    # 阶段5：画中线 (110-130)
    elif frame < 130:
        # ... 保持前面状态
        M = (B + C) / 2
        t = (frame - 110) / 20
        p = A + t * (M - A)
        median.set_data([A[0], p[0]], [A[1], p[1]])
        status.set_text('Step 5: Draw median AM')

    # 阶段6：画高线 (130-150)
    else:
        # ... 保持前面状态
        t = (frame - 130) / 20
        p = A + t * (np.array([A[0], 0]) - A)
        altitude.set_data([A[0], p[0]], [A[1], p[1]])
        status.set_text('Step 6: Draw altitude AH')

    return (side_AB, side_BC, side_CA, incircle, radius_line,
            median, altitude, status)

anim = FuncAnimation(fig, update, frames=n_frames, init_func=init,
                     blit=False, interval=80)

anim.save('math_animations/triangle_construction.mp4', writer='ffmpeg', fps=30, dpi=120)
anim.save('math_animations/triangle_construction.gif', writer='pillow', fps=20, dpi=80)
plt.close()
```

### 分阶段动画的设计模式

```python
if frame < 30:
    # 阶段1
elif frame < 60:
    # 阶段2
elif frame < 90:
    # 阶段3
```

每个阶段完成一个独立的几何构造动作，让观众能跟上思路。

---

## 五、输出格式选择

| 格式 | 优点 | 缺点 | 适用场景 |
|------|------|------|---------|
| **MP4** | 文件小、清晰度高、便于嵌入网页/PPT | 需要 ffmpeg | 演示、教学视频 |
| **GIF** | 无需播放器、可直接插入 Markdown | 文件大、颜色少、帧率低 | 网页、聊天、简单演示 |
| **HTML5 (JS)** | 交互性强 | 需要额外库 | 网页交互 |

### 保存方法

```python
# MP4：需要安装 ffmpeg
anim.save('animation.mp4', writer='ffmpeg', fps=30, dpi=150)

# GIF
anim.save('animation.gif', writer='pillow', fps=20, dpi=80)

# 只保存部分帧为 GIF
anim.save('animation.gif', writer='pillow', fps=20, dpi=80,
          savefig_kwargs={'facecolor': 'white'})
```

### 检查 ffmpeg 是否安装

```bash
ffmpeg -version
```

如果没有安装：

- Ubuntu/Debian：`sudo apt-get install ffmpeg`
- macOS：`brew install ffmpeg`
- Windows：下载安装包并添加到 PATH

---

## 六、性能优化

### 1. 使用 blit 加速

```python
anim = FuncAnimation(fig, update, frames=120, init_func=init, blit=True)
```

`blit=True` 只重绘变化的部分，大幅提升性能。但要求 `update` 返回所有需要重绘的对象。

### 2. 减少数据点

动画不需要超高精度，适当降低采样点数：

```python
x = np.linspace(-10, 10, 500)  # 而不是 5000
```

### 3. 降低 DPI

GIF 尤其不需要高 DPI：

```python
anim.save('animation.gif', writer='pillow', fps=20, dpi=80)
```

### 4. 关闭抗锯齿（可选）

```python
plt.rcParams['antialiased'] = False
```

---

## 七、常见动画类型

| 动画类型 | 实现思路 |
|---------|---------|
| **逐点绘制** | 每次更新曲线的前 N 个点 |
| **参数变化** | 改变函数中的参数 a，观察 f(x, a) 的变化 |
| **几何构造** | 分阶段显示点、线、圆、角度 |
| **区域填充** | 逐渐扩大 fill_between 的范围 |
| **相切/交点** | 移动一条直线，显示与曲线的交点变化 |
| **坐标变换** | 展示旋转、缩放、平移的效果 |

---

## 八、从静态到动态的思考方式

设计数学动画时，先问自己三个问题：

1. **我想展示什么过程？**
   - 是画图的过程，还是变量变化的过程？

2. **观众应该关注什么？**
   - 用颜色、粗细、标注引导注意力

3. **节奏如何控制？**
   - 关键步骤慢一些，简单步骤快一些
   - 每个阶段用文本说明

---

## 九、进阶：用 Manim 做电影级数学动画

如果 `matplotlib.animation` 满足不了你，可以学习 **Manim**。

### Manim 的优势

- 专门用于数学动画
- 内置丰富的数学对象：坐标轴、函数曲线、几何图形、公式
- 动画过渡自然，效果接近 3Blue1Brown 的视频
- 支持 LaTeX 公式渲染

### 入门示例

```python
from manim import *

class SineWave(Scene):
    def construct(self):
        axes = Axes(x_range=[-PI, PI], y_range=[-1.5, 1.5])
        curve = axes.plot(lambda x: np.sin(x), color=BLUE)
        self.play(Create(axes))
        self.play(Create(curve), run_time=2)
        self.wait(1)
```

### 安装

```bash
pip install manim
```

### 运行

```bash
manim -pql sine_wave.py SineWave
```

---

## 十、完整项目结构建议

```
math_visualization/
├── math_images/
│   ├── elegant_trigonometric.svg
│   ├── elegant_triangle.svg
│   └── elegant_tangent_normal.svg
├── math_animations/
│   ├── sinc_drawing.mp4
│   ├── sinc_drawing.gif
│   ├── triangle_construction.mp4
│   └── triangle_construction.gif
├── static_plots.py
├── animations.py
└── README.md
```

---

## 参考资源

- matplotlib animation 文档：https://matplotlib.org/stable/api/animation_api.html
- Manim 官方文档：https://docs.manim.community/
- 3Blue1Brown Manim 教程：https://github.com/3b1b/manim
