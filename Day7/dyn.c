#include <stdio.h>
#include <stdlib.h>

int main() {
    char *str;

    str = (char *)malloc(100 * sizeof(char));

    if (str == NULL) {
        printf("Memory allocation failed!");
        return 1;
    }

    printf("Enter a string: ");
    scanf("%99s", str);

    printf("You entered: %s\n", str);

    free(str);

    return 0;
}