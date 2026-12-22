## Step 179: Determinant of a 2x2 Matrix & Invertibility

### Formula
$$\det(A) = |A| = ad - bc$$

### Symbols
- $A$: A square matrix $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ representing a linear transformation.
- $a, d$: Elements along the main diagonal.
- $b, c$: Elements along the anti-diagonal.
- $\det(A)$: The scalar factor by which the transformation scales area (signed: positive preserves orientation, negative flips it, zero collapses area to a line or point, making $A$ singular/non-invertible).

### Worked Example
$$A = \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix}$$

$$\det(A) = (3)(4) - (2)(1) = 12 - 2 = 10$$

Since $\det(A) = 10 \neq 0$, the matrix scales area by a factor of 10, preserves orientation, and is invertible.

## Step 180: Eigenvalue Equation & Principal Direction

### Formula
$$A v = \lambda v$$

### Symbols
- $A$: Square matrix (transformation or covariance matrix).
- $v$: Non-zero eigenvector (direction whose orientation remains unchanged under transformation).
- $\lambda$: Eigenvalue (scalar scale factor stretching or shrinking $v$).

### Worked Example
For $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and $v = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$:
$$A v = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} = 3 \begin{bmatrix} 1 \\ 1 \end{bmatrix}$$
Here, $\lambda = 3$ is the dominant eigenvalue and $v = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ is its corresponding eigenvector.

## Step 181: PCA Foundations

### Formulas
1. $X_c = X - \mathbf{1}\boldsymbol{\mu}^T$
2. $C = \frac{1}{n-1}X_c^T X_c$
3. $r_i = \frac{\lambda_i}{\sum \lambda}$

### Symbols
* $X$: Data matrix ($n \times d$)
* $n, d$: Sample count, feature count
* $\boldsymbol{\mu}$: Column means ($d \times 1$)
* $X_c$: Centred matrix ($n \times d$)
* $C$: Sample covariance ($d \times d$)
* $\lambda_i$: Eigenvalue $i$ (sorted descending)
* $r_i$: Explained variance ratio

### Worked Example ($X = [[1, 3], [3, 1], [5, 7], [7, 5]]$)
1. $\boldsymbol{\mu} = [4, 4]$
2. $X_c = [[-3, -1], [-1, -3], [1, 3], [3, 1]]$
3. $C = \frac{1}{3}\begin{bmatrix} 20 & 12 \\ 12 & 20 \end{bmatrix}$
4. $\lambda = [32/3, 8/3] \approx [10.67, 2.67]$
5. $r = [0.80, 0.20]$

## Step 182: PCA Projection & Loadings

### Formulas
* $X_c = X - \boldsymbol{\mu}$
* $Z = X_c W$
* Loadings in manual $W$: columns of $W$ ($d \times k$).
* Loadings in sklearn: rows of `pca.components_`, so $W = \text{pca.components\_}[:k].T$.
* Sklearn projection: $Z = (X - \text{pca.mean\_}) @ \text{pca.components\_}[:k].T$

### Symbols
* $X$: Raw input data $(n \times d)$
* $\boldsymbol{\mu}$: Feature mean vector $(d,)$
* $X_c$: Mean-centered data $(n \times d)$
* $W$: Weight/loading matrix $(d \times k)$
* $Z$: Projected score matrix $(n \times k)$
* `pca.components_`: Principal axes as rows $(k \times d)$
* $k$: Number of retained components

### Example (Tailor Size Axis)
* Point: $[42, 34]$, Mean: $\boldsymbol{\mu} = [40, 32]$
* $X_c = [42 - 40, 34 - 32] = [2, 2]$
* Weight $\mathbf{w} = [0.7071, 0.7071]^T$
* Score $z = 2(0.7071) + 2(0.7071) = \mathbf{2.8284}$

## Step 183: SVD Decomposition & Truncated SVD

### Formulas

* $A = U \Sigma V^T$
* Rank-$k$ reconstruction: $A_k = U_{:, :k} \, \Sigma_{:k, :k} \, V_{:k, :}^T = \sum_{i=1}^k \sigma_i \mathbf{u}_i \mathbf{v}_i^T$
* Reconstruction error (Frobenius): $\Vert{}A - A_k\Vert{}_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_{\min(m, n)}^2}$
* Share kept: $\frac{\sum_{i=1}^k \sigma_i^2}{\sum_{i=1}^{\min(m, n)} \sigma_i^2} \times 100\%$

### Symbols

* $A$: Input matrix $(m \times n)$
* $U$: Left singular vectors / output directions $(m \times m)$
* $\Sigma$: Diagonal rectangular matrix of singular values $(m \times n)$
* $V^T$: Right singular vectors / input directions $(n \times n)$
* $\sigma_i$: $i$-th singular value ($\sqrt{\lambda_i(A^T A)}$), non-negative and sorted descending
* $k$: Number of top singular values retained
* $A_k$: Best rank-$k$ approximation of $A$ (Eckart–Young theorem)

### Example ($2 \times 2$ Matrix)

* Matrix: $A = \begin{bmatrix} 0 & 3 \\ 0 & 0 \end{bmatrix}$
* $A^T A = \begin{bmatrix} 0 & 0 \\ 0 & 9 \end{bmatrix} \implies \sigma_1 = 3, \; \sigma_2 = 0$
* Vectors: $\mathbf{v}_1 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad \mathbf{u}_1 = \frac{A \mathbf{v}_1}{\sigma_1} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$
* Rank-1 approximation ($k = 1$):

$$A_1 = 3 \begin{bmatrix} 1 \\ 0 \end{bmatrix} \begin{bmatrix} 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & 3 \\ 0 & 0 \end{bmatrix} = A$$


* Share kept: $\mathbf{100\%}$, Error: $\mathbf{0}$

## Step 184: Linear Systems, Normal Equations & Condition Number

### Formulas

* Exact system: `A x = b`  (solution: `x = A^-1 b` when `A` is square and invertible)
* Normal equation (Least Squares): `A^T A x = A^T b`
* Condition number: `cond(A) = sigma_max / sigma_min`

---

### Symbols

* `A`: Coefficient matrix of shape `(m, n)` representing equations and feature weights
* `x`: Unknown vector of shape `(n,)` to solve for
* `b`: Target constants or observed totals vector of shape `(m,)`
* `A^T`: Transpose of matrix `A`, shape `(n, m)`
* `A^T A`: Normal equation matrix, always square `(n, n)`
* `sigma_max`: Largest singular value of `A` (maximum stretch)
* `sigma_min`: Smallest singular value of `A` (minimum stretch)
* `cond(A)`: Ratio measuring sensitivity/error magnification of the system

---

### Hand-Worked Example

System:

1. `x + y = 5`
2. `x + 2y = 8`

Matrix form `A x = b`:
`A = [[1, 1], [1, 2]]`, `b = [5, 8]`

1. **Determinant of `A`:**
`det(A) = (1)(2) - (1)(1) = 2 - 1 = 1`
2. **Inverse `A^-1`:**
`A^-1 = (1 / 1) * [[2, -1], [-1, 1]] = [[2, -1], [-1, 1]]`
3. **Solve for `x`:**
`x = A^-1 b = [[2, -1], [-1, 1]] @ [5, 8]`
`x_1 = 2(5) - 1(8) = 10 - 8 = 2`
`x_2 = -1(5) + 1(8) = -5 + 8 = 3`

**Solution:**
`x = 2`, `y = 3`

**Verification:**
`2 + 3 = 5` and `2 + 2(3) = 8`

## Step 185: Derivatives from First Principles & the Power Rule

### Formulas & Definitions

1. **Derivative (Limit Definition):**
   `f'(x) = limit as h -> 0 of (f(x + h) - f(x)) / h`
   * `f(x + h) - f(x)`: The change in output value (vertical rise).
   * `h`: The tiny step size along the input axis (horizontal run).
   * `(f(x + h) - f(x)) / h`: Average rate of change across the small gap `h`.
   * `limit as h -> 0`: Shrinks the gap to zero, turning the secant slope into the exact instantaneous slope at point `x`.

2. **The Power Rule:**
   `d/dx (x^n) = n * x^(n - 1)`
   * Bring the current exponent `n` to the front as a multiplier, then decrease the power by 1.

3. **Constant Rule:**
   `d/dx (c) = 0`
   * A flat constant has zero change, so its slope is always 0.

---

### Hand-Worked Example

Function: `f(x) = 2x^2 + 5x` evaluated at `x = 3`

1. **Using the Limit Definition:**
   * `f(3) = 2(3)^2 + 5(3) = 2(9) + 15 = 33`
   * `f(3 + h) = 2(3 + h)^2 + 5(3 + h)`
     `= 2(9 + 6h + h^2) + 15 + 5h`
     `= 18 + 12h + 2h^2 + 15 + 5h`
     `= 33 + 17h + 2h^2`
   * `f(3 + h) - f(3) = (33 + 17h + 2h^2) - 33 = 17h + 2h^2`
   * Divide by `h`:
     `(17h + 2h^2) / h = 17 + 2h`
   * Take `limit as h -> 0`:
     `17 + 2(0) = 17`

2. **Verification via Power Rule:**
   * `f'(x) = 2 * (2x^(2-1)) + 5 * (1x^(1-1))`
   * `f'(x) = 4x + 5`
   * At `x = 3`: `4(3) + 5 = 12 + 5 = 17`

   ## Step 186: Product Rule, Quotient Rule & Chain Rule

### Formulas

1. **Product Rule:**
   `(f * g)' = f' * g + f * g'`
   * **When to use:** Use when two separate variable expressions are multiplied together.

2. **Quotient Rule:**
   `(f / g)' = (f' * g - f * g') / g^2`
   * **When to use:** Use when one variable expression is divided by another (fraction form).

3. **Chain Rule:**
   `[f(g(x))]' = f'(g(x)) * g'(x)`  (outer' * inner')
   * **When to use:** Use when an expression is nested inside another function (composite function, like an expression raised to a power).

---

### Hand-Worked Example (Chain Rule)

Function: `y = (3x + 2)^3` evaluated at `x = 1`

1. **Break into outer and inner:**
   * Outer function: `f(u) = u^3` where `u = 3x + 2`
   * Inner function: `u(x) = 3x + 2`

2. **Differentiate each piece:**
   * Derivative of outer with respect to `u`: `f'(u) = 3 * u^2 = 3 * (3x + 2)^2`
   * Derivative of inner with respect to `x`: `u'(x) = 3`

3. **Multiply outer' by inner':**
   * `y' = f'(u) * u'(x)`
   * `y' = 3 * (3x + 2)^2 * 3 = 9 * (3x + 2)^2`

4. **Evaluate at `x = 1`:**
   * `y'(1) = 9 * (3(1) + 2)^2`
   * `y'(1) = 9 * (5)^2 = 9 * 25 = 225`

## Step 187: Partial Derivatives and Gradients

### Partial Derivative
- ∂f/∂x measures how fast the output f changes when only x moves.
- All other variables (like y and z) are treated as plain constant numbers.

### Gradient (∇f)
- ∇f = [∂f/∂x, ∂f/∂y, ...]
- It bundles all individual partial derivatives into a single direction vector.
- It always points in the direction of steepest uphill increase.

### Symbols
- ∂ (del / partial): means rate of change with respect to only one input while freezing the others.
- ∇ (nabla / grad): turns a function into a vector of all its partial derivatives.
- h (step size): a tiny number (like 1e-5) used to nudge an input slightly for numerical approximation.

### Worked Example
- Function: f(x, y) = 3*x^2 + 2*y
- Point: (1, 4)

1. Find partial derivatives:
   - ∂f/∂x = 6*x + 0 = 6*x
   - ∂f/∂y = 0 + 2 = 2

2. Gradient formula:
   - ∇f(x, y) = [6*x, 2]

3. Evaluate at (1, 4):
   - ∂f/∂x at 1 = 6*(1) = 6
   - ∂f/∂y at 4 = 2
   - ∇f(1, 4) = [6, 2]   

## Step 188: Backpropagation and Multi-Path Accumulation

### The Chain Rule
dy/dx = (dy/du) * (du/dx)
Why rates multiply: If y changes 3 times as fast as u, and u changes 2 times as fast as x, then a 1-unit nudge in x shifts u by 2, which shifts y by 2 * 3 = 6. Scaling factors multiply along a chain.

### The Backward Pass
- Starts at: The final loss node L with dL/dL = 1.0 (the rate of change of any quantity with respect to itself is always 1).
- Direction: Walks backward against the direction of the computational graph arrows, from the scalar loss back to the inputs and weights.
- At each arrow: Incoming upstream gradient * local rate of that specific operation = downstream gradient passed to the preceding node.

### Accumulation
- When a variable splits and feeds into multiple paths, its total derivative is the sum of the contributions from each branch: total dL/dw = path_1 + path_2.
- The += bug: Assigning with `=` inside code instead of `+=` silently overwrites the gradient accumulated from earlier paths, discarding entire branches of the network.

### Symbols
- L: Final scalar loss value to minimize.
- w: Model weight or parameter receiving gradients.
- x: Input feature or data value.
- z: Intermediate pre-activation or linear combination node.
- a: Activated output node (e.g., sigmoid(z)).
- dL/d(node): Upstream gradient measuring how the total loss changes with respect to that node.
- d(out)/d(in): Local derivative of an operation holding all other inputs fixed.

### Tiny Worked Example
Function: L = (w * x) + w, at w = 2, x = 3
- Forward pass:
  - m = w * x = 2 * 3 = 6
  - L = m + w = 6 + 2 = 8
- Backward pass:
  - Seed: dL/dL = 1
  - Local rate for m: dL/dm = 1
  - Local rate for direct w: dL/dw (path 2) = 1
  - Path 1 (via m): dL/dm * dm/dw = 1 * x = 1 * 3 = 3
  - Path 2 (direct): dL/dL * 1 = 1 * 1 = 1
  - Total dL/dw = Path 1 + Path 2 = 3 + 1 = 4
  - Check: L = w*(x + 1) = w*(4) -> dL/dw = 4   

## Step 189: Gradient Descent Update Rule

- Update Rule: w = w - alpha * (dL/dw)
  Why minus: The derivative points uphill (steepest increase). Subtracting it forces the step downhill toward the lowest loss.

- Symbols:
  - w: The model weight/parameter being tuned.
  - alpha: The learning rate, controlling how large of a step to take.
  - dL/dw: The gradient (slope) of the loss with respect to w.
  - L: The loss function measuring how far predictions are from true values.

- Learning Rate (alpha) and the (1 - 2*alpha) Step Multiplier:
  - Good (0 < alpha < 1.0, optimal near 0.5): Shrinks the error distance by a fraction each step.
  - Too small (e.g., 0.01): The multiplier (1 - 2*alpha) is close to 1; steps are tiny and convergence is very slow.
  - Too big (alpha > 1.0): |1 - 2*alpha| > 1; steps overshoot the valley and explode to infinity.

- Local vs Global Minimum:
  - A local minimum is the lowest point in an immediate neighborhood; a global minimum is the absolute lowest point across the entire function.

- Hand-Worked Example:
  - Loss: L(w) = (w + 2)^2, so dL/dw = 2w + 4. Start at w0 = 0 with alpha = 0.25.
  - Step 1: dL/dw = 2(0) + 4 = 4.
    w1 = 0 - 0.25 * 4 = -1.0.
  - Step 2: dL/dw = 2(-1.0) + 4 = 2.
    w2 = -1.0 - 0.25 * 2 = -1.5. (Approaching the minimum at w* = -2.0).

## Step 190: Batch Gradient Descent for Linear Regression

* Update Formulas (Epoch Loop):
* pred = X @ w
* error = pred - y
* Loss: J(w) = (1 / (2*n)) * sum(error^2)
* grad = (1 / n) * (X.T @ error)
* Weight Update: w = w - alpha * grad
Why error = pred - y: Keeps grad pointing in the direction of steepest increase; subtracting it steps downhill. (Using y - pred inverts the sign, causing gradient ascent).


* Symbols:
* X: Input feature matrix of shape (n, d), typically with a leading column of 1s for the bias/intercept.
* y: Ground-truth target vector of shape (n,).
* w: Weight vector of shape (d,).
* n: Total number of training rows/samples.
* d: Number of parameters/features including intercept.
* pred: Model predictions vector of shape (n,).
* error: Difference between predicted and actual values (pred - y).
* J(w): Mean squared error scaled by 1/(2n).
* grad: Vector of partial derivatives of loss with respect to each weight, shape (d,).
* alpha: Learning rate (step size multiplier).

* Hand-Worked Example:
* Setup: X = [[1, 1], [1, 3]], y = [5, 9], start w = [1, 1], alpha = 0.1, n = 2.
* 1. pred: [1(1) + 1(1), 1(1) + 3(1)] = [2, 4]

* 2. error: [2 - 5, 4 - 9] = [-3, -5]

* 3. loss: ((-3)^2 + (-5)^2) / (2 * 2) = (9 + 25) / 4 = 34 / 4 = 8.5

* 4. grad:
grad_0 = (1*(-3) + 1*(-5)) / 2 = -8 / 2 = -4
grad_1 = (1*(-3) + 3*(-5)) / 2 = (-3 - 15) / 2 = -18 / 2 = -9
grad = [-4, -9]

* 5. new w:
w_0 = 1 - 0.1 * (-4) = 1 + 0.4 = 1.4
w_1 = 1 - 0.1 * (-9) = 1 + 0.9 = 1.9
new w = [1.4, 1.9]

## Step 191 — Mini-Batch Stochastic Gradient Descent (Mini-Batch SGD)

### 1. The Mini-Batch Update
1. **Shuffle:** At the start of each epoch, generate a random permutation perm of the row indices 0, 1, ..., n - 1.
2. **Batch Slice:** Split perm into consecutive slices idx of size b (if n is not divisible by b, the final remainder slice has size len(idx) = n % b).
3. **Batch Gradient & Weight Update:** For each batch idx:
   - error = X[idx] @ w - y[idx]
   - grad = (X[idx].T @ error) / len(idx)
   - w = w - alpha * grad

### 2. Symbols
- n: Total number of training rows in the dataset.
- d: Number of features (columns) per row.
- perm: A random permutation of row indices 0 to n - 1 drawn once per epoch.
- b: Target mini-batch size (hyperparameter).
- idx: Current slice of row indices from perm, with actual row count len(idx) (divide by len(idx), not b, so the remainder batch scales properly).
- X[idx]: Feature sub-matrix for the rows in idx, shape (len(idx), d).
- y[idx]: Target vector for the rows in idx, shape (len(idx),).
- w: Parameter (weight) vector being updated, shape (d,).
- grad: Mean squared error gradient vector computed over the current batch, shape (d,).
- alpha: Learning rate (step size scalar).

### 3. Tiny Worked Example
Given X = [[1, 2], [1, 0], [1, 1]], y = [5, 1, 3], initial w = [1, 1], alpha = 0.1, b = 2, and shuffle perm = [1, 2, 0]:

- **Batch 1 (idx = [1, 2], len(idx) = 2):**
  - X_b = [[1, 0], [1, 1]], y_b = [1, 3]
  - error = [1, 2] - [1, 3] = [0, -1]
  - grad = (1 / 2) * [[1, 1], [0, 1]] @ [0, -1] = [-0.5, -0.5]
  - w = [1, 1] - 0.1 * [-0.5, -0.5] = [1.05, 1.05]

- **Batch 2 — Remainder (idx = [0], len(idx) = 1):**
  - X_b = [[1, 2]], y_b = [5]
  - error = [1 * 1.05 + 2 * 1.05] - [5] = [-1.85]
  - grad = (1 / 1) * [[1], [2]] @ [-1.85] = [-1.85, -3.70]
  - w = [1.05, 1.05] - 0.1 * [-1.85, -3.70] = [1.235, 1.42]

  ## Step 192: Momentum & Nesterov Accelerated Gradient (NAG)

### 1. Update Rules
* **Standard Momentum:**
  `v_t = beta * v_{t-1} - alpha * grad(w_{t-1})`
  `w_t = w_{t-1} + v_t`

* **Nesterov Accelerated Gradient (NAG):**
  `v_t = beta * v_{t-1} - alpha * grad(w_{t-1} + beta * v_{t-1})`
  `w_t = w_{t-1} + v_t`

### 2. Symbols
* `w_t`: Parameter (weight) vector at step `t`.
* `v_t`: Running velocity vector at step `t` (initialized at `v_0 = 0`).
* `alpha`: Learning rate (step size scaling the gradient).
* `beta`: Momentum coefficient in `[0, 1)`, controlling past velocity retention (`1 - beta` acts as friction).
* `grad(w)`: Gradient of the loss function `L` evaluated at position `w`.
* `w_{t-1} + beta * v_{t-1}`: Nesterov look-ahead position where the gradient is evaluated before stepping.

### 3. Tiny Worked Example
Given `L(w) = 0.5 * (w1^2 + 4 * w2^2)` with `grad(w) = [w1, 4 * w2]`, starting at `w0 = [2, 1]`, `v0 = [0, 0]`, with `alpha = 0.1`, `beta = 0.5`:

* **Standard Momentum (2 steps):**
  * **Step 1:** `grad([2, 1]) = [2, 4]` -> `v1 = 0.5 * [0, 0] - 0.1 * [2, 4] = [-0.2, -0.4]` -> `w1 = [2, 1] + [-0.2, -0.4] = [1.8, 0.6]`
  * **Step 2:** `grad([1.8, 0.6]) = [1.8, 2.4]` -> `v2 = 0.5 * [-0.2, -0.4] - 0.1 * [1.8, 2.4] = [-0.28, -0.44]` -> `w2 = [1.8, 0.6] + [-0.28, -0.44] = [1.52, 0.16]`

* **Nesterov (Step 2 comparison from same `w1, v1`):**
  * Look-ahead: `w1 + beta * v1 = [1.8, 0.6] + 0.5 * [-0.2, -0.4] = [1.7, 0.4]`
  * `grad([1.7, 0.4]) = [1.7, 1.6]` -> `v2 = 0.5 * [-0.2, -0.4] - 0.1 * [1.7, 1.6] = [-0.27, -0.36]` -> `w2 = [1.8, 0.6] + [-0.27, -0.36] = [1.53, 0.24]` (brakes earlier along steep `w2`).

  ### Adam Optimizer (Step 193)

**Update Equations:**
- g_t = grad L(w_{t-1})
- m_t = beta1 * m_{t-1} + (1 - beta1) * g_t
- v_t = beta2 * v_{t-1} + (1 - beta2) * g_t^2
- m_hat = m_t / (1 - beta1^t)
- v_hat = v_t / (1 - beta2^t)
- w_t = w_{t-1} - alpha * m_hat / (sqrt(v_hat) + eps)

**Symbols:**
- w_t: parameter vector at step t.
- g_t: gradient of the loss with respect to w_{t-1} at step t.
- m_t: first moment estimate (exponential moving average of gradients).
- v_t: second moment estimate (exponential moving average of squared gradients).
- m_hat: bias-corrected first moment estimate.
- v_hat: bias-corrected second moment estimate.
- alpha: learning rate (step size, default 0.001).
- beta1: exponential decay rate for the first moment (default 0.9).
- beta2: exponential decay rate for the second moment (default 0.999).
- eps: small constant for numerical stability (default 1e-8).
- t: timestep index (1, 2, 3, ...).

**Tiny Worked Example (L(w) = w^2, w_0 = 2, alpha = 0.1, beta1 = 0.9, beta2 = 0.999, eps ≈ 0, t = 1):**
- g_1 = 2 * 2 = 4
- m_1 = 0.9(0) + 0.1(4) = 0.4
- v_1 = 0.999(0) + 0.001(4^2) = 0.016
- m_hat = 0.4 / (1 - 0.9^1) = 4
- v_hat = 0.016 / (1 - 0.999^1) = 16
- w_1 = 2 - 0.1 * (4 / sqrt(16)) = 2 - 0.1(1) = 1.9

## Step 194 — Regression Metrics (MSE, MAE, Huber, R²)

**Formulas**
- **Residuals (errors):** e_i = y_i − ŷ_i
- **MSE (Mean Squared Error):** MSE = (1 / n) · Σ (y_i − ŷ_i)²
- **MAE (Mean Absolute Error):** MAE = (1 / n) · Σ |y_i − ŷ_i|
- **Huber Loss (threshold δ):** Huber = (1 / n) · Σ L_δ(e_i), where L_δ(e) = 0.5 · e² if |e| ≤ δ, else δ · (|e| − 0.5 · δ)
- **R² (Coefficient of Determination):** R² = 1 − (SS_res / SS_tot), where SS_res = Σ (y_i − ŷ_i)² and SS_tot = Σ (y_i − ȳ)²

**Symbols**
- **n:** total number of observations
- **y_i:** true target value for observation i
- **ŷ_i:** predicted value for observation i
- **ȳ:** sample mean of the true target values, (1 / n) · Σ y_i
- **e_i:** prediction residual (y_i − ŷ_i)
- **δ:** threshold separating quadratic behavior (small errors) from linear behavior (large errors) in Huber loss
- **SS_res:** residual sum of squares (unexplained squared error of the model)
- **SS_tot:** total sum of squares (total variance in y around its mean ȳ)

**Tiny Worked Example**
Given y = [2, 4, 9], ŷ = [3, 4, 5], n = 3, δ = 2:
- **e:** [2 − 3, 4 − 4, 9 − 5] = [−1, 0, 4]
- **MSE:** (1 / 3) · ((−1)² + 0² + 4²) = (1 + 0 + 16) / 3 = 17 / 3 ≈ 5.67
- **MAE:** (1 / 3) · (|−1| + |0| + |4|) = (1 + 0 + 4) / 3 = 5 / 3 ≈ 1.67
- **Huber (δ = 2):** |e| = [1, 0, 4] → [0.5·(1)², 0.5·(0)², 2·(4 − 1)] = [0.5, 0, 6] → (0.5 + 0 + 6) / 3 = 6.5 / 3 ≈ 2.17
- **R²:** ȳ = (2 + 4 + 9) / 3 = 5; SS_res = 17; SS_tot = (2 − 5)² + (4 − 5)² + (9 − 5)² = 9 + 1 + 16 = 26 → R² = 1 − (17 / 26) = 9 / 26 ≈ 0.346

## Step 195 — Classification Loss Functions (BCE, Categorical CE, Hinge, Focal Loss)

### Formulas
- **Binary Cross-Entropy (BCE):** L = -[ y * ln(p) + (1 - y) * ln(1 - p) ] = -ln(p_t)
- **Categorical Cross-Entropy (CCE):** L = -sum_{k=1}^{K} ( y_k * ln(p_k) ) = -ln(p_c)
- **Hinge Loss (SVM):** L = max(0, 1 - y_pm * s)
- **Focal Loss:** L = -(1 - p_t)^gamma * ln(p_t)   (or with class balance: -alpha_t * (1 - p_t)^gamma * ln(p_t))

### Symbols
- `y`: true binary label in {0, 1}
- `p`: predicted probability of class 1 in (0, 1)
- `p_t`: probability assigned to the true class (p if y = 1, else 1 - p)
- `K`: total number of classes in multi-class classification
- `y_k`: one-hot true indicator for class k (1 for true class c, 0 otherwise)
- `p_k`: softmax predicted probability for class k (p_c is the probability of the true class c)
- `y_pm`: signed binary target in {-1, +1} (used in Hinge loss)
- `s`: raw unnormalized margin / logit score in (-inf, +inf)
- `gamma`: focusing parameter >= 0 that down-weights easy examples (gamma = 0 reduces Focal Loss to BCE)
- `alpha_t`: optional class-weighting factor in [0, 1] for handling class imbalance

### Tiny Worked Example
- **Binary case:** True label y = 1, predicted probability p = 0.2 (confident mistake, so p_t = 0.2):
  - **BCE:** -ln(0.2) = 1.6094
  - **Focal (gamma = 2):** -(1 - 0.2)^2 * ln(0.2) = 0.64 * 1.6094 = 1.0300
  - *(Compare with an easy example y = 1, p = 0.9 -> p_t = 0.9: BCE = -ln(0.9) = 0.1054, while Focal = 0.01 * 0.1054 = 0.0011 — dropped by 100x so training focuses on the hard example.)*
- **Multi-class case (K = 3):** True class = 2 (y = [0, 1, 0]), softmax p = [0.1, 0.7, 0.2]:
  - **Categorical CE:** -ln(0.7) = 0.3567
- **Margin case:** True label y_pm = +1, raw model score s = 0.4 (on the right side, but inside the 1.0 margin):
  - **Hinge Loss:** max(0, 1 - (+1)(0.4)) = max(0, 0.6) = 0.6

  
## Step 196: Probability Basics

**Sample Space (Ω):** Set of all possible outcomes of an experiment.

**Event (A):** A subset of the sample space containing outcomes of interest.

**Axiom 1:** P(A) ≥ 0 — Probability is always non-negative.

**Axiom 2:** P(Ω) = 1 — The probability of the entire sample space is 1.

**Axiom 3:** P(A ∪ B) = P(A) + P(B), when A and B are mutually exclusive.

**Equally Likely Outcomes:**

P(A) = Number of favourable outcomes / Total number of outcomes

**Symbols:**
- Ω = Sample space.
- A, B = Events.
- P(A) = Probability of event A.
- ∪ = Union (A or B).
- ∩ = Intersection (A and B).
- ∅ = Empty event.
- ≥ = Greater than or equal to.

**Tiny Worked Example:**

Roll one fair die.

Ω = {1, 2, 3, 4, 5, 6}

Let A = getting an even number = {2, 4, 6}.

P(A) = 3/6 = 0.5

Therefore, the probability of rolling an even number is 0.5 (50%).


## Step 197 – Probability Rules

### Five Rules

1. Addition: P(A or B) = P(A) + P(B) - P(A and B)
2. Complement: P(A') = 1 - P(A)
3. Multiplication: P(A and B) = P(A) × P(B given A)
4. Three-event inclusion-exclusion: Add singles - subtract pairs + add the triple intersection.
5. Total probability: Add P(B given Ai) × P(Ai) for every route.

### Symbols

- ∪ = Union (OR)
- ∩ = Intersection (AND)
- A' = Complement (NOT A)
- P(B|A) = Probability of B given A
- Σ = Sum of all terms
- Ai = One event or route in a partition

### Tiny Worked Example

A = 0.4, B = 0.3, P(A and B) = 0.1

P(A or B) = 0.4 + 0.3 - 0.1

Answer = 0.6

## Step 198 – Conditional Probability & Bayes' Theorem

### Three Rules

1. Conditional probability: P(A | B) = P(A and B) / P(B)
2. Bayes' theorem: P(A | B) = \[P(B | A) × P(A)\] / P(B)
3. Independence: P(A | B) = P(A)

### Symbols

- P(A | B) = Probability of A given B
- Prior = P(A), initial probability
- Likelihood = P(B | A), probability of evidence given A
- Evidence = P(B), overall probability of evidence
- Posterior = P(A | B), updated probability after evidence
- A ∩ B = Both A and B happen

### Tiny Worked Example

Class of 40 students:

P(C) = 25/40, P(H) = 15/40

P(C and H) = 8/40

P(C | H) = (8/40) / (15/40)

Answer = 8/15 = 0.5333 (53.33%)


## Saturday, 28 November 2026 — Poisson Distribution

### Poisson PMF
P(X = k) = (e^(-λ) × λ^k) / k!

### Symbols
- P(X = k): Probability of exactly k events.
- X: Number of events occurring.
- k: Required number of events (0, 1, 2, ...).
- λ (lambda): Average number of events in the interval.
- e: Euler's number (approximately 2.71828).
- k!: Factorial of k.

### Worked Example
A helpdesk receives an average of 3 calls per minute.
What is the probability of exactly 2 calls in one minute?

λ = 3, k = 2

P(X = 2) = (e^(-3) × 3²) / 2!

= (0.049787 × 9) / 2

= 0.2240

Answer: 22.40%

## Tuesday, 8 December 2026 — Exponential Distribution

### Exponential CDF

P(X ≤ x) = 1 − e^(−λx)

### Symbols

- P(X ≤ x): Probability that an event happens within time x.
- X: Waiting time until the next event.
- x: Maximum waiting time.
- λ (lambda): Average number of events per unit of time.
- e: Euler's number (approximately 2.71828).

### Worked Example

A machine produces an average of 4 items per hour.

What is the probability that the next item arrives within 15 minutes?

λ = 4, x = 15/60 = 0.25 hour

P(X ≤ x) = 1 − e^(−4 × 0.25)

= 1 − e^(−1)

= 1 − 0.367879

= 0.6321

Answer: 63.21%.

Step 202: Z-score and Empirical Rule
Z-score formula

A z-score tells how many standard deviations a value is away from the mean.

𝑧
=
𝑥
−
𝜇
𝜎
Symbols
z: Standard score.
x: Individual data value.
μ: Mean (average).
σ: Standard deviation.
68-95-99.7 Rule

For data that follows an approximately normal, bell-shaped distribution:

68% lies within 1 standard deviation of the mean.
95% lies within 2 standard deviations.
99.7% lies within 3 standard deviations.

When to trust it: When the distribution is approximately normal, symmetric and bell-shaped. Don't blindly apply it to skewed data or distributions with strong outliers.

Small worked example

Suppose:

Mean = 50
Standard deviation = 5
Student's mark = 60
𝑧
=
60
−
50
5
=
2

The mark is 2 standard deviations above the mean.

Step 203: Expected Value and Variance
1. Expected Value

E[X] = Sum of (value × probability)

The long-run average of a random variable.

2. Variance

Var[X] = E[(X − mean)²]

Shortcut:

Var[X] = E[X²] − (E[X])²

3. Symbols
X = random variable
x = possible value
P(X = x) = probability of that value
E[X] = expected value
μ = mean
Var[X] = variance
σ = standard deviation
Σ = sum of all outcomes
a, b = constants
X, Y = random variables
4. Rules
E[aX + b] = aE[X] + b (always)
Var[aX + b] = a² × Var[X] (always)
E[X + Y] = E[X] + E[Y] (always)
Var[X + Y] = Var[X] + Var[Y] (only if independent)
5. Worked Example

Suppose X has two possible outcomes:

Value	Probability
0	0.5
10	0.5

Expected value:

E[X] = 0 × 0.5 + 10 × 0.5 = 5

Variance:

E[X²] = 0² × 0.5 + 10² × 0.5 = 50

Var[X] = 50 − 5² = 25

Standard deviation:

σ = √25 = 5

Remember:

Expected value = long-run average.
Variance = spread around the average.
Standard deviation = square root of variance.

### Step 204 – Covariance and Correlation

1. Covariance formula

`Cov(X, Y) = average[(X - mean X)(Y - mean Y)]`

2. Pearson correlation

`r = Cov(X, Y) / (SD(X) × SD(Y))`

Symbols

- X, Y: Two variables.
- mean X, mean Y: Their averages.
- SD: Standard deviation.
- Cov: How two variables move together.
- r: Strength and direction of linear relationship.
- n: Number of observations.

3. Spearman correlation

Spearman calculates Pearson correlation using ranks instead of original values.

When to use

- Covariance: Check whether variables move together.
- Pearson: Measure linear relationship strength.
- Spearman: Use for ranked data, outliers or monotonic relationships.

4. Two important traps

- Changing units changes covariance but not Pearson's r (for positive scaling).
- r = 0 does not mean independence; it only means no linear correlation.

5. Tiny worked example

X = \[1, 2, 3\]

Y = \[2, 4, 6\]

- Mean X = 2
- Mean Y = 4
- Cov(X,Y) = 4/3
- Pearson r = 1
- Spearman ρ = 1

Conclusion: Both variables have a perfect positive linear relationship.

### Step 205 – Hypothesis Testing

1. Hypotheses

- H₀: No significant difference or effect.
- H₁: A significant difference or effect exists.

2. Z-test

- Standard Error = σ / √n
- Z-score = (x̄ − μ) / SE
- Two-sided p-value = 2 × P(Z ≥ |z|)

3. Decision rule

- If p < α: Reject H₀.
- If p ≥ α: Fail to reject H₀.
- α is usually 0.05 and must be chosen before testing.

4. Errors

- Type I: Rejecting a true H₀ (false alarm).
- Type II: Failing to reject a false H₀ (miss).

Key lessons:

- A p-value is the probability of results this extreme or more extreme, assuming H₀ is true.
- Correlation or association does not prove causation.
- Lowering α reduces Type I errors but generally increases Type II errors.
- Statistical significance does not necessarily mean practical importance.

1. Chi-squared formula

χ² = Σ (O − E)² / E

- O = Observed frequency.
- E = Expected frequency.

2. P-value trap

A p-value is not the probability that H₀ is true.

3. Tiny worked example

Observed = 12, Expected = 10.

χ² = (12 − 10)² / 10

χ² = 4/10 = 0.4.

Conclusion: The observed count differs from the expected count by 2.

### Step 206 – Confidence Intervals

1. t-based CI formula

Confidence Interval = Mean ± (t* × SE)

- Mean = Sample average
- t* = Critical t-value
- SE = Standard error
- s = Sample standard deviation
- n = Sample size
- SE = s ÷ √n
- Degrees of freedom = n − 1

2. Bootstrap CI

1. Randomly resample data with replacement.
2. Calculate the mean for each sample.
3. Repeat 10,000 times.
4. Use the 2.5th and 97.5th percentiles for a 95% CI.

3. What 95% means

About 95% of intervals from repeated sampling would contain the true population mean. It does not mean there's a 95% probability that this particular interval contains the mean.

4. Worked example

- Mean = 50
- SE = 2
- t* = 2
- Margin of error = 2 × 2 = 4
- Lower limit = 50 − 4 = 46
- Upper limit = 50 + 4 = 54

Answer: 46 to 54.

## Step 207 – A/B Testing

### Sample-size formula

d = MDE / sigma

n = 2 * (z_alpha + z_beta)^2 / d^2

Symbols:
- MDE = Minimum Detectable Effect
- sigma = Standard deviation
- alpha = False-positive risk (0.05)
- power = Probability of detecting a real effect (0.80)
- z_alpha = Critical z-value
- z_beta = Z-value for statistical power

### Three rules of an honest A/B test

1. Randomly assign control and treatment groups.
2. Fix sample size beforehand using power analysis.
3. Check p-value once at the planned end. Never stop early.

### Worked example

MDE = 10
sigma = 50
alpha = 0.05
power = 0.80

d = 10 / 50 = 0.2

z_alpha = 1.96
z_beta = 0.84

n = 2 * (1.96 + 0.84)^2 / 0.2^2
n = 392

Round up: 392 customers per group.
Total = 784 customers.

## Step 208 – Central Limit Theorem (CLT)

**Formula:**

X̄ ~ N(μ, σ²/n)

- X̄ = Sample mean
- μ = Population mean
- σ² = Population variance
- n = Sample size
- σ²/n = Variance of sample means
- σ/√n = Standard error

**Limitation:** CLT does not make individual data normal or guarantee perfect normality at n = 30.

**Worked example:**

Given μ = 50, σ = 20, n = 25.

SD of averages = 20/√25 = 4

Suppose batch average = 62.

z = (62 − 50)/4 = 3

The batch is a 3-SD anomaly.

### Step 210 — Bayesian Thinking
Formula:

Posterior = (Likelihood × Prior) ÷ Evidence

Symbols:

Prior: Belief before new evidence.

Likelihood: Probability of evidence given a hypothesis.

Evidence: Total probability of observing the evidence.

Posterior: Updated belief after evidence.

Worked example:

Prior = 0.5

Likelihood = 0.8

Evidence = 0.55

Posterior = (0.8 × 0.5) ÷ 0.55

Answer = 0.7273 (72.73%)

## Bayes' Theorem

Formula:

P(D|+) = [P(+|D) × P(D)] / P(+)

Symbols:
- P(D|+): Probability of disease after a positive test.
- P(D): Prior probability of disease.
- P(+|D): Sensitivity.
- P(+): Total probability of a positive result.
- P(not D): Probability of no disease.
- P(+|not D): False positive rate.

Example:
Prior = 0.10
Sensitivity = 0.80
Specificity = 0.90

True positive = 0.80 × 0.10 = 0.08
False positive = 0.10 × 0.90 = 0.09

Posterior = 0.08 / (0.08 + 0.09)
          = 0.4706

Answer = 47.06%