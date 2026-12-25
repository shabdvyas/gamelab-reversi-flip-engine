DIRS=[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
WEIGHTS=[[120,-20,20,5,5,20,-20,120],[-20,-40,-5,-5,-5,-5,-40,-20],[20,-5,15,3,3,15,-5,20],[5,-5,3,3,3,3,-5,5],[5,-5,3,3,3,3,-5,5],[20,-5,15,3,3,15,-5,20],[-20,-40,-5,-5,-5,-5,-40,-20],[120,-20,20,5,5,20,-20,120]]
def flips(board,r,c,piece):
    if board[r][c]!='.': return []
    enemy='O' if piece=='X' else 'X'; result=[]
    for dr,dc in DIRS:
        line=[]; nr,nc=r+dr,c+dc
        while 0<=nr<8 and 0<=nc<8 and board[nr][nc]==enemy:
            line.append((nr,nc)); nr+=dr; nc+=dc
        if line and 0<=nr<8 and 0<=nc<8 and board[nr][nc]==piece: result.extend(line)
    return result
def legal(board,piece): return [(r,c) for r in range(8) for c in range(8) if flips(board,r,c,piece)]
def apply(board,r,c,piece):
    new=[row[:] for row in board]; new[r][c]=piece
    for fr,fc in flips(board,r,c,piece): new[fr][fc]=piece
    return new
def play():
    board=[['.']*8 for _ in range(8)]; board[3][3]=board[4][4]='O'; board[3][4]=board[4][3]='X'
    turn='X'; passes=total_flips=0
    while passes<2:
        options=legal(board,turn)
        if not options: passes+=1
        else:
            passes=0; r,c=max(options,key=lambda p:WEIGHTS[p[0]][p[1]]+len(flips(board,p[0],p[1],turn))*2)
            total_flips+=len(flips(board,r,c,turn)); board=apply(board,r,c,turn)
        turn='O' if turn=='X' else 'X'
    return board,total_flips
def main():
    board,total_flips=play()
    print('\n'.join(' '.join(r) for r in board))
    x=sum(r.count('X') for r in board); o=sum(r.count('O') for r in board)
    print(f'Final: X={x}  O={o}  Discs flipped during game: {total_flips}')
    assert x+o>40 and total_flips>20
    print('Self-check passed: full game completed with real flip logic.')
if __name__=='__main__': main()
