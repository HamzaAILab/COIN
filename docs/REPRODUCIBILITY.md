# Reproducing COIN

Independent Python reconstruction of Algorithm 1 in M.-H. Ibrahim, R. Missaoui and A. Messaoudi, [Detecting local community structures in social networks using concept interestingness](https://arxiv.org/abs/1902.03109v1), 2019. This release implements the detector and focused replication tests. It does not include the original authors’ code or a full replication of Section 4.


## Validation

| Case | Observed result |
|---|---|
| Figure 3, Table 1 | All eight scores match. Cut (4,5) and (6,12). Final groups are 1–4, 5–7, 8–12 and 13–15. |
| Section 3.3 star | All three edges score 0.5 and merge into one group. |
| Karate | Five groups. Shared nodes 1, 9, 32, 33 and 34. Node 10 is uncovered. |
| Exhaustive five-node check | All 1,024 undirected simple graphs agree with direct FCA derivation for identical concepts and exact stability. |

Table 3 reports two Karate communities and NMI 0.837. Both incident edges of node 10, (3,10) and (10,34), satisfy the cut rule, although each lies on the cycle 3–10–34–33–3. Thus the stability condition alone does not establish that an edge is a graph-theoretic bridge. Once both edges are removed, merging remaining concepts cannot recover node 10. Reproducing the reported partition requires clarification of the original data or processing rules. Football, Dolphins, PolBooks and the comparative baselines were not run.

## Data and references

- Figure 3 and the star are reconstructed from the supplied preprint. Karate uses the union of positive entries of the [NetworkX Zachary matrix and club assignments](https://networkx.org/documentation/stable/_modules/networkx/generators/social.html#karate_club_graph), unweighted with IDs shifted by one. The union preserves edge 23–34 despite asymmetric entries. W. W. Zachary (1977), An Information Flow Model for Conflict and Fission in Small Groups, Journal of Anthropological Research 33, 452–473.
- C. Bron and J. Kerbosch (1973), Algorithm 457: Finding all cliques of an undirected graph, Communications of the ACM 16, 575–577.
- J. H. Halton (1960), On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals, Numerische Mathematik 2, 84–90.
