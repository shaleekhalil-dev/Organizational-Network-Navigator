import pandas as pd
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
        f.write("ONA Strategic Insights:\n")
        f.write(top_5[['EmployeeID', 'Department', 'Opinion_Leadership_Score']].to_string())
    print("Network Metrics Calculated Successfully.")
if __name__ == "__main__": analyze()