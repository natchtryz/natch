class PathOptimizer:
    def remove_points(self, path, indices):
        return [p for i, p in enumerate(path) if i not in indices]

    def smooth_path(self, path):
        if len(path) < 3:
            return path
        smoothed = [path[0]]
        for i in range(1, len(path)-1):
            x = (path[i-1][0] + path[i][0] + path[i+1][0]) / 3
            y = (path[i-1][1] + path[i][1] + path[i+1][1]) / 3
            smoothed.append([x, y])
        smoothed.append(path[-1])
        return smoothed
