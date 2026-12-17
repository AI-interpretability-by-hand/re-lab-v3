"""V3 · Attributing MLP outputs from GELU to SwiGLU"""
import json

import numpy as np


def v3():
    """Cross two gate values with two up-projection values in a gated MLP."""
    L = np.log(3.)
    a = np.array([L, -L])[:, None]
    u = np.array([1., 2.])[None, :]
    Y = (4/L) * a / (1 + np.exp(-a)) * u
    y00, y01, y10, y11 = Y.ravel()
    gate, up = y10 - y00, y01 - y00
    interaction = y11 - y10 - y01 + y00
    return dict(writes=Y, gate=gate, up=up, interaction=interaction, total=y11-y00,
                order_average=[gate + interaction/2, up + interaction/2])


if __name__ == "__main__":
    print(json.dumps(v3(), default=lambda x: x.tolist(), indent=2, allow_nan=False))
