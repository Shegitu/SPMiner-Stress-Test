import pickle
import os
import time
import tracemalloc
# from spminer import SPMiner  # Uncomment for real mining

os.makedirs("results", exist_ok=True)
os.makedirs("datasets/pkl", exist_ok=True)

datasets = ["facebook", "amazon"]
strategies = ["MCTS", "Greedy", "Beam"]

for dataset in datasets:
    pkl_path = f"datasets/pkl/{dataset}.pkl"
    if not os.path.exists(pkl_path):
        print(f"Warning: {pkl_path} not found, skipping dataset.")
        continue

    with open(pkl_path, "rb") as f:
        G = pickle.load(f)

    for strategy in strategies:
        print(f"\nRunning {strategy} on {dataset}...")

        tracemalloc.start()
        start_time = time.time()

        # ------------------------------
        # Simulated motif mining
        motifs = [{"pattern": f"{strategy}_pattern_{i}", "score": i*0.1} for i in range(1, 11)]
        # Replace above with actual SPMiner call when ready
        # ------------------------------

        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        runtime = end_time - start_time
        memory_mb = peak / 1024 / 1024
        quality = sum(m['score'] for m in motifs) / len(motifs)
        diversity = len(set(m['pattern'] for m in motifs))

        # Save results pickle
        out_file = f"results/{dataset}_{strategy}.pkl"
        with open(out_file, "wb") as f_out:
            pickle.dump({
                "motifs": motifs,
                "runtime": runtime,
                "memory_mb": memory_mb,
                "quality": quality,
                "diversity": diversity
            }, f_out)

        print(f"{strategy} done: runtime={runtime:.4f}s, memory={memory_mb:.4f}MB, quality={quality:.2f}, diversity={diversity}")