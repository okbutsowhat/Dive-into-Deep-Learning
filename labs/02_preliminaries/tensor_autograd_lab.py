from __future__ import annotations

import torch


def show_tensor_shapes() -> None:
    x = torch.arange(12, dtype=torch.float32).reshape(3, 4)
    row_bias = torch.tensor([[0.0], [10.0], [20.0]])
    col_bias = torch.tensor([[1.0, 2.0, 3.0, 4.0]])
    table = x + row_bias + col_bias

    print("x shape:", tuple(x.shape))
    print("broadcasted table:")
    print(table)


def show_autograd() -> None:
    x = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
    y = 2 * torch.dot(x, x)
    y.backward()

    expected = 4 * x.detach()
    print("gradient:", x.grad)
    print("expected:", expected)
    assert torch.allclose(x.grad, expected)


def keep_one_error_record() -> None:
    left = torch.zeros((2, 3))
    right = torch.zeros((4,))

    try:
        _ = left + right
    except RuntimeError as exc:
        message = str(exc).splitlines()[0]
        print("intentional error:", message)

    fixed = left + torch.zeros((3,))
    assert fixed.shape == (2, 3)
    print("fixed broadcast shape:", tuple(fixed.shape))


def main() -> None:
    show_tensor_shapes()
    show_autograd()
    keep_one_error_record()
    print("02_preliminaries lab passed")


if __name__ == "__main__":
    main()
