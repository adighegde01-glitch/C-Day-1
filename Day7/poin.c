#include<stdio.h>
int main()
{
    int age=20;
    int *ptr=&age;
    printf("Value =%d\n",age);
    printf("Address =%p\n",&age);
    printf("Pointer =%p\n",ptr);
    printf("Deference = %d\n",*ptr);
    return 0;
}