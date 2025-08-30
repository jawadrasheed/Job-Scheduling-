# Minimal Scheduler

A minimal implementation of a distributed scheduling framework using EDF (Earliest Deadline First) in a cloud-edge environment.

## 📦 Setup

```bash
pip install -r requirements.txt
```

## 🚀 Run the Master

```bash
python master.py
```

## 🛠️ Run a Worker

In a separate terminal:

```bash
python worker.py 127.0.0.1 2500 mykey 2
```

## 🧠 Algorithms

Currently supported:
- EDF (Earliest Deadline First)

Extendable to:
- ZeroLexity
- UnfairSemiGreedy

