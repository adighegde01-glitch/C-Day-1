#include <stdio.h>
#include <stdlib.h>

int main() {
    int *ptr;

    // Allocate memory for one integer
    ptr = (int *)malloc(sizeof(int));

    if (ptr == NULL) {
        printf("Memory allocation failed.\n");
        return 1;
    }

    // Store a value
    *ptr = 100;
    printf("Value = %d\n", *ptr);

    // Release the allocated memory
    free(ptr);

    // Good practice: set pointer to NULL
    ptr = NULL;

    printf("Memory released successfully.\n");

    return 0;
}