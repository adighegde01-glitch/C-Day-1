#include <stdio.h>

int main() {
    int arr1[50], arr2[50], merged[100];
    int n1, n2, i;
    int *p1, *p2, *pm;

    printf("Enter size of first array: ");
    scanf("%d", &n1);

    printf("Enter elements of first array:\n");
    for(i = 0; i < n1; i++) {
        scanf("%d", &arr1[i]);
    }

    printf("Enter size of second array: ");
    scanf("%d", &n2);

    printf("Enter elements of second array:\n");
    for(i = 0; i < n2; i++) {
        scanf("%d", &arr2[i]);
    }

    p1 = arr1;
    p2 = arr2;
    pm = merged;

    for(i = 0; i < n1; i++) {
        *pm = *p1;
        pm++;
        p1++;
    }

    for(i = 0; i < n2; i++) {
        *pm = *p2;
        pm++;
        p2++;
    }

    printf("Merged Array: ");
    for(i = 0; i < n1 + n2; i++) {
        printf("%d ", merged[i]);
    }

    return 0;
}