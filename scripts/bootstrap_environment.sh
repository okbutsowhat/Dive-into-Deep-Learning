#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="${1:-d2l-practice}"

conda run -n "$ENV_NAME" python -m pip install torch==1.12.0 torchvision==0.13.0
conda run -n "$ENV_NAME" python -m pip install --no-deps d2l==0.17.6
conda run -n "$ENV_NAME" python -m ipykernel install --user --name "$ENV_NAME" --display-name "Python ($ENV_NAME)"
