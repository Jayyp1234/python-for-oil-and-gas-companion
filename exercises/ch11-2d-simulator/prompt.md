## Exercise 11.10: Build a 2D Simulator
Extend the 1D simulator to 2D by adding a second spatial dimension. Use a 20×20 grid. Place an injector in one corner and a producer in the opposite corner. Visualize the pressure field as a 2D contour map at several time steps. This is a significant coding challenge, so take it step by step.

---

Time to put the whole chapter together. Every exercise so far has lived on a
single line of cells; a real waterflood is areal. On OML 58 the team is
screening a **quarter-five-spot** pilot: one water injector in a corner of a
square sand, one producer in the diagonally opposite corner, and wants to see
the steady-state pressure field before committing to a pattern. You will build
the minimal 2D solver that produces it.

The physics is the same single-phase, slightly-compressible Darcy flow you
already know, just on a 2D grid with a **5-point stencil**: every interior cell
connects to its four neighbours (left, right, up, down). We solve **one implicit
(steady-state) step** (no time-marching) so the linear system

$$A\,\mathbf{p} = \mathbf{b}$$

is assembled once with `scipy.sparse` and solved once with `spsolve`. The
transmissibility and Peaceman well-index helpers are **embedded**; use them, do
not re-derive them.

The grid is `nx` by `ny` square cells, indexed so that cell `(i, j)` (column `i`
along x, row `j` along y) maps to the flat unknown `idx(i, j) = j * nx + i`. The
injector sits at cell `(0, 0)` held at a **high BHP** `p_inj_psi`; the producer
sits at the opposite corner `(nx-1, ny-1)` held at a **low BHP** `p_prod_psi`.
Both are **BHP-controlled** wells, so each adds a Peaceman well index `wi` to its
own diagonal and `wi * p_bhp` to the right-hand side.

Your task: write **`solve_2d(nx, ny, ...)`** (signature in the starter):

1. Build the `N x N` system with `N = nx * ny`, using a sparse builder
   (`scipy.sparse.lil_matrix` is easiest to assemble; convert to CSR/CSC before
   solving). Loop over every cell `(i, j)`:
   - For each in-grid neighbour, compute the transmissibility with the embedded
     `tx(a, b)` (x-direction) or `ty(a, b)` (y-direction) helper, put `-t` in the
     off-diagonal `A[p, neighbour]`, and **add `t` to the cell's diagonal**.
   - With **no source term and no accumulation**, an interior cell's row sums to
     zero. The diagonal is just the sum of its neighbour transmissibilities.
2. Add the two BHP wells. For a BHP well at cell `c`: `A[c, c] += wi(c)` and
   `b[c] += wi(c) * p_bhp`, exactly like the 1D Peaceman well you have seen.
3. Solve `A p = b` with `spsolve` and **`return p.reshape(ny, nx)`**, a 2D
   array indexed `[j, i]` (row = y, column = x).

> **Think about it:** with the injector pinned high and the producer pinned low,
> pressure must be **highest at `(0,0)` and lowest at `(nx-1, ny-1)`**. Because
> the grid is square and homogeneous, the quarter-five-spot is **symmetric across
> the main diagonal**: swapping x and y maps the injector onto itself and the
> producer onto itself, so `P[i, j] == P[j, i]`. If your field is not symmetric,
> your x- and y-transmissibilities (or your `idx`) are inconsistent. A correct
> steady field has **no NaNs** and varies smoothly from corner to corner.
