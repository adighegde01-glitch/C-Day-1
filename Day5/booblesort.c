#include<stdio.h>
int main()
{
    int arr[5]={78,45,90,23,67};
    for(int i=0;i<4;i++)
    {
        for(int j=0;j<4-1;j++)
        {
            if(arr[j]>arr[j+1])
            {
                int temp=arr[j];
                arr[j]=arr[j+1];
                arr[j+1]=temp;
            }
        }
    }
    for(int i=0;i<5;i++)
    printf("%d\n",arr[i]);

    return 0;
    
}