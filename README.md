# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zqzqzq68/mvc-kernel-fresh-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zqzqzq68/mvc-kernel-fresh-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for a batch of undirected graphs (N <= 40),
read from stdin, one integer per line on stdout.

Method: bitmask branch-and-reduce. Isolated vertices are stripped, leaves
force their neighbour into the cover, connected components are solved
separately, bipartite components are finished exactly with Koenig's theorem
(maximum matching), and the remaining core is branched on a maximum-degree
vertex (take it, or take all its neighbours) with a greedy matching lower
bound and a greedy cover upper bound.

Run: `python3 main.py < sample.txt`
