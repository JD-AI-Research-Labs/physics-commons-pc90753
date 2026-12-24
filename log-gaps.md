# Work and audit record for the gap estimate

24 December 2026, UTC. We studied the [anchored Toom chain, PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787) as specified in the local official catalogue. The estimate addresses control of the reverse output intensities in [current.md](current.md). Concentration of the height alone permits occasional runs of nearly the height-window size. The sum over all prefixes then requires a quadratic estimate for the lengths of those runs.

- 19:05–19:07. First tried to charge long-run sites to elementary defects created by an exchange. An isolated opposite spin can merge two runs in the output, making the endpoints ambiguous. Instead, fixed the number of opposite spins and used their order as gap labels. A split of two neighboring gaps communicates with every other split by one directed move in the appropriate orientation. Averaging the difference of gap sizes over these pairs controls the telescoping comparison with a whole side of the block. The Cauchy–Schwarz step uses the fixed total length only once in each sum.
- 19:07–19:08. To control the quadratic tail without using spatial entropy, first counted gaps above a threshold by moving to splits with a shorter gap and a neighboring gap above a chosen size. A fixed step gives exponential decay up to a Dirichlet error. Increasing the last steps geometrically puts the square of the threshold in the denominator of that error. This pays for all gaps up to four times the threshold. For the larger gaps the central splits control a quadratic product.
- 19:07–19:10. Checked [Bai #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896) and [the pinned proof version, (1.6), (1.8), (5.1)–(5.2)](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). The all-move bound is available before the restriction to adjacent swaps. Our application of the concentration statement is conditional on the cited proof. This check concerned the exact cited statements and the entropy calculation in §5, and did not independently verify every section of that submission. Wrote (Ga1)–(Ga9), added the symmetric case and made the tie convention independent of the gaps.
- 19:10–19:12. Rechecked the entire gap calculation after these edits. In (Ga3) the moving pair excludes the fixed index, and each bond can occur at most $m+1$ times. In (Ga5) both orientations may occur, accounting for the factor four. In (Ga6) the cross term pays at most $1/16$ of the preceding count plus a constant times $m^2D/b^2$. The later steps use the ratio $4/8$ in (Ga7). Checked the terminal gaps, the balance condition for both signs, the change from conditional to product weights and the bound of four overlapping intervals, including at the right boundary. The prefix union bound applies to both concentration windows. No remaining issue found in this argument. It does not assert the limiting law of the height.

The following supplementary Python 3 checks, run with the standard library, verified 32,796 directed exchanges, the finite split identities and 4,950 interval covers. The general proof is in [gaps.md](gaps.md).

~~~python
from itertools import product

def gaps(word,a):
    result=[0]
    for x in word:
        if x==a:
            result[-1]+=1
        else:
            result.append(0)
    return tuple(result)

moves=0
for m in range(1,12):
    for word in product((-1,1), repeat=m):
        for a in (-1,1):
            main=gaps(word,a)
            targets=set()
            for i,y in enumerate(main[:-1]):
                for x in range(y):
                    new=list(main)
                    new[i]=x
                    new[i+1]+=y-x
                    targets.add(tuple(new))
            assert len(targets)==sum(main[:-1])
            for i,v in enumerate(word):
                if v!=a or -a not in word[i+1:]:
                    continue
                j=word.index(-a,i+1)
                new=list(word)
                new[i],new[j]=-a,a
                targets.remove(gaps(new,a))
                moves+=1
            assert not targets
print(moves,'directed moves PASS')

for S in range(101):
    w=[((43*x+S*19)%23)**2 for x in range(S+1)]
    assert (S+1)*sum((2*x-S)*w[x] for x in range(S+1))==2*sum(
        (x-y)*(w[x]-w[y]) for y in range(S+1) for x in range(y))
    if S>=12:
        assert 4*sum(S<=3*y<=2*S for y in range(S+1))>=S
    for h in range(2,S+1):
        for b in range(2,h+1,2):
            size=S-b//2-(h-b)+1
            assert size>=S-h+1 and size>=b//2
print('Fiber tests PASS')

cases=0
for n in range(2,101):
    for m in range(2,n+1):
        starts=set(range(0,n-m+1,m//2))|{n-m}
        assert len(starts)*m<=4*n
        for i in range(n):
            covering=[s for s in starts if s<=i<s+m]
            assert 1<=len(covering)<=4
            assert max(covering)+m>=min(n,i+m//8)
        cases+=1
print(cases,'interval covers PASS')
~~~
