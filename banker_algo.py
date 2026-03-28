#!/usr/bin/env python3
"""banker_algo - Banker's algorithm for deadlock avoidance."""
import sys
def is_safe(available, max_need, allocation):
    n=len(allocation); m=len(available)
    work=list(available); finish=[False]*n; need=[[max_need[i][j]-allocation[i][j] for j in range(m)] for i in range(n)]
    safe_seq=[]; count=0
    while count<n:
        found=False
        for i in range(n):
            if not finish[i] and all(need[i][j]<=work[j] for j in range(m)):
                for j in range(m): work[j]+=allocation[i][j]
                finish[i]=True; safe_seq.append(f"P{i}"); found=True; count+=1
        if not found: return False, safe_seq
    return True, safe_seq
if __name__=="__main__":
    available=[3,3,2]
    max_need=[[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]]
    allocation=[[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]]
    safe, seq=is_safe(available, max_need, allocation)
    print(f"System is {'SAFE' if safe else 'UNSAFE'}")
    if safe: print(f"Safe sequence: {' -> '.join(seq)}")
