class Solution(object):
    def addToArrayForm(self, num, k):
        """
        :type num: List[int]
        :type k: int
        :rtype: List[int]
        """
        dig=0
        for i in num:
            dig=(dig*10)+i
        sum=dig+k
        stri=str(sum)
        res=[]
        for d in stri:
            res.append(int(d))
        return res

        
