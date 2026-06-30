# 生成数学函数 SVG 图像
# 使用 matplotlib 生成与 LaTeX/TikZ 等价的矢量图像

import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from mpl_toolkits.mplot3d import Axes3D

OUTPUT_DIR = "math_images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.dpi'] = 150
plt.rcParams['font.size'] = 10


# 1. Sinc 函数
x = np.linspace(-20, 20, 2000)
y = np.sinc(x / np.pi)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, y, color='#2E86AB', linewidth=1.8)
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.set_xlim(-20, 20)
ax.set_ylim(-0.4, 1.1)
ax.set_title(r'$f(x)=\frac{\sin x}{x}$', fontsize=14)
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.grid(True, alpha=0.3)
ax.text(0.98, 0.95, r'$\lim_{x\to 0}\frac{\sin x}{x}=1$',
        transform=ax.transAxes, ha='right', va='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'sinc_function.svg'), format='svg', bbox_inches='tight')
plt.close()


# 2. 无限振荡函数 x*sin(1/x)
x = np.linspace(-0.5, 0.5, 10000)
y = np.where(np.abs(x) < 1e-15, 0, x * np.sin(1 / x))

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, y, color='#A23B72', linewidth=1.2)
ax.plot(x, x, '--', color='gray', alpha=0.5, linewidth=1, label=r'$y=x$')
ax.plot(x, -x, '--', color='gray', alpha=0.5, linewidth=1, label=r'$y=-x$')
ax.axhline(0, color='black', linewidth=0.5)
ax.axvline(0, color='black', linewidth=0.5)
ax.set_xlim(-0.5, 0.5)
ax.set_ylim(-0.5, 0.5)
ax.set_title(r'$f(x)=x\sin\frac{1}{x}$', fontsize=14)
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.legend(loc='upper right')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'oscillating_function.svg'), format='svg', bbox_inches='tight')
plt.close()


# 3. 利萨茹曲线
t = np.linspace(0, 2 * np.pi, 3000)
a, b = 3, 2
delta = np.pi / 4
x = np.sin(a * t + delta)
y = np.sin(b * t)

fig, ax = plt.subplots(figsize=(6, 6))
points = np.array([x, y]).T.reshape(-1, 1, 2)
segments = np.concatenate([points[:-1], points[1:]], axis=1)
lc = LineCollection(segments, cmap='plasma', norm=plt.Normalize(0, 2 * np.pi))
lc.set_array(t)
lc.set_linewidth(1.5)
ax.add_collection(lc)
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-1.1, 1.1)
ax.set_aspect('equal')
ax.set_title(r'Lissajous Curve: $x=\sin(3t+\frac{\pi}{4}),\ y=\sin(2t)$', fontsize=12)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.grid(True, alpha=0.3)
plt.colorbar(lc, ax=ax, label='t')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'lissajous_curve.svg'), format='svg', bbox_inches='tight')
plt.close()


# 4. 3D 波纹曲面 z = sin(sqrt(x^2+y^2))
x = np.linspace(-5, 5, 60)
y = np.linspace(-5, 5, 60)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none', alpha=0.9)
ax.set_title(r'$z=\sin(\sqrt{x^2+y^2})$', fontsize=14)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')
fig.colorbar(surf, shrink=0.5, aspect=10, label='z')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'ripple_surface.svg'), format='svg', bbox_inches='tight')
plt.close()


# 5. 波纹曲面的等高线图
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

fig, ax = plt.subplots(figsize=(8, 7))
contour = ax.contourf(X, Y, Z, levels=20, cmap='viridis')
ax.set_aspect('equal')
ax.set_title(r'Contour Plot of $z=\sin(\sqrt{x^2+y^2})$', fontsize=14)
ax.set_xlabel('x')
ax.set_ylabel('y')
plt.colorbar(contour, label='z')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'ripple_contour.svg'), format='svg', bbox_inches='tight')
plt.close()

print("All SVG images generated successfully.")
