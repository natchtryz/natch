from utils.geometry import distance

class PathAnalyzer:
    def find_redundant_points(self, path, threshold=0.2):
        redundant = []
        for i in range(1, len(path)-1):
            if distance(path[i], path[i+1]) < threshold:
                redundant.append(i)
        return redundant
