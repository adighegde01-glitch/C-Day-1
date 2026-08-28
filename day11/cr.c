#include <stdio.h>
#include <stdlib.h>

int main() {
    FILE *fp = NULL;
    int *arr = NULL;

    fp = fopen("data.txt", "r");
    if (fp == NULL) {
        printf("Error opening file.\n");
        goto cleanup;
    }

    arr = (int *)malloc(10 * sizeof(int));
    if (arr == NULL) {
        printf("Memory allocation failed.\n");
        goto cleanup;
    }

    printf("Resources allocated successfully.\n");

cleanup:
    if (arr != NULL) {
        free(arr);
        printf("Memory released.\n");
    }

    if (fp != NULL) {
        fclose(fp);
        printf("File closed.\n");
    }

    
    return 0;
}