import os
import subprocess

# محتوى الملفات المطور مع التركيز على النصوص والتحليل الإحصائي
project_files = {
    "network_analyzer.py": """import pandas as pd
import networkx as nx
def analyze():
    print("Step: Analyzing Network Metrics...")
    edges = pd.read_csv('data/employee_interactions.csv')
    nodes = pd.read_csv('data/employee_nodes.csv')
    G = nx.from_pandas_edgelist(edges, 'Source', 'Target', create_using=nx.DiGraph())
    
    # حساب المركزية (قادة الرأي والجسور)
    deg = nx.degree_centrality(G)
    bet = nx.betweenness_centrality(G)
    
    metrics = pd.DataFrame({
        'EmployeeID': deg.keys(), 
        'Opinion_Leadership_Score': [round(v*100, 2) for v in deg.values()],
        'Bridge_Score': [round(v*100, 2) for v in bet.values()]
    })
    
    final = metrics.merge(nodes, on='EmployeeID')
    final.to_csv('data/network_metrics.csv', index=False)
    
    # توليد ملخص نصي للتقرير
    top_5 = final.nlargest(5, 'Opinion_Leadership_Score')
    with open('outputs/analysis_summary.txt', 'w', encoding='utf-8') as f:
        f.write("ONA Strategic Insights:\\n")
        f.write(top_5[['EmployeeID', 'Department', 'Opinion_Leadership_Score']].to_string())
    print("Network Metrics Calculated Successfully.")
if __name__ == "__main__": analyze()""",

    "visualizer.py": """import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
def visualize():
    print("Step: Generating Human Map Visualization...")
    edges = pd.read_csv('data/employee_interactions.csv')
    metrics = pd.read_csv('data/network_metrics.csv').set_index('EmployeeID')
    G = nx.from_pandas_edgelist(edges, 'Source', 'Target')
    
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, k=0.4)
    
    # رسم العقد بأحجام تعتمد على التأثير
    nx.draw(G, pos, with_labels=True, 
            node_size=[metrics.loc[n, 'Opinion_Leadership_Score']*150 for n in G.nodes()], 
            node_color='skyblue', edge_color='silver', alpha=0.8, font_size=8)
            
    plt.title("Organizational Human Map: Informal Influence Network", fontsize=14)
    plt.savefig('figures/organizational_human_map.png', dpi=300)
    print("Visual Map Saved in figures/.")
if __name__ == "__main__": visualize()""",

    "pdf_converter.py": """from fpdf import FPDF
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
    pdf.multi_cell(0, 7, "- Empower identified influencers to lead digital transitions.\\n"
                         "- Support isolated nodes at the network periphery to prevent burnout.\\n"
                         "- Monitor 'Bridge' employees as key assets for innovation flow.")

    pdf.output("outputs/ONA_Final_Report.pdf")
    print("PDF Report Generated with Full Content!")
if __name__ == "__main__": convert()"""
}

# تحديث الملفات
for filename, content in project_files.items():
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

print("All files updated. Running the pipeline...")
subprocess.run(['python', 'run_all.py'])