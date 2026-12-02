# The Price of Stale State: When Does Network Awareness Pay in LLM Inference Serving?

Official code, simulation artifacts, verification gates, and exported measurement outputs for the manuscript:

> **The Price of Stale State: When Does Network Awareness Pay in LLM Inference Serving?**  
> Weiguo Hao$^{1,\dagger,*}$, Haocheng Zhao$^{2,\dagger,*}$  
> $^{1}$Henan University, Kaifeng 475001, Henan, China  
> $^{2}$Huazhong University of Science and Technology, Wuhan 430074, Hubei, China  
> ($^{\dagger}$Co-first authors; $^{*}$Co-corresponding authors)

---

## Repository Structure

```text
.
├── sim/
│   ├── src/                 # SimPy discrete-event simulator, two-channel staleness,
│   │                        # FIFO link queues, OU volatile links, and all routing policies
│   │                        # (Random, LeastQueue, LeastLoad, NetworkAware, NetworkAware2,
│   │                        #  P2C, P2CNet, CongestionOnly, Bottleneck, AdaptChannel, ECT)
│   ├── experiments/         # Matrix runners (run_matrix.py) for all experimental modes
│   ├── analysis/            # Aggregation (analyze.py), gate checks (verify_gates.py),
│   │                        # paper number exporter (export_paper_numbers.py), and figure scripts
│   ├── configs/             # Frozen baseline configuration (baseline.yaml)
│   ├── k8s_test/            # Single-node k3s container testbed & real-cloud B2/C scripts/reports
│   ├── results/             # Exported CSV/JSON summaries, paired tests, manifests,
│   │                        # gate verification records (11/11 pass across all 3 sources),
│   │                        # and paper_numbers.txt
│   └── requirements.txt     # Python dependencies
└── README.md
```

---

## Environment Setup

Tested on **Python 3.12** (Windows 11 / Linux / WSL2):

```bash
cd sim
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt scipy
```

---

## Public Workload Traces

The two public real-world traces are excluded from git due to file size (660 MB and 49 MB). To re-run trace-driven simulations from scratch, download them into `sim/data/raw/`:

1. **Azure LLM Inference Trace 2024 (code subset, 1 week)**:  
   Source: <https://github.com/Azure/AzurePublicDataset>  
   Save as: `sim/data/raw/azure_code_1week.csv`
2. **BurstGPT (conversational workload)**:  
   Source: <https://github.com/HPMLL/BurstGPT>  
   Save as: `sim/data/raw/burstgpt_1.csv`

All pre-computed simulation summaries, paired statistical tests, verification gate records, and real-cluster/cloud measurement logs are already included under `sim/results/` so that every table and figure can be regenerated without re-running the full simulation suite.

---

## Quick Reproduction

Run from inside `sim/`:

```bash
# 1. Verify all 4 automated gates (11/11 checks) on exported v2 matrices
python analysis/verify_gates.py --batch synthetic_v2
python analysis/verify_gates.py --batch azure_v2
python analysis/verify_gates.py --batch burstgpt_v2

# 2. Regenerate analysis tables and reports from raw matrix CSVs
python analysis/analyze.py --matrix-dir results/matrix_v2 \
    --table-dir results/analysis_v2 --fig-dir figures_v2

# 3. Export the single-source-of-truth numbers referenced by the manuscript
python analysis/export_paper_numbers.py

# 4. Run a fast synthetic smoke test of the simulator
python run_min.py
```

### Main Simulation Modes (`experiments/run_matrix.py`)

```bash
# Main benefit-boundary matrix (v2 link-queue model)
python experiments/run_matrix.py --mode main --source synthetic --net-set v2 --out results/matrix_v2

# Two-channel joint staleness sweep (queue age x link age)
python experiments/run_matrix.py --mode staleness2d --source synthetic --net-set v2 --out results/matrix_v2

# Compute-bandwidth rank alignment sweep (anti / rot1 / aligned)
python experiments/run_matrix.py --mode align --source synthetic --net-set v2 --out results/matrix_v2

# Discounting rules & P2CNet / baseline comparisons
python experiments/run_matrix.py --mode method_ch --source synthetic --net-set v2 --out results/matrix_v2
python experiments/run_matrix.py --mode baselines --source synthetic --net-set v2 --out results/matrix_v2
```

---

## Reproducibility & Integrity Guarantees

- **Gate 1 (Multi-resource feasibility)**: Every cell's arrival rate is calibrated to target $\rho \in [0.30, 0.90]$ over the per-worker multi-resource feasible region $\sum_i \min(\text{compute}_i, \text{bandwidth}_i)$.
- **Gate 2 (Strict ablation subset)**: Setting network weight $w_{\text{net}} = 0$ is verified bit-identical (`np.array_equal`) to `LeastLoad` on every request.
- **Gate 3 (Determinism & conservation)**: Fixed-seed reruns produce bit-identical `(node_id, finish)` arrays; single-request finish time satisfies `finish == arrival + net_in + service + net_out` within $< 10^{-9}$ s.
- **Gate 4 (Append-only provenance)**: Every experimental run writes an immutable JSON manifest recording seed, config hash, runtime, and parameters.

---

## Citation

If you use this simulator or artifact in your work, please cite our manuscript:

```bibtex
@article{hao2026stalestate,
  title   = {The Price of Stale State: When Does Network Awareness Pay in LLM Inference Serving?},
  author  = {Hao, Weiguo and Zhao, Haocheng},
  journal = {Computer Networks (under review)},
  year    = {2026},
  url     = {https://github.com/qingtuanX/netkv-network-aware-scheduling}
}
```
