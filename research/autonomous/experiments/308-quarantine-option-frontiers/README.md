# A boundary can be enough; closing good interior edges does not buy safety

Once the source's physically reachable component excludes the stale mark, its boundary edges already explain all the isolation. Reopening any closed internal edges cannot reconnect stale state but can shorten useful paths. The two exact methods therefore give identical nondominated timely option sets and minimum shutter counts: exhaustive arbitrary closures and closing only the actual boundary of a safe source component. Their *dominated* options can differ; the first diagnostic caught an intentionally impaired over-closed triangle.

Across 3,026 labeled connected graph/stale-site cases on four or five vertices, safe reuse is much weaker than serving all compatible goals. With two shutters and four allowed steps on five vertices, 2,464 cases admit some safe configuration, but only 1,520 can reach every nonstale goal. A shared physical cut can defeat any closure-only plan; supplying a new physical bridge changes that reachability. A different identity preserves semantic accessibility but cannot remove a real obstruction.

We found no strict incompatibility between the union of individually accessible options and one static configuration in this small bounded grid. That is a scoped negative, not a proof for larger graphs, parallel pathways, multiple obsolete sites, or tighter costs. A shortest path witness does not imply a goal-blind walk discovers it. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Losslessly compressed raw graph results; standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `c5cc83239e143e0586d33b2024b5a1aeaedde6499a0541391e34af348d822120`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
