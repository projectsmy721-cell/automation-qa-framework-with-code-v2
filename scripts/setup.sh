#!/bin/bash
echo "Setup: installing requirements (in a virtualenv recommended)"
python3 -m pip install -r requirements.txt || true
mkdir -p reports/html allure-results logs
cp .env.example .env || true
echo "Setup complete."
