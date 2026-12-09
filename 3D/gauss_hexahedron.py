import numpy as np
from itertools import product
natural = np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],
                    [-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]], float)
xyz = np.array([[-2,-2,0],[2,-2,0],[2,2,0],[-2,2,0],
                [-1,-1,3],[1,-1,3],[1,1,3],[-1,1,3]], float)
def jacobian(q):
    a,b,c = natural.T
    x,y,z = q
    dN = np.array([a*(1+b*y)*(1+c*z),
                   b*(1+a*x)*(1+c*z),
                   c*(1+a*x)*(1+b*y)])/8
    return xyz.T @ dN.T

def volume(n):
    p,w = np.polynomial.legendre.leggauss(n)
    return sum(w[i]*w[j]*w[k]*abs(np.linalg.det(jacobian([p[i],p[j],p[k]])))
               for i,j,k in product(range(n),repeat=3))

if __name__ == '__main__':
    for n in (1,2,3):
        v = volume(n)
        print(f'{n**3} points: {v:.6f}, error: {abs(v-28)/28*100:.6f}%')
