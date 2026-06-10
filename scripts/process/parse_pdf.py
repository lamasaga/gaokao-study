#!/usr/bin/env python3
"""
PDF真题解析工具
将PDF格式的试卷转换为结构化文本/JSON数据
"""

import json
import re
from pathlib import Path
from typing import List, Dict, Optional

try:
    import pdfplumber
except ImportError:
    pdfplumber = None
    print("警告: 未安装 pdfplumber，请运行: pip install pdfplumber")


class PDFPaperParser:
    """高考PDF试卷解析器"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)
        self.year = self._extract_year()
        self.subject = self._extract_subject()
        self.questions = []
        
    def _extract_year(self) -> int:
        """从文件名或路径提取年份"""
        match = re.search(r'(20\d{2})', self.pdf_path.name)
        return int(match.group(1)) if match else 0
    
    def _extract_subject(self) -> str:
        """从文件名提取学科"""
        subjects = {
            '语文': 'chinese', '数学': 'mathematics', '英语': 'english',
            '物理': 'physics', '化学': 'chemistry', '生物': 'biology',
            '政治': 'politics', '历史': 'history', '地理': 'geography'
        }
        for cn, en in subjects.items():
            if cn in self.pdf_path.name:
                return en
        return 'unknown'
    
    def parse(self) -> List[Dict]:
        """解析PDF内容"""
        if pdfplumber is None:
            raise RuntimeError("pdfplumber 未安装")
            
        questions = []
        with pdfplumber.open(self.pdf_path) as pdf:
            full_text = ""
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"
            
            # 按题目分割（简化版，需根据实际格式调整）
            questions = self._split_questions(full_text)
            
        self.questions = questions
        return questions
    
    def _split_questions(self, text: str) -> List[Dict]:
        """将文本分割为独立题目"""
        # 匹配题号模式（如：一、1. （1）等）
        # 这是一个简化实现，实际需根据试卷格式调整
        pattern = r'([一二三四五六七八九十]+、.*?)(?=[一二三四五六七八九十]+、|$)'
        sections = re.findall(pattern, text, re.DOTALL)
        
        questions = []
        for i, section in enumerate(sections):
            questions.append({
                'section_id': i + 1,
                'raw_text': section.strip(),
                'year': self.year,
                'subject': self.subject
            })
        
        return questions
    
    def to_json(self, output_path: Optional[str] = None) -> str:
        """导出为JSON格式"""
        data = {
            'metadata': {
                'year': self.year,
                'subject': self.subject,
                'source_file': str(self.pdf_path),
                'question_count': len(self.questions)
            },
            'questions': self.questions
        }
        
        json_str = json.dumps(data, ensure_ascii=False, indent=2)
        
        if output_path:
            Path(output_path).write_text(json_str, encoding='utf-8')
        
        return json_str


def batch_process(input_dir: str, output_dir: str):
    """批量处理目录下的所有PDF"""
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    for pdf_file in input_path.rglob('*.pdf'):
        print(f"处理: {pdf_file}")
        try:
            parser = PDFPaperParser(str(pdf_file))
            parser.parse()
            
            out_file = output_path / f"{parser.year}_{parser.subject}.json"
            parser.to_json(str(out_file))
            print(f"  → 已保存: {out_file}")
        except Exception as e:
            print(f"  ✗ 错误: {e}")


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("用法:")
        print("  python parse_pdf.py <pdf文件> [输出json路径]")
        print("  python parse_pdf.py --batch <输入目录> <输出目录>")
        sys.exit(1)
    
    if sys.argv[1] == '--batch':
        batch_process(sys.argv[2], sys.argv[3])
    else:
        parser = PDFPaperParser(sys.argv[1])
        parser.parse()
        output = sys.argv[2] if len(sys.argv) > 2 else None
        print(parser.to_json(output))
