from pptx import Presentation
from pptx.util import Inches, Pt
import logging

class PresenterAgent
    
    Presenter Agent 学术成果渲染器。
    将经过物理校验的数据，渲染为 Office 原生可编辑的组会 PPT。
    
    def __init__(self)
        self.logger = logging.getLogger(PresenterAgent)

    def generate_native_ppt(self, data dict, output_path str)
        self.logger.info(Generating Vector-based Native PPTX...)
        prs = Presentation()
        
        # 使用空白版式
        slide_layout = prs.slide_layouts[5] 
        slide = prs.slides.add_slide(slide_layout)
        
        # 添加标题
        title = slide.shapes.title
        title.text = Pb-Li Deuterium Permeation Analysis
        
        # 构建原生表格 (替代截图位图)
        rows, cols = 2, 3
        left = Inches(1.0)
        top = Inches(2.0)
        width = Inches(8.0)
        height = Inches(1.2)
        
        table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
        table = table_shape.table
        
        # 填充表头与校验后的数据
        headers = [Temp (K), Pressure (Pa), Flux (molm2s)]
        for i, header in enumerate(headers)
            table.cell(0, i).text = header
            
        table.cell(1, 0).text = str(data.get(temperature_k))
        table.cell(1, 1).text = str(data.get(pressure_pa))
        table.cell(1, 2).text = f{data.get('steady_flux').2e}
        
        prs.save(output_path)
        self.logger.info(f✅ 成功生成原生可编辑 PPT {output_path})