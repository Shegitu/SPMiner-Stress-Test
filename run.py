import pickle
import os
import time
import tracemalloc
import random
import networkx as nx

os.makedirs("results", exist_ok=True)

datasets = ["facebook", "amazon"]
strategies = ["MCTS", "Greedy", "Beam"]

# Strategy Implementations

def greedy_search(G, budget=50):
    motifs = []
    nodes = sorted(G.degree, key=lambda x: x[1], reverse=True)

    for i in range(min(budget, len(nodes))):
        node, degree = nodes[i]
        score = degree / max(dict(G.degree()).values())
        motifs.append({"pattern": f"node_{node}", "score": score})

    return motifs


def beam_search(G, budget=50, beam_width=5):
    motifs = []
    nodes = list(G.nodes())
    random.shuffle(nodes)

    for node in nodes[:budget]:
        neighbors = list(G.neighbors(node))
        score = len(neighbors) / max(dict(G.degree()).values())
        motifs.append({"pattern": f"beam_{node}", "score": score})

    return motifs


def mcts_search(G, budget=50):
    motifs = []
    nodes = list(G.nodes())

    for _ in range(budget):
        node = random.choice(nodes)
        walk_length = random.randint(1, 5)
        current = node

        for _ in range(walk_length):
            neighbors = list(G.neighbors(current))
            if neighbors:
                current = random.choice(neighbors)

        score = G.degree(current) / max(dict(G.degree()).values())
        motifs.append({"pattern": f"mcts_{node}_{current}", "score": score})

    return motifs

# Experiment Loop

for dataset in datasets:
    pkl_path = f"datasets/pkl/{dataset}.pkl"

    if not os.path.exists(pkl_path):
        print(f"Warning: {pkl_path} not found, skipping.")
        continue

    with open(pkl_path, "rb") as f:
        G = pickle.load(f)

    print(f"\nLoaded {dataset}: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")

    for strategy in strategies:
        print(f"\nRunning {strategy} on {dataset}...")

        tracemalloc.start()
        start_time = time.time()

        if strategy == "Greedy":
            motifs = greedy_search(G, budget=100)

        elif strategy == "Beam":
            motifs = beam_search(G, budget=100, beam_width=5)

        elif strategy == "MCTS":
            motifs = mcts_search(G, budget=100)

        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        runtime = end_time - start_time
        memory_mb = peak / 1024 / 1024

        quality = sum(m["score"] for m in motifs) / len(motifs)
        diversity = len(set(m["pattern"] for m in motifs))

        out_file = f"results/{dataset}_{strategy}.pkl"

        with open(out_file, "wb") as f_out:
            pickle.dump({
                "motifs": motifs,
                "runtime": runtime,
                "memory_mb": memory_mb,
                "quality": quality,
                "diversity": diversity
            }, f_out)

        print(
            f"{strategy} done: "
            f"runtime={runtime:.4f}s, "
            f"memory={memory_mb:.4f}MB, "
            f"quality={quality:.4f}, "
            f"diversity={diversity}"
        )

print("\nAll experiments completed successfully.")