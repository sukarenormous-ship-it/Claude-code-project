"""OLS พร้อม SE แบบ cluster และ Newey-West ด้วย numpy อย่างเดียว"""
import numpy as np


def ols(y, X, cluster=None, nw_lags=None):
    """คืน (beta, se) X ต้องมีคอลัมน์ค่าคงที่แล้ว ถ้าต้องการ"""
    y = np.asarray(y, float); X = np.asarray(X, float)
    XtX_inv = np.linalg.pinv(X.T @ X)
    b = XtX_inv @ X.T @ y
    e = y - X @ b
    n, k = X.shape
    if cluster is not None:
        cl = np.asarray(cluster)
        _, idx = np.unique(cl, return_inverse=True)
        G = idx.max() + 1
        S = np.zeros((G, k))
        np.add.at(S, idx, X * e[:, None])
        meat = S.T @ S * (G / (G - 1)) * ((n - 1) / (n - k))
    elif nw_lags is not None:
        u = X * e[:, None]
        meat = u.T @ u
        for L in range(1, nw_lags + 1):
            w = 1 - L / (nw_lags + 1)
            g = u[L:].T @ u[:-L]
            meat += w * (g + g.T)
    else:
        meat = X.T @ X * (e @ e / (n - k))
    V = XtX_inv @ meat @ XtX_inv
    return b, np.sqrt(np.diag(V))
