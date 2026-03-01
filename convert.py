# convert_to_pkl.py
import networkx as nx
import pickle
import os

os.makedirs("datasets/pkl", exist_ok=True)

datasets = {
    "facebook": "datasets/raw/facebook.txt",
    "amazon": "datasets/raw/amazon.txt"
}

for name, txt_path in datasets.items():
    pkl_path = f"datasets/pkl/{name}.pkl"
    print(f"Converting {name} to .pkl format...")

    G = nx.read_edgelist(txt_path, nodetype=int)
    G = G.to_undirected()  # Both are undirected

    with open(pkl_path, "wb") as f:
        pickle.dump(G, f)

print("All datasets converted to .pkl format.")