from fpdf import FPDF
import os
import pandas as pd

def convert():
    print("Step: Generating Professional PDF...")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", 'B', 16)
    pdf.cell(0, 15, "Organizational Network Analysis (ONA) Strategic Report", ln=True, align='C')
    
    # إضافة نص تحليلي (حل مشكلة الملف الفارغ)
    pdf.set_font("Helvetica", size=11)
    analysis_text = (
        "This report identifies the informal leaders within the digital workplace. "
        "By mapping interactions, we can detect 'Opinion Leaders' who drive culture "
        "and 'Bridges' who connect isolated departments. This is a core component "
        "of our DBA strategy for humanizing digital work environments."
    )
    pdf.multi_cell(0, 8, analysis_text)
    pdf.ln(10)
    
    # إضافة الصورة
    if os.path.exists('figures/organizational_human_map.png'):
        pdf.image('figures/organizational_human_map.png', x=10, w=190)
    
    pdf.ln(5)
    pdf.set_font("Helvetica", 'B', 12)
    pdf.cell(0, 10, "Strategic Recommendations:", ln=True)
    pdf.set_font("Helvetica", size=10)
    pdf.multi_cell(0, 7, "- Empower identified influencers to lead digital transitions.\n"
                         "- Support isolated nodes at the network periphery to prevent burnout.\n"
                         "- Monitor 'Bridge' employees as key assets for innovation flow.")

    pdf.output("outputs/ONA_Final_Report.pdf")
    print("PDF Report Generated with Full Content!")
if __name__ == "__main__": convert()