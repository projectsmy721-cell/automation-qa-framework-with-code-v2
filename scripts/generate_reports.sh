#!/bin/bash
echo "Generate reports placeholder (Allure CLI required for real generation)"
if command -v allure &> /dev/null; then
  allure generate allure-results --clean -o allure-report
  echo "Allure report available at ./allure-report/index.html"
else
  echo "Allure CLI not found; please install to generate Allure reports."
fi
