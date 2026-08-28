#include<stdio.h>
int main()
{
    int arr[5]={10,20,30,40,50};
    int key=30;
    for(int i=0;i<5;i++)
    {
        if(arr[i]==key)
        {
            printf("Found the search value  %d at the position:%d",arr[i],i);
            return 0;
        }
    }
    printf("Not Found");
}