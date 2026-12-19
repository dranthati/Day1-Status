#first git push
def add_three(a,b,c):
    return a+b+c
def test_add():
    add_three(2,3,5) == 10
    add_three(-10,4,6) == 0
    add_three(0,0,0)==0