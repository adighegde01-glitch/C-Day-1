#include <stdio.h>

int main()
{
    int *ptr;   // Wild pointer (uninitialized)

    printf("Address stored in ptr = %p\n", ptr);

    return 0;
}