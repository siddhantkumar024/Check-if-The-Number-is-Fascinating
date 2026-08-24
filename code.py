class Solution:
    def isFascinating(self, n: int) -> bool:
        d=2*n
        t=3*n
        s=''
        s+=str(n)+str(d)+str(t)
        h=list(s)
        d={}
        for num in h:
            if num not in d:
                d[num]=1
            else:
                d[num]+=1
        for k,v in d.items():
            if k=='0':
                return False
            if v!=1:
                return False
        return True
            
        
