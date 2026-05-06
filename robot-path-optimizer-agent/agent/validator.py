from utils.geometry import path_length

class PathValidator:
    def validate(self, original, optimized):
        return {
            "original_length": path_length(original),
            "optimized_length": path_length(optimized),
            "improvement": path_length(original) - path_length(optimized)
        }
