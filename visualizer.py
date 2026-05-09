import pandas as pd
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
if __name__ == "__main__": visualize()