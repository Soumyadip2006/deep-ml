def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1

    c = []  #Result matrix

    for i in range(len(a)):
        row = []

        for j in range(len(b)):
            summ = 0
            for k in range(len(a[0])):
                summ += a[i][k] * b[k][j]
            
            row.append(summ)

        c.append(row)
    
    return c