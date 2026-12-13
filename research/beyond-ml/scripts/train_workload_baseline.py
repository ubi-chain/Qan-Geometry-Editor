#!/usr/bin/env python3
"""Train a small PyTorch MLP on Beyond VR synthetic task telemetry.

All labels are simulator-generated. Metrics do not indicate real human workload.
"""
import argparse
import csv
import json
import random
from pathlib import Path

import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

FEATURES = ["action_count", "pause_seconds", "error_count", "task_switches", "completion_ratio"]


def load_csv(path):
    xs, ys = [], []
    with Path(path).open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            xs.append([float(row[k]) for k in FEATURES])
            ys.append(int(row["label"]))
    if len(xs) < 30:
        raise ValueError("Need at least 30 rows")
    return torch.tensor(xs, dtype=torch.float32), torch.tensor(ys, dtype=torch.long)


class MLP(nn.Module):
    def __init__(self, n_features):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_features, 32), nn.ReLU(),
            nn.Linear(32, 16), nn.ReLU(),
            nn.Linear(16, 3)
        )

    def forward(self, x):
        return self.net(x)


def macro_f1(y_true, y_pred, classes=3):
    scores = []
    for c in range(classes):
        tp = ((y_true == c) & (y_pred == c)).sum().item()
        fp = ((y_true != c) & (y_pred == c)).sum().item()
        fn = ((y_true == c) & (y_pred != c)).sum().item()
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        scores.append(2 * precision * recall / (precision + recall) if precision + recall else 0.0)
    return sum(scores) / classes


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--csv", default="data/synthetic_tasks.csv")
    p.add_argument("--epochs", type=int, default=20)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--output-dir", default="artifacts")
    args = p.parse_args()
    random.seed(args.seed)
    torch.manual_seed(args.seed)

    x, y = load_csv(args.csv)
    # Normalize using training partition only.
    perm = torch.randperm(len(y))
    split = int(len(y) * 0.8)
    train_idx, val_idx = perm[:split], perm[split:]
    mean, std = x[train_idx].mean(0), x[train_idx].std(0).clamp_min(1e-6)
    x = (x - mean) / std

    train_ds = TensorDataset(x[train_idx], y[train_idx])
    loader = DataLoader(train_ds, batch_size=64, shuffle=True)
    model = MLP(x.shape[1])
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    loss_fn = nn.CrossEntropyLoss()
    model.train()
    for _ in range(args.epochs):
        for bx, by in loader:
            optimizer.zero_grad()
            loss = loss_fn(model(bx), by)
            loss.backward()
            optimizer.step()

    model.eval()
    with torch.no_grad():
        pred = model(x[val_idx]).argmax(1)
    yv = y[val_idx]
    accuracy = (pred == yv).float().mean().item()
    f1 = macro_f1(yv, pred)
    majority = torch.bincount(y[train_idx], minlength=3).argmax()
    majority_acc = (yv == majority).float().mean().item()

    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    torch.save({"model_state_dict": model.state_dict(), "mean": mean, "std": std,
                "features": FEATURES, "labels": ["simulated_low", "simulated_medium", "simulated_high"],
                "seed": args.seed}, out / "beyond_synthetic_mlp.pt")
    metrics = {"data": "synthetic_only", "validation_rows": len(val_idx),
               "accuracy": accuracy, "macro_f1": f1,
               "majority_baseline_accuracy": majority_acc,
               "interpretation": "Agreement with synthetic simulator labels only; not a human or clinical measure."}
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
