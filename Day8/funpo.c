#include<stdio.h>
int add(int a, int b)
{
    return a*b;
}
int main()
{
    int (*ptr)(int,int);
    ptr=add;
    printf("%d",ptr(10,20));
    int (*ptr)(int,int);
    ptr1=subtract;
    printf("%d",ptr(10,20));


    return 0;
}