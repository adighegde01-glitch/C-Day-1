// Modified 2 sum - Print all pairs and count them 
#include<stdio.h>
int main(){
    int arr[]={2,7,11,15,5,4};
    int n=6;
    int target = 9;
    int count=0;
    printf("The pairs are:\n");
    for(int i=0;i<n;i++)
    {
        for(int j=i+1;j<n;j++)
        {
            if(arr[i]+arr[j]==target)
            {
                printf("%d,%d\n",arr[i],arr[j]);
                count++;
            }
        }
    }
    printf("Total pairs = %d",count);
    return 0;
}    