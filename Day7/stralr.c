#include <stdio.h>
#include <string.h>

int main() {
    char str1[100], str2[100];
    int i = 0;

    printf("Enter first string: ");
    scanf("%s", str1);

    printf("Enter second string: ");
    scanf("%s", str2);

    while (str1[i] != '\0' || str2[i] != '\0') {
        if (str1[i] != '\0')
            printf("%c", str1[i]);

        if (str2[i] != '\0')
            printf("%c", str2[i]);

        i++;
    }

    return 0;
}