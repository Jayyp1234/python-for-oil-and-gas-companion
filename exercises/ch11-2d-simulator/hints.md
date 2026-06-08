# Hints

## Hint 1

A 2D solve is the 1D solve with one more direction. Each cell `(i, j)` has up to
four neighbours; for every neighbour that exists you put one `-t` off-diagonal
entry and add the same `t` onto that cell's diagonal. The diagonal of an interior
cell is therefore just the **sum of its four neighbour transmissibilities**:
there is no source or accumulation term in this steady solve. Use `tx(...)` for
the two x-neighbours and `ty(...)` for the two y-neighbours; the helpers already
know the right face area and spacing.

## Hint 2

Flatten with `idx(i, j) = j * nx + i`. Inside the double loop, guard each
neighbour by the boundary so you never index off the grid:
```python
p = idx(i, j)
diag = 0.0
if i > 0:      t = tx(p, idx(i-1, j)); A[p, idx(i-1, j)] = -t; diag += t
if i < nx - 1: t = tx(p, idx(i+1, j)); A[p, idx(i+1, j)] = -t; diag += t
if j > 0:      t = ty(p, idx(i, j-1)); A[p, idx(i, j-1)] = -t; diag += t
if j < ny - 1: t = ty(p, idx(i, j+1)); A[p, idx(i, j+1)] = -t; diag += t
A[p, p] = diag
```
Without wells this matrix is singular (its rows all sum to zero); the two BHP
wells are what pin the solution.

## Hint 3

Add the BHP wells exactly like the 1D Peaceman well, then solve once:
```python
inj  = idx(0, 0)
prod = idx(nx - 1, ny - 1)
wi_i = wi(inj);  A[inj, inj]   += wi_i; b[inj]  += wi_i * p_inj_psi
wi_p = wi(prod); A[prod, prod] += wi_p; b[prod] += wi_p * p_prod_psi
p = spsolve(csr_matrix(A), b)
return p.reshape(ny, nx)
```
Sanity check: `P.max()` should sit at `[0, 0]` (injector) and `P.min()` at
`[-1, -1]` (producer), and because the grid is square and homogeneous the field
must satisfy `P[i, j] == P[j, i]`. If it does not, you have mixed up `tx`/`ty`
or your `idx`.
