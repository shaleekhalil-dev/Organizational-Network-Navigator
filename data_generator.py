import pandas as pd
import numpy as np
import random
def generate():
    np.random.seed(99)
    emps = [f"Emp_{i}" for i in range(1, 51)]
    depts = ['IT', 'HR', 'Marketing', 'Sales', 'Finance']
    emp_depts = {e: random.choice(depts) for e in emps}
    interactions = []
    for _ in range(600):
        s, t = random.sample(emps, 2)
        interactions.append({'Source': s, 'Target': t, 'Strength': random.randint(1,10)})
    pd.DataFrame(interactions).to_csv('data/employee_interactions.csv', index=False)
    pd.DataFrame(list(emp_depts.items()), columns=['EmployeeID', 'Department']).to_csv('data/employee_nodes.csv', index=False)
    print("Network Data Generated.")
if __name__ == "__main__": generate()