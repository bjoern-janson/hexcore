# 1835 · Formula notation correction

The rendered README lost some mathematical notation during packaging. The original executable bounds and numeric results are unchanged. In renderer-independent notation:

- No-transfer exact total: `C + 2*f + (L[0]+1)*d[0] + (L[1]+1)*d[1]`.
- Shared necessary total: `C + 2*f + d[0] + d[1] + sum(max(d[j] for j with L[j] >= a) for a=1,...,max(L))`.

Here `C` counts installed material. The condition in the maximum is “lag at least age,” not equality. The independent per-source delay-line checker evaluates the lower bound against all possible histories, not just against one steady demand.
