import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from pptx import Presentation
from pptx.util import Inches, Pt
from workflows.state import GraphState

class WriterAgent:
    def __init__(self):
        self.reports_dir = "reports"
        os.makedirs(self.reports_dir, exist_ok=True)

    def write_reports(self, state: GraphState) -> GraphState:
        print("---WRITER AGENT---")
        task = state["task"]
        analysis = state["analysis"]
        insights = state["insights"]
        chart_paths = analysis.get("chart_paths", [])
        
        pdf_path = os.path.join(self.reports_dir, "business_report.pdf")
        ppt_path = os.path.join(self.reports_dir, "business_presentation.pptx")
        
        self._generate_pdf(pdf_path, task, analysis, insights, chart_paths)
        self._generate_ppt(ppt_path, task, analysis, insights, chart_paths)
        
        state["report_paths"] = {
            "pdf": pdf_path,
            "pptx": ppt_path
        }
        return state

    def _generate_pdf(self, path, title, analysis, insights, charts):
        doc = SimpleDocTemplate(path, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []

        # Title
        story.append(Paragraph(f"Executive Report: {title}", styles['Title']))
        story.append(Spacer(1, 12))

        # KPI Summary
        story.append(Paragraph("Key Performance Indicators", styles['Heading2']))
        kpi_data = [[str(k), str(v)] for k, v in analysis.items() if k != 'chart_paths']
        if kpi_data:
            t = Table(kpi_data)
            t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                                   ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                                   ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                                   ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                                   ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                                   ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                                   ('GRID', (0, 0), (-1, -1), 1, colors.black)]))
            story.append(t)
        story.append(Spacer(1, 12))

        # Insights
        story.append(Paragraph("Strategic Insights", styles['Heading2']))
        for insight in insights:
            story.append(Paragraph(f"• {insight}", styles['Normal']))
            story.append(Spacer(1, 6))
        story.append(Spacer(1, 12))

        # Charts
        story.append(Paragraph("Data Visualizations", styles['Heading2']))
        for chart in charts:
            if os.path.exists(chart):
                story.append(Image(chart, width=400, height=250))
                story.append(Spacer(1, 12))

        doc.build(story)

    def _generate_ppt(self, path, title, analysis, insights, charts):
        prs = Presentation()
        
        # Title Slide
        slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(slide_layout)
        title_shape = slide.shapes.title
        subtitle_shape = slide.placeholders[1]
        title_shape.text = "Business Performance Report"
        subtitle_shape.text = title

        # KPI Slide
        slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(slide_layout)
        title_shape = slide.shapes.title
        title_shape.text = "Key Performance Indicators"
        content_shape = slide.placeholders[1]
        tf = content_shape.text_frame
        for k, v in analysis.items():
            if k != 'chart_paths':
                p = tf.add_paragraph()
                p.text = f"{k}: {v}"
                p.level = 0

        # Insights Slide
        slide = prs.slides.add_slide(slide_layout)
        title_shape = slide.shapes.title
        title_shape.text = "Strategic Insights"
        tf = slide.placeholders[1].text_frame
        for insight in insights:
            p = tf.add_paragraph()
            p.text = insight
            p.level = 0

        # Chart Slides
        for chart in charts:
            if os.path.exists(chart):
                slide_layout = prs.slide_layouts[5] # Blank slide with title
                slide = prs.slides.add_slide(slide_layout)
                title_shape = slide.shapes.title
                title_shape.text = os.path.basename(chart).replace(".png", "").replace("_", " ").title()
                slide.shapes.add_picture(chart, Inches(1), Inches(1.5), width=Inches(8))

        prs.save(path)
