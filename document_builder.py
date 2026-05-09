from docx import Document
import os
def build():
    doc = Document(); doc.add_heading('ONA Executive Report', 0)
    if os.path.exists('figures/organizational_human_map.png'): doc.add_picture('figures/organizational_human_map.png')
    doc.save('outputs/ONA_Executive_Report.docx')
    print("Word Document Ready.")
if __name__ == "__main__": build()