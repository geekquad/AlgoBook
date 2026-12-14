class UnionFind:

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n


    def find(self, x):

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]


    def union(self, x, y):
        root_x = self.find(x) 
        root_y = self.find(y)

        if root_x == root_y:
            return False #same set

        if self.rank[root_x] == self.rank[root_y]:
            self.parent[root_x] = root_y
            self.rank[root_y] += 1 

        elif self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        
        else:
            self.parent[root_y] = root_x

        return True


def test():
    uf = UnionFind(5)          # parent=[0,1,2,3,4], rank=[0]*5
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False   # already same set
    assert uf.find(0) == uf.find(2)
    assert uf.find(3) != uf.find(0)
    print("ok")

if __name__ == "__main__":
    test()