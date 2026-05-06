import math

def distance(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

def path_length(path):
    return sum(distance(path[i], path[i+1]) for i in range(len(path)-1))
