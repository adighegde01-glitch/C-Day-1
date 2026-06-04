//Extend contains duplicate() ver2
#include<stdio.h>
int main()
{
    int arr[]={1,2,3,2,4,5,1,1};
    int n= 8;

    int found=0;
    for(int i=0;i < n;i++)
    {
        int count=1;
        for(int j=i+1;j<n;j++)
        {
            if(arr[i]==arr[j])
            {
                count++;
            }
        }
        if(count>1)
        {
            int alreadyPrinted=0;
            for(int k=0;k<i;k++)
            {
                if(arr[k]==arr[i])
                {
                    alreadyPrinted=1;
                    break;
                }
            }
            if(alreadyPrinted==0)
            {
                printf("%d appears %d times\n",arr[i],count);
                found=1;
            }
        }
    }
    if(found==0)
    {
        printf("No duplicates found");
    }
    return 0;
}    