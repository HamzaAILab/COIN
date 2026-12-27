# COIN — COncept INterestingness

**Hamza AI Lab** · Mohamed Hamza Ibrahim

## Overview & Abstract

[Detecting Local Community Structures in Social Networks Using Concept Interestingness](https://arxiv.org/abs/1902.03109v1) by Mohamed-Hamza Ibrahim, Rokia Missaoui and Abir Messaoudi (2019) introduces COIN. This Python reconstruction detects local communities in undirected networks using formal concepts, stability and clique percolation.

**Abstract**

One key challenge in Social Network Analysis is to design an efficient and accurate community detection procedure as a means to discover intrinsic structures and extract relevant information. In this paper, we introduce a novel strategy called (COIN), which exploits COncept INterestingness measures to detect communities based on the concept lattice construction of the network. Thus, unlike off-the-shelf community detection algorithms, COIN leverages relevant conceptual characteristics inherited from Formal Concept Analysis to discover substantial local structures. On the first stage of COIN, we extract the formal concepts that capture all the cliques and bridges in the social network. On the second stage, we use the stability index to remove noisy bridges between communities and then percolate (merge) relevant adjacent cliques. Our experiments on several real-world social networks show that COIN can quickly detect communities more accurately than existing prominent algorithms such as Edge betweenness, Fast greedy modularity, and Infomap.

## Experimental Results & Key Figures

Figures 3–8 below come from the [original preprint](https://arxiv.org/pdf/1902.03109v1), pages 7 and 10–13. The benchmark scores are normalized mutual information (NMI) values from Table 3. Click a figure for the full resolution.

<table>
<thead>
<tr><th width="55%">Paper figure</th><th width="45%">Experiment and main finding</th></tr>
</thead>
<tbody>
<tr>
<td width="55%" align="center"><strong>Figure 3</strong><br><a href="docs/published-figure-3.png"><img src="docs/published-figure-3.png" alt="Worked example" width="450"></a></td>
<td width="45%" valign="top"><strong>Worked example</strong><br><br>The implementation matches all eight stability values and cuts edges (4, 5) and (6, 12). The four resulting groups match Figure 3.</td>
</tr>
<tr>
<td width="55%" align="center"><strong>Figure 4</strong><br><a href="docs/published-figure-4.png"><img src="docs/published-figure-4.png" alt="Elapsed time" width="450"></a></td>
<td width="45%" valign="top"><strong>Elapsed time</strong><br><br>The paper compares seven algorithms on four networks. The timings reflect the paper’s hardware and experimental protocol.</td>
</tr>
<tr>
<td width="55%" align="center"><strong>Figure 5</strong><br><a href="docs/published-figure-5.png"><img src="docs/published-figure-5.png" alt="Zachary’s Karate Club" width="450"></a></td>
<td width="45%" valign="top"><strong>Zachary’s Karate Club</strong><br><br>The paper reports two groups and NMI 0.837. This implementation finds five overlapping groups and leaves node 10 unassigned. Partition NMI is undefined for that output.</td>
</tr>
<tr>
<td width="55%" align="center"><strong>Figure 6</strong><br><a href="docs/published-figure-6.png"><img src="docs/published-figure-6.png" alt="Dolphins" width="450"></a></td>
<td width="45%" valign="top"><strong>Dolphins</strong><br><br>The paper reports two groups and NMI 1.000 on the 62-node network.</td>
</tr>
<tr>
<td width="55%" align="center"><strong>Figure 7</strong><br><a href="docs/published-figure-7.png"><img src="docs/published-figure-7.png" alt="American college football" width="450"></a></td>
<td width="45%" valign="top"><strong>American college football</strong><br><br>The paper reports 12 groups and NMI 0.978 on the 115-team network.</td>
</tr>
<tr>
<td width="55%" align="center"><strong>Figure 8</strong><br><a href="docs/published-figure-8.png"><img src="docs/published-figure-8.png" alt="Political books" width="450"></a></td>
<td width="45%" valign="top"><strong>Political books</strong><br><br>The paper reports three groups and NMI 0.885 on the 105-book network.</td>
</tr>
</tbody>
</table>

The [computed traces](reference_results/) cover Figure 3, the star example and Karate. The other three benchmarks and the runtime comparison have not been rerun. See the [reproducibility notes](docs/REPRODUCIBILITY.md) and [methodology blueprint](BLUEPRINT.md) for data provenance, stability estimation and merge order.

## Running the Dashboard

Open the downloaded [COIN.html](COIN.html) in a browser for offline exploration. To rebuild it, install [Python 3.10 or newer](https://www.python.org/downloads/) and clone the repository.

```bash
git clone https://github.com/HamzaAILab/COIN.git
cd COIN
```

**Windows (PowerShell)**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe coin.py
.\.venv\Scripts\python.exe dashboard.py
Start-Process .\COIN.html
```

**Linux or macOS**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest -v
.venv/bin/python coin.py
.venv/bin/python dashboard.py
```

Open COIN.html, choose a network, stability method and merge order, then select **Run**. The dashboard displays the corresponding precomputed result. Use **Export CSV** for concept scores or **Export JSON** for the full trace.

See [DASHBOARD.md](DASHBOARD.md) and the [Windows and VS Code guide](docs/COIN_VSCode_Guide.docx) for custom datasets and troubleshooting.

## Optional stability sampling

Exact stability is the default. To estimate stability for larger cliques using 4,096 Halton samples, run the following command with the project interpreter.

```bash
python coin.py data/karate.csv --samples 4096 --order largest --output karate.json
```

## How to Cite

Ibrahim, M.-H., Missaoui, R., & Messaoudi, A. (2019). Detecting local community structures in social networks using concept interestingness. *arXiv:1902.03109*. https://arxiv.org/abs/1902.03109v1

```bibtex
@article{ibrahim2019coin,
  author  = {Ibrahim, Mohamed-Hamza and Missaoui, Rokia and Messaoudi, Abir},
  title   = {Detecting Local Community Structures in Social Networks Using Concept Interestingness},
  journal = {arXiv preprint arXiv:1902.03109},
  year    = {2019},
  url     = {https://arxiv.org/abs/1902.03109v1}
}
```
