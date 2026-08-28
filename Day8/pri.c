#include <stdio.h>

int main()
{
    int num = 10;
    int *ptr;
    int **dptr;

    ptr = &num;      // ptr stores address of num
    dptr = &ptr;     // dptr stores address of ptr

    printf("Value of num = %d\n", num);
    printf("Value using *ptr = %d\n", *ptr);
    printf("Value using **dptr = %d\n", **dptr);

    return 0;
}