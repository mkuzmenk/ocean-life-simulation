
def create_matrix(m, n):
    matrix = []

    for i in range(m):
        matrix.append([])
        for j in range(n):
            matrix[i].append(None)

    return matrix


def is_int(num):
    return isinstance(num, int)