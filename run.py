# run_experiments.py
import pickle
import os
import time
import tracemalloc
# Import your SPMiner module
# from spminer import SPMiner  # uncomment when using real SPMiner

os.makedirs("results", exist_ok=True)

datasets = ["facebook", "amazon"]
strategies = ["MCTS", "Greedy", "Beam"]

for dataset in datasets:
    pkl_path = f"datasets/pkl/{dataset}.pkl"
    with open(pkl_path, "rb") as f:
        G = pickle.load(f)

    for strategy in strategies:
        print(f"Running {strategy} on {dataset}...")

        tracemalloc.start()
        start_time = time.time()

        # Replace this with your actual SPMiner call
        # motifs = SPMiner.mine(G, strategy=strategy, constraints=YOUR_CONSTRAINTS)
        motifs = f"Simulated output for {strategy} on {dataset}"  # Placeholder

        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        runtime = end_time - start_time
        memory_mb = peak / 1024 / 1024

        # Save results
        out_file = f"results/{dataset}_{strategy}.pkl"
        with open(out_file, "wb") as f_out:
            pickle.dump({
                "motifs": motifs,
                "runtime": runtime,
                "memory_mb": memory_mb
            }, f_out)

        print(f"{strategy} done: runtime={runtime:.2f}s, memory={memory_mb:.2f} MB")