#!/bin/bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
mkdir -p reports/html allure-results
python -m pytest tests/ --alluredir=allure-results --html=reports/html/report.html --self-contained-html -q
