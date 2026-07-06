from __future__ import annotations

import importlib
import platform


def require(module_name: str):
    module = importlib.import_module(module_name)
    version = getattr(module, "__version__", "unknown")
    print(f"{module_name}: {version}")
    return module


def main() -> None:
    print(f"python: {platform.python_version()}")
    torch = require("torch")
    require("torchvision")
    require("d2l")
    require("numpy")
    require("matplotlib")
    require("pandas")
    require("sklearn")

    x = torch.arange(6, dtype=torch.float32).reshape(2, 3)
    y = torch.tensor([10.0, 20.0, 30.0])
    z = x + y
    assert z.shape == (2, 3)
    assert float(z[1, 2]) == 35.0

    w = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
    loss = 2 * torch.dot(w, w)
    loss.backward()
    assert torch.allclose(w.grad, 4 * w.detach())

    print("environment verification passed")


if __name__ == "__main__":
    main()
