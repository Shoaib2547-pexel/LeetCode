class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        reverse=0
        if(x<0):
            y=-x
        else:
            y=x
        while(y>0):
             
             lst_Digit=y%10
             y=y/10

             reverse=(reverse*10)+lst_Digit
       
        if(-2**31<=reverse<=2**31-1):
            if(x<0):
                reverse=-reverse
                return reverse

            else:
                return reverse
        else:
            return 0
        

        

num=123
S1=Solution()
print(S1.reverse(num))

