# COIN dashboard

## Quick start on Windows

Extract the repository ZIP, open the folder containing coin.py in VS Code and choose Terminal → New Terminal. Use Python 3.10 or newer. Use the environment directly in PowerShell. No third-party packages are required.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe coin.py --output example.json
.\.venv\Scripts\python.exe coin.py data/karate.csv --labels data/karate_labels.csv --output karate.json
.\.venv\Scripts\python.exe coin.py data/star.csv --samples 1024 --order largest
.\.venv\Scripts\python.exe dashboard.py
Start-Process ./COIN.html
```

You can also open COIN.html directly. Select a network, stability estimator and merge order, then click Run. The report reads embedded Python results offline. Export JSON saves the selected trace. For shared vertices the plot uses the first group for placement. The membership list shows every group.

## Your own network

Use UTF-8 CSV with columns source,target. Each row defines an undirected edge. A blank target declares a node. Duplicate edges collapse and loops do not affect neighborhoods. Optional labels use node,label with one row per node. Node IDs are strings. Use matching IDs in both files.

```powershell
.\.venv\Scripts\python.exe coin.py mygraph.csv --labels labels.csv --output trace.json
.\.venv\Scripts\python.exe dashboard.py mygraph.csv --labels labels.csv --output myreport.html
```

Omit --labels labels.csv if no ground truth exists. Reports embed graph data, so check the data before sharing. The reference_results folder contains traces from the three supplied networks.
