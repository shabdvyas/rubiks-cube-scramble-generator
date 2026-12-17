# Rubik's Cube Scramble Generator
import random
FACES=["U","D","L","R","F","B"]
OPPOSITE={"U":"D","D":"U","L":"R","R":"L","F":"B","B":"F"}
SUFFIXES=["","'","2"]
def parse(move):
    return move[0],move[1:]
def invert_move(move):
    face,suf=parse(move)
    return face+({"":"'","'":"","2":"2"}[suf])
def scramble(length=20,seed=None):
    rng=random.Random(seed);moves=[];last=None;second=None
    while len(moves)<length:
        face=rng.choice(FACES)
        if face==last:continue
        if second and OPPOSITE.get(last)==face and face==second:continue
        moves.append(face+rng.choice(SUFFIXES));second,last=last,face
    return moves
def simplify(moves):
    # Combine consecutive turns of the same face (quarter-turn units mod 4)
    units={"":1,"'":3,"2":2};inv={1:"",2:"2",3:"'"}
    stack=[]
    for m in moves:
        face,suf=parse(m)
        if stack and stack[-1][0]==face:
            total=(stack.pop()[1]+units[suf])%4
            if total:stack.append((face,total))
        else:stack.append((face,units[suf]))
    return [f+inv[u] for f,u in stack]
def solution_for(moves):
    return [invert_move(m) for m in reversed(moves)]
if __name__=="__main__":
    for i in range(3):
        s=scramble(20,seed=100+i);print(f"Scramble {i+1}:"," ".join(s))
    demo=["R","R","U","U'","F2","F2","L"]
    print("Simplify",demo,"->",simplify(demo))
    s=scramble(12,seed=1);print("Scramble:"," ".join(s));print("Inverse solution:"," ".join(solution_for(s)))
