#include <stdio.h>

int main() {
    int arr[100], n, i;
    int *ptr, max;

    printf("Enter the number of elements: ");
    scanf("%d", &n);

    printf("Enter the array elements:\n");
    for(i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }

    ptr = arr;      // Pointer points to first element
    max = *ptr;     // Assume first element is maximum

    for(i = 1; i < n; i++) {
        if(*(ptr + i) > max) {
            max = *(ptr + i);
        }
    }

    printf("Maximum element = %d", max);

    return 0;
}