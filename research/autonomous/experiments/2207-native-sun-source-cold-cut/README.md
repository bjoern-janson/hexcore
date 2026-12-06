# 2207 · Cold-start diagnosis with one unread register

A fixed index-3 clear and one rolling four-coordinate register suffice to identify the actual unit in at most three physical products from a cold start, without supplying the old transcript or any new read line. The proof holds over any field and the frozen evaluator independently verified 2,620 models over F2, F3, F5 and F7 (5,656 literal products). A clear is actually used only on one branch. F3 and F5 require three products in the worst case within the declared policy family, as confirmed by exhaustive two-product search; F2 permits two without any clear. The conventional extra real read line on index 0 permits all F3/F5 models in two products. It is not a two-product saving with identical physical observation rights.

Let the true t⁵ be (-u,-x,-y,-f): a first product reveals x,y but neither u nor f. From there:

| Condition | Actual rolling operation | Diagnosis from visible coordinates |
| --- | --- | --- |
| y ≠ 0 | Multiply by t | Visible (-u + xf, -x + yf) gives f then u. |
| x = y = 0 | Multiply by t, then t again | First visible coordinate returns -u then uf. |
| y = 0, x ≠ 0 | Clear index 3, multiply by t, then multiply by known literal t³ | The first of those outputs gives -u; the second gives 2ux − x²f. |

All divisions are by nonzero field elements on the indicated branches. No reported measurement reads the clear's erased coordinate; the literal verifier may do so to independently implement the reference subtraction. The short-policy search included any first known product with exponents 5–8, and a second independent known product or a genuine one-register product by known t through t⁴, optionally after a fixed mask. Starting with exponents at most 4, or first clearing a known basis operand, cannot add a diagnostic observation; zero also cannot. Final clears do not change visible lines. Unchanged feedback, the other single hidden clear and ordinary clearing of both hidden coordinates also fail to permit two products in F3/F5. This is a finite cost comparison to the declared actions, not a lower bound for arbitrary arithmetic or sensor models.
