//Enter 5 numbers using scanf(), store in array, print in reverse order
#include<stdio.h>
int main()
{
    int arr[5];
    int i;

    printf("Enter 5 numbers :\n");

    for(i=0;i<5;i++)
{
    scanf("%d",&arr[i]);
}
printf("Numbers in reverse order :\n");
  for(i=4; i>=0;i--)
{
    printf("%d\n",arr[i]);
}
return 0;
}
