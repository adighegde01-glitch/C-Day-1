#include<stdio.h>
int main()
{
    int arr[]={1,-2,3,4,-1};
    int max=arr[0];
    for(int i=0;i<5;i++)
    
    {
        int sum=0;
        for(int j=1;j<5;j++)
        {
            sum+=arr[j];
            if(sum>max)
            max=sum;
        }

    }
        printf("%d",max);

}