def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    if len(a)==len(b):
        n=len(a)
        res=[]
        for i in range(n):
            res.append(a[i]+b[i])
        return res
    return -1