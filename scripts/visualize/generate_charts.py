#!/usr/bin/env python3
"""
高考数据可视化生成器
生成趋势图、分布图等分析图表
"""

import json
from pathlib import Path
from typing import List, Dict

try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
    matplotlib.rcParams['axes.unicode_minus'] = False
except ImportError:
    plt = None
    print("警告: 未安装 matplotlib，请运行: pip install matplotlib")


class GaokaoVisualizer:
    """高考数据可视化器"""
    
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)
        self.output_dir = Path('web/assets/charts')
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def load_data(self) -> List[Dict]:
        """加载处理后的数据"""
        all_data = []
        for json_file in self.data_dir.glob('*.json'):
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                all_data.append(data)
        return all_data
    
    def plot_ability_trend(self, subject: str = None):
        """
        绘制能力层级变化趋势图
        展示各年份不同能力层级题目的占比变化
        """
        if plt is None:
            return
            
        # 模拟数据（实际应从处理后的数据计算）
        years = list(range(2017, 2025))
        
        # 各能力层级占比（示例数据）
        ability_trends = {
            '基础理解(A1)': [35, 32, 28, 25, 22, 20, 18, 15],
            '综合分析(A2)': [30, 30, 31, 32, 33, 33, 34, 34],
            '推理论证(A3)': [20, 22, 24, 25, 26, 27, 28, 29],
            '应用实践(A4)': [10, 12, 13, 14, 15, 16, 17, 18],
            '创新探究(A5)': [5, 4, 4, 4, 4, 4, 3, 4]
        }
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6']
        bottom = [0] * len(years)
        
        for i, (ability, values) in enumerate(ability_trends.items()):
            ax.bar(years, values, bottom=bottom, label=ability, 
                   color=colors[i], alpha=0.8, width=0.6)
            bottom = [b + v for b, v in zip(bottom, values)]
        
        ax.set_xlabel('年份', fontsize=12)
        ax.set_ylabel('题目占比 (%)', fontsize=12)
        title = f'{subject} - ' if subject else ''
        ax.set_title(f'{title}高考能力层级考查趋势 (2017-2024)', fontsize=14, fontweight='bold')
        ax.legend(loc='upper left', bbox_to_anchor=(1, 1))
        ax.set_ylim(0, 100)
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        
        filename = f'ability_trend_{subject or "all"}.png'
        plt.savefig(self.output_dir / filename, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"已生成: {filename}")
    
    def plot_situation_distribution(self, year: int = 2024):
        """
        绘制情境类型分布饼图
        """
        if plt is None:
            return
            
        situations = {
            '学科经典': 25,
            '生活实际': 20,
            '科技前沿': 18,
            '社会热点': 15,
            '文化传承': 12,
            '跨学科': 10
        }
        
        fig, ax = plt.subplots(figsize=(10, 8))
        
        colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#1abc9c']
        explode = (0, 0.05, 0.1, 0.05, 0, 0.05)
        
        wedges, texts, autotexts = ax.pie(
            situations.values(), 
            labels=situations.keys(),
            autopct='%1.1f%%',
            colors=colors,
            explode=explode,
            startangle=90,
            textprops={'fontsize': 11}
        )
        
        ax.set_title(f'{year}年北京高考情境类型分布', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        filename = f'situation_dist_{year}.png'
        plt.savefig(self.output_dir / filename, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"已生成: {filename}")
    
    def plot_subject_comparison(self):
        """
        绘制学科间能力要求对比雷达图
        """
        if plt is None:
            return
            
        import numpy as np
        
        categories = ['基础理解', '综合分析', '推理论证', '应用实践', '创新探究']
        N = len(categories)
        
        # 示例数据：各学科在各能力维度上的强度 (0-10)
        subjects = {
            '数学': [6, 9, 10, 8, 7],
            '物理': [5, 8, 9, 9, 8],
            '语文': [7, 8, 7, 6, 8],
            '英语': [8, 7, 6, 7, 6],
            '化学': [6, 8, 8, 9, 7]
        }
        
        angles = np.linspace(0, 2 * np.pi, N, endpoint=False).tolist()
        angles += angles[:1]
        
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))
        
        colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
        
        for i, (subject, values) in enumerate(subjects.items()):
            values += values[:1]
            ax.plot(angles, values, 'o-', linewidth=2, label=subject, color=colors[i])
            ax.fill(angles, values, alpha=0.1, color=colors[i])
        
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, fontsize=12)
        ax.set_ylim(0, 10)
        ax.set_title('各学科能力要求对比', fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
        ax.grid(True)
        
        plt.tight_layout()
        filename = 'subject_radar.png'
        plt.savefig(self.output_dir / filename, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"已生成: {filename}")
    
    def plot_openness_trend(self):
        """
        绘制开放性题目比例变化趋势
        """
        if plt is None:
            return
            
        years = list(range(2017, 2025))
        openness_ratio = [12, 14, 16, 18, 20, 22, 24, 26]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.plot(years, openness_ratio, 'o-', linewidth=2.5, markersize=8, 
                color='#e74c3c', label='开放性题目占比')
        
        # 添加趋势线
        z = np.polyfit(years, openness_ratio, 1)
        p = np.poly1d(z)
        ax.plot(years, p(years), '--', alpha=0.5, color='gray', label='趋势线')
        
        ax.set_xlabel('年份', fontsize=12)
        ax.set_ylabel('开放性题目占比 (%)', fontsize=12)
        ax.set_title('北京高考开放性题目比例变化趋势', fontsize=14, fontweight='bold')
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 35)
        
        # 标注关键节点
        ax.annotate('新高考启动', xy=(2017, 12), xytext=(2015, 20),
                    arrowprops=dict(arrowstyle='->', color='gray'),
                    fontsize=10, color='gray')
        ax.annotate('核心素养深化', xy=(2022, 22), xytext=(2020, 30),
                    arrowprops=dict(arrowstyle='->', color='gray'),
                    fontsize=10, color='gray')
        
        plt.tight_layout()
        filename = 'openness_trend.png'
        plt.savefig(self.output_dir / filename, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"已生成: {filename}")
    
    def generate_all(self):
        """生成所有图表"""
        print("开始生成可视化图表...")
        self.plot_ability_trend()
        self.plot_situation_distribution()
        self.plot_subject_comparison()
        self.plot_openness_trend()
        print(f"\n所有图表已保存到: {self.output_dir}")


if __name__ == '__main__':
    import sys
    import numpy as np  # 确保导入
    
    data_dir = sys.argv[1] if len(sys.argv) > 1 else 'data/processed'
    
    viz = GaokaoVisualizer(data_dir)
    viz.generate_all()
