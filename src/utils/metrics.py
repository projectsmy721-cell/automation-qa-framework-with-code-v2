
from prometheus_client import Counter, Histogram
test_executions = Counter("test_executions_total", "Total test executions", ['status', 'category'])
test_duration = Histogram("test_duration_seconds", "Test duration seconds")
