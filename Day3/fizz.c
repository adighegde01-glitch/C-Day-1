#include<stdio.h>
#include<math.h>
int main()
{
    int n=12,count=0;
    scanf("%d",&n);
    while(n)
    {
        count=count+(n&1);
        n = n>>1; //13>>1
        //count +=n&l;
        //n>>=1;
    }
    printf("%d",count);
    return 0;
}