#include<stdio.h>
int main() 
{
    int max=*ptr;
    for(int i=1;i<n;i++)
    {
        if(*(ptr+i)>max)
        max=*(ptr+1);
    }
    printf("%d\t",*ptr);
    return 0;
}