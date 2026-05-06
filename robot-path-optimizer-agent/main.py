import json
from agent.analyzer import PathAnalyzer
from agent.optimizer import PathOptimizer
from agent.validator import PathValidator

with open("data/path.json", "r") as f:
    path = json.load(f)

print("原始路径:", path)

analyzer = PathAnalyzer()
optimizer = PathOptimizer()
validator = PathValidator()

redundant = analyzer.find_redundant_points(path)
print("冗余点索引:", redundant)

optimized_path = optimizer.remove_points(path, redundant)
optimized_path = optimizer.smooth_path(optimized_path)

result = validator.validate(path, optimized_path)

print("优化后路径:", optimized_path)
print("结果:", result)
