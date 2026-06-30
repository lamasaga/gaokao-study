# Python 绘制精美静态数学图像完全指南

> 版本：静态图像美化版
> 工具：Python + matplotlib
> 目标：生成接近出版物质量的数学函数图像和几何图形

---

## 一、核心思路

用 Python 绘制精美数学图像的流程：

```
编写 Python 代码 → 调用 matplotlib 绘图 → 配置样式和标注 → 保存为 SVG/PNG/PDF
```

与默认的"快速出图"不同，精美图像的关键在于：

1. **全局样式统一**：配色、线宽、字体、网格
2. **图层管理**：明确什么在上、什么在下
3. **辅助元素**：阴影、标注、箭头、图例、标题
4. **数学排版**：用 LaTeX 语法渲染公式
5. **输出分辨率**：高 DPI + SVG 矢量格式

---

## 二、matplotlib 全局样式配置

```python
from matplotlib import rcParams

rcParams['font.size'] = 11
rcParams['axes.linewidth'] = 0.8
rcParams['axes.edgecolor'] = '#333333'
rcParams['xtick.major.width'] = 0.6
rcParams['ytick.major.width'] = 0.6
rcParams['grid.linewidth'] = 0.4
rcParams['grid.alpha'] = 0.4
```

### 推荐专业配色方案

```python
COLORS = {
    'primary': '#1f77b4',    # 蓝
    'secondary': '#ff7f0e',  # 橙
    'accent': '#2ca02c',     # 绿
    'highlight': '#d62728',  # 红
    'neutral': '#7f7f7f',    # 灰
    'background': '#fafafa', # 背景
    'text': '#1a1a1a'        # 文字
}
```

这是 matplotlib 默认的 tab10 配色，经过长期验证，适合学术图表。

---

## 三、精美函数图像示例

### 3.1 三角函数对比图（带阴影区域和关键点标注）

```python
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 6), facecolor='#fafafa')
ax.set_facecolor('#fafafa')

x = np.linspace(-2*np.pi, 2*np.pi, 1000)
y_sin = np.sin(x)
y_cos = np.cos(x)
y_tan = np.tan(x)
y_tan_clipped = np.where(np.abs(y_tan) > 10, np.nan, y_tan)

# 绘制三条曲线
ax.plot(x, y_sin, color='#1f77b4', linewidth=2.2, label=r'$\sin x$', zorder=3)
ax.plot(x, y_cos, color='#ff7f0e', linewidth=2.2, label=r'$\cos x$', zorder=3)
ax.plot(x, y_tan_clipped, color='#2ca02c', linewidth=1.8, alpha=0.8, 
        label=r'$\tan x$', zorder=2)

# 填充 sin 和 cos 之间的区域
ax.fill_between(x, y_sin, y_cos, where=(y_sin >= y_cos),
                color='#1f77b4', alpha=0.12, interpolate=True)
ax.fill_between(x, y_sin, y_cos, where=(y_sin < y_cos),
                color='#ff7f0e', alpha=0.12, interpolate=True)

# 坐标轴
ax.axhline(y=0, color='#333333', linewidth=0.8, zorder=1)
ax.axvline(x=0, color='#333333', linewidth=0.8, zorder=1)

# 关键点标注
key_points = [
    (0, 0, r'$O$', (-0.3, -0.4)),
    (np.pi/2, 1, r'$\left(\frac{\pi}{2}, 1\right)$', (0.2, 0.3)),
    (-np.pi/2, -1, r'$\left(-\frac{\pi}{2}, -1\right)$', (-2.2, -0.5)),
    (np.pi, -1, r'$(\pi, -1)$', (0.2, -0.5)),
]
for px, py, label, offset in key_points:
    ax.plot(px, py, 'o', color='#d62728', markersize=5, zorder=4)
    ax.annotate(label, xy=(px, py), xytext=(px+offset[0], py+offset[1]),
                fontsize=10, color='#1a1a1a',
                arrowprops=dict(arrowstyle='->', color='#7f7f7f', lw=0.8))

# 渐近线
for k in [-1, 0, 1]:
    x_asym = np.pi/2 + k*np.pi
    ax.axvline(x=x_asym, color='#2ca02c', linewidth=1, linestyle=':', alpha=0.6, zorder=1)

ax.set_xlim(-2*np.pi, 2*np.pi)
ax.set_ylim(-3, 3)
ax.set_xlabel(r'$x$', fontsize=13)
ax.set_ylabel(r'$y$', fontsize=13)
ax.set_title(r'Elegant Trigonometric Functions: $\sin x$, $\cos x$, and $\tan x$',
             fontsize=15, fontweight='bold', pad=15)
ax.legend(loc='upper right', frameon=True, fancybox=True,
          edgecolor='#cccccc', facecolor='white', fontsize=11)
ax.grid(True, linestyle='-', alpha=0.3, color='#999999')

fig.text(0.5, 0.02,
         'Figure 1: The fundamental trigonometric functions with shaded regions.',
         ha='center', fontsize=9, style='italic', color='#666666')

plt.tight_layout(rect=[0, 0.05, 1, 1])
plt.savefig('math_images/elegant_trigonometric.svg', format='svg', dpi=200,
            bbox_inches='tight', facecolor='#fafafa')
plt.show()
```

**效果要点：**

- 三条曲线用不同颜色区分，正切函数用半透明降低视觉干扰
- `fill_between` 填充 sin/cos 之间的区域，增强视觉层次
- 关键点用红色圆点 + 箭头标注
- 渐近线用点线表示
- 底部添加图注说明

---

### 3.2 极简 TikZ 风格：曲线 + 切线 + 法线

```python
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 5), facecolor='white')

x = np.linspace(-1, 3, 500)
y = x**3 - 3*x**2 + 2

ax.plot(x, y, color='#000000', linewidth=1.5, label=r'$f(x)=x^3-3x^2+2$')

# 切线
x0 = 1
y0 = x0**3 - 3*x0**2 + 2
slope = 3*x0**2 - 6*x0
tangent_x = np.linspace(-0.5, 2.5, 100)
tangent_y = y0 + slope*(tangent_x - x0)
ax.plot(tangent_x, tangent_y, color='#e74c3c', linewidth=1.2,
        linestyle='--', label='tangent at $x=1$')

# 法线
normal_slope = -1/slope
normal_x = np.linspace(0.3, 1.7, 100)
normal_y = y0 + normal_slope*(normal_x - x0)
ax.plot(normal_x, normal_y, color='#3498db', linewidth=1.2,
        linestyle='-.', label='normal at $x=1$')

ax.plot(x0, y0, 'o', color='#e74c3c', markersize=6)
ax.annotate(r'$P(1,0)$', xy=(x0, y0), xytext=(x0+0.3, y0+0.5),
            fontsize=11, arrowprops=dict(arrowstyle='->', color='gray', lw=0.7))

ax.axhline(y=0, color='black', linewidth=0.6)
ax.axvline(x=0, color='black', linewidth=0.6)
ax.set_xticks([-1, 0, 1, 2, 3])
ax.set_yticks([-3, -2, -1, 0, 1, 2, 3])
ax.set_xlim(-1.2, 3.2)
ax.set_ylim(-3.5, 3)
ax.set_title(r'Minimalist Style: Cubic Curve with Tangent and Normal',
             fontsize=14, fontweight='bold')
ax.legend(loc='lower right', frameon=True, edgecolor='black')
ax.grid(True, linestyle=':', alpha=0.4)

plt.tight_layout()
plt.savefig('math_images/elegant_tangent_normal.svg', format='svg', dpi=200, bbox_inches='tight')
plt.show()
```

**风格特点：**

- 白色背景，黑色主曲线
- 辅助线用红/蓝区分，线型不同
- 细网格，不喧宾夺主
- 类似 LaTeX/TikZ 的学术出版物风格

---

## 四、精美几何图形示例

### 4.1 三角形 + 内切圆 + 中线 + 高线

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

fig, ax = plt.subplots(figsize=(9, 8), facecolor='white')

# 顶点
A = np.array([0, 5])
B = np.array([-4, 0])
C = np.array([4, 0])

# 三角形三边
ax.plot([A[0], B[0]], [A[1], B[1]], color='#1f77b4', linewidth=2.5)
ax.plot([B[0], C[0]], [B[1], C[1]], color='#1f77b4', linewidth=2.5)
ax.plot([C[0], A[0]], [C[1], A[1]], color='#1f77b4', linewidth=2.5)

# 计算内切圆
a = np.linalg.norm(C - B)
b = np.linalg.norm(C - A)
c = np.linalg.norm(A - B)
perimeter = a + b + c
incenter = (a*A + b*B + c*C) / perimeter
r = abs(np.cross(B - A, C - A)) / perimeter

# 画内切圆
circle = Circle(incenter, r, fill=False, color='#d62728', linewidth=2,
                linestyle='--')
ax.add_patch(circle)

# 内切圆切点与半径
# 对 BC 边（y=0）的切点
t_a = (incenter[0], 0)
ax.plot(t_a[0], t_a[1], 'o', color='#d62728', markersize=5)
ax.plot([incenter[0], t_a[0]], [incenter[1], t_a[1]],
        color='#d62728', linewidth=1, linestyle=':')

# 中线 AM
midpoint_BC = (B + C) / 2
ax.plot([A[0], midpoint_BC[0]], [A[1], midpoint_BC[1]],
        color='#2ca02c', linewidth=1.8, linestyle='-.', alpha=0.8)
ax.plot(midpoint_BC[0], midpoint_BC[1], 'o', color='#2ca02c', markersize=5)
ax.text(midpoint_BC[0]+0.15, midpoint_BC[1]-0.35, r'$M$',
        fontsize=12, color='#2ca02c', fontweight='bold')

# 高线 AH
ax.plot([A[0], A[0]], [A[1], 0], color='#ff7f0e', linewidth=1.8,
        linestyle=':', alpha=0.8)
ax.plot(A[0], 0, 'o', color='#ff7f0e', markersize=5)
ax.text(A[0]+0.15, -0.35, r'$H$', fontsize=12, color='#ff7f0e', fontweight='bold')

# 直角标记
size = 0.25
# H 处
ax.plot([A[0]-size, A[0]-size, A[0]], [0, size, size], color='#ff7f0e', linewidth=1.2)
# 切点处
ax.plot([t_a[0], t_a[0]], [0, size], color='#d62728', linewidth=1.2)
ax.plot([t_a[0], t_a[0]+size], [size, size], color='#d62728', linewidth=1.2)

# 角度标注
arc_A = Arc(A, 1.2, 1.2, angle=0, theta1=-90, theta2=-30,
            color='#9467bd', linewidth=1.5)
ax.add_patch(arc_A)
ax.text(A[0]+0.45, A[1]-0.6, r'$\alpha$', fontsize=12, color='#9467bd')

arc_B = Arc(B, 1.0, 1.0, angle=0, theta1=40, theta2=90,
            color='#9467bd', linewidth=1.5)
ax.add_patch(arc_B)
ax.text(B[0]+0.35, B[1]+0.45, r'$\beta$', fontsize=12, color='#9467bd')

# 顶点标签
ax.text(A[0]-0.25, A[1]+0.25, r'$A$', fontsize=15, fontweight='bold')
ax.text(B[0]-0.45, B[1]-0.25, r'$B$', fontsize=15, fontweight='bold')
ax.text(C[0]+0.2, C[1]-0.25, r'$C$', fontsize=15, fontweight='bold')

# 其他标注
ax.text(0.3, 2.2, r'$I$', fontsize=12, color='#d62728', fontweight='bold')
ax.text(2.5, 3.2, 'median', fontsize=9, color='#2ca02c', style='italic')
ax.text(-0.8, 2.2, 'altitude', fontsize=9, color='#ff7f0e', style='italic', rotation=90)

# 边长标注
ax.text((A[0]+B[0])/2-0.6, (A[1]+B[1])/2+0.3, r'$c$', fontsize=12, color='#1f77b4')
ax.text((A[0]+C[0])/2+0.4, (A[1]+C[1])/2+0.3, r'$b$', fontsize=12, color='#1f77b4')
ax.text((B[0]+C[0])/2, (B[1]+C[1])/2-0.4, r'$a$', fontsize=12, color='#1f77b4')

ax.set_xlim(-5.5, 5.5)
ax.set_ylim(-1.5, 6.5)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title(r'Euclidean Triangle with Incircle, Median, and Altitude',
             fontsize=15, fontweight='bold', pad=15)

fig.text(0.5, 0.02,
         'Figure 2: A triangle ABC with incircle, median AM, altitude AH, and angle annotations.',
         ha='center', fontsize=9, style='italic', color='#666666')

plt.tight_layout(rect=[0, 0.05, 1, 1])
plt.savefig('math_images/elegant_triangle.svg', format='svg', dpi=200, bbox_inches='tight')
plt.show()
```

**几何要点：**

- 三角形三边用粗实线
- 内切圆用虚线，圆心和切点清晰标注
- 中线用点划线，高线用点线，线型区分明确
- 直角用小方块标记
- 角度用弧线 + 希腊字母标注
- 边长 a, b, c 用不同位置标注
- 关闭坐标轴，让图形更干净

---

## 五、提升图像质量的关键技巧

### 5.1 图层顺序（zorder）

```python
ax.plot(x, y, zorder=3)      # 曲线在最上层
ax.grid(True, zorder=1)      # 网格在最下层
ax.scatter(..., zorder=4)    # 关键点在最上层
```

### 5.2 标注技巧

```python
ax.annotate(
    r'$P(x_0, y_0)$',
    xy=(x0, y0),                    # 箭头指向的位置
    xytext=(x0+0.5, y0+0.5),        # 文字位置
    fontsize=11,
    arrowprops=dict(arrowstyle='->', color='gray', lw=0.8)
)
```

### 5.3 阴影与填充

```python
# 两条曲线之间的填充
ax.fill_between(x, y1, y2, where=(y1 >= y2), color='blue', alpha=0.15)

# 曲线下方的填充
ax.fill_between(x, 0, y, color='red', alpha=0.1)
```

### 5.4 输出设置

```python
# SVG 矢量图，适合嵌入文档
plt.savefig('figure.svg', format='svg', dpi=200, bbox_inches='tight')

# PNG 位图，适合网页展示
plt.savefig('figure.png', format='png', dpi=300, bbox_inches='tight')

# PDF，适合 LaTeX 论文
plt.savefig('figure.pdf', format='pdf', bbox_inches='tight')
```

---

## 六、中文显示配置

在本地有 CJK 字体的系统上，可以这样配置：

```python
plt.rcParams['font.sans-serif'] = [
    'Noto Sans CJK SC',
    'WenQuanYi Micro Hei',
    'Microsoft YaHei',
    'SimHei',
    'DejaVu Sans'
]
plt.rcParams['axes.unicode_minus'] = False
```

常用中文字体：

| 字体名 | 系统 |
|--------|------|
| Noto Sans CJK SC | Linux |
| WenQuanYi Micro Hei | Linux |
| Microsoft YaHei | Windows |
| SimHei | Windows |
| PingFang SC | macOS |
| Heiti SC | macOS |

---

## 七、从"能看"到"精美"的检查清单

| 检查项 | 说明 |
|--------|------|
| 配色协调 | 避免过于鲜艳，使用专业配色 |
| 线宽适中 | 主曲线 2.0+，辅助线 1.0-1.5 |
| 网格不抢戏 | 透明度 0.3 以下，线型用点线 |
| 标注清晰 | 字体大小一致，避免重叠 |
| 标题完整 | 包含图像主题和必要上下文 |
| 图例明确 | 位置不遮挡主体 |
| 输出高清 | SVG 最佳，PNG 至少 300 DPI |
| 留白合适 | 用 `bbox_inches='tight'` 自动裁剪 |

---

## 八、下一步：动态动画

静态图像的进阶是动态动画，常用工具是 **Manim**。它可以把：

- 函数图像的绘制过程
- 几何图形的逐步构造
- 数学概念的动态演示

制作成高质量视频或 GIF。动态部分的指南见另一份文档。

---

## 参考资源

- matplotlib 官方文档：https://matplotlib.org/stable/
- matplotlib 配色参考：https://matplotlib.org/stable/tutorials/colors/colors.html
- LaTeX 数学符号表：https://oeis.org/wiki/List_of_LaTeX_mathematical_symbols
