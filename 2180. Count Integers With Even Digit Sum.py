class Solution(object):
    def countEven(self, num):
        """
        :type num: int
        :rtype: int
        """
        digssum=0
        count=0
        countup=0
        for i in range(1,num+1):
            temp=i
            while(temp!=0):
                last=temp%10
                digssum+=last
                temp=temp//10
            if(digssum%2==0):
                    count+=1
            digssum=0
        return count




        
