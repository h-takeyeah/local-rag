# Local RAG
This is a hobby project that tries RAG without online retrievers or vector stores. 
This project is based on the May 2025 issue of *Software Design*([repo](https://github.com/satodayo/sd-rag-evaluation)).

## Preparation and usage
Create a directory named `rag_source_docs` and save [syugyo-kisoku.pdf](https://github.com/satodayo/sd-rag-evaluation/blob/7515e1b0524ba28d3c9bbeb32b10a496a4dcbcc2/rag_source_docs/syugyo-kisoku.pdf) there.

Run `python indexer.py` to build the index. 
Run `python generator.py --input <question>` to generate an answer. 
For example: `採用された者の試用期間は何ヶ月ですか？`.

Ollama must be installed and running. This project was tested with Ollama version 0.11.8.

Running `indexer.py` will take approximately 90 seconds to build the index, and memory usage will be around 3GB.

## Example
```plain
time python generator.py --input "採用された者の試用期間は何ヶ月ですか？"
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
--- 質問 --
採用された者の試用期間は何ヶ月ですか？
--- 回答 ---
3ヶ月です。
--- bye ---

real    1m56.977s
user    2m20.136s
sys     0m10.227s
```

The program exited about 20 seconds after `invoke()` was called.

```plain
$ time python generator.py --input "通勤手当は月にいくらまで支給されますか？また、その規定は第何条に記載されていますか？"
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
--- 質問 --
通勤手当は月にいくらまで支給されますか？また、その規定は第何条に記載されていますか？
--- 回答 ---
通勤手当は、月額1024円までの範囲内において、通勤に要する実費に相当する額を支給します。

その規定は第34条に記載されています。
--- bye ---

real    2m17.173s
user    2m17.760s
sys     0m10.521s
```
