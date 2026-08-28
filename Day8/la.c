#include <stdio.h>

int main()
{
    int arr[10], n, *ptr, largest;

    printf("Enter the number of elements: ");
    scanf("%d", &n);

    printf("Enter %d elements:\n", n);
    for(int i = 0; i < n; i++)
    {
        scanf("%d", &arr[i]);
    }

    ptr = arr;          // Pointer points to the first element
    largest = *ptr;     // Assume first element is the largest

    for(int i = 1; i < n; i++)
    {
        if(*(ptr + i) > largest)
        {
            largest = *(ptr + i);
        }
    }

    printf("Largest element = %d\n", largest);

    return 0;
}