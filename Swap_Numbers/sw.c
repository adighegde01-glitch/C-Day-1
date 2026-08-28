#include <stdio.h>

void swap(int *a, int *b)
{
    int temp;

    temp = *a;
    *a = *b;
    *b = temp;
}

int main()
{
    int x, y;

    printf("Enter two numbers: ");
    scanf("%d%d", &x, &y);

    printf("Before Swap: %d %d\n", x, y);

    swap(&x, &y);

    printf("After Swap: %d %d", x, y);

    return 0;
}
