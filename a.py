import os
import time
import random

def clear():
    os.system('cls')

RESET  = "\033[0m"
RED    = "\033[31m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
GRAY   = "\033[90m"

#0-->free path
#1-->wall
grid =[[0,0,0,0,0,0,0,0,0,0],
       [0,1,1,1,1,1,0,1,1,0],
       [1,0,0,1,0,0,0,0,1,0],
       [0,1,0,0,0,1,1,0,0,0],
       [0,1,0,1,0,0,0,1,1,0],
       [0,0,0,1,0,1,0,0,0,0],
       [0,1,0,0,0,1,0,1,1,0],
       [0,0,0,1,0,0,0,0,0,1],
       [0,1,1,1,0,1,1,1,1,0],
       [0,0,0,0,0,0,0,0,0,0],]

start=(0,0)
end=(9,9)

q1=input('wanna hell?(y/n)')
if q1.lower()=='y':
    def maze_gen(H=10,W=10,p=0.4):
        grid=[]
        for i in range(H):
            row=[]
            for j in range(W):
                edge = (j < W//4 or j > 3*W//4 or i < H//4 or i > 3*H//4)
                if edge and random.random() < p-0.1:
                    row.append(1)
                elif not edge and random.random()<p:
                    row.append(1)
                else:
                    row.append(0)
            grid.append(row)
        grid[0][0]=0
        grid[H-1][W-1]=0
        end=(H-1,W-1)
        return grid ,end
    grid,end=maze_gen()
            
def neighbours(x,y,grid):

    height=len(grid)
    width=len(grid[0])
    for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        ''',(1,1),(-1,-1),(1,-1),(-1,1)'''
        nx, ny = x + dx, y + dy
        if 0 <= nx < height and 0 <= ny < width and grid[nx][ny] == 0 :
            yield nx,ny


from collections import deque


def bfs(grid,start,end):

    height=len(grid)
    width=len(grid[0])

    q=deque()
    q.append(start)

    visited=set()
    visited.add(start)
    
    parent={}

    while q:
        x,y=q.popleft()
        
        if (x,y)==end:
            print('Reached Target')
            return parent
        
        for nx,ny in neighbours(x,y,grid):
            if (nx,ny) not in visited:
                visited.add((nx,ny))
                q.append((nx,ny))
                parent[(nx,ny)]=(x,y)

    print('No Way')
    return None


def reconstruct_path(parent,start,end):

    path=[]
    cur=end

    while cur!=start:
        path.append(cur)
        cur=parent[cur]
    path.append(start)
    return path[::-1]


def maze_runner(grid,path,start,end):

    H=len(grid)
    W=len(grid[0])
    gridDisplay = [['_'for j in range(W)]for i in range(H)]
    a,b = start
    c,d = end

    for x in range(H):
        for y in range(W):
            if grid[x][y]==0:
                gridDisplay[x][y]='.'
            if grid[x][y]==1:
                gridDisplay[x][y]= RED + '#' + RESET
    sx,sy = start
    ex,ey = end

    for (x, y) in path:

        clear()
        if (x, y) != start and (x, y) != end:
            gridDisplay[x][y] = YELLOW+'*'+RESET

        gridDisplay[sx][sy] = GREEN+'S'+RESET
        gridDisplay[ex][ey] = GREEN+'E'+RESET

        for row in gridDisplay:
            print(' '.join(row))
        time.sleep(0.3)


maze_runner(grid,reconstruct_path(bfs(grid,start,end),start,end),start,end)