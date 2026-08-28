#include <stdio.h>

int main() {
    FILE *fp;
    fp = fopen("errorlog.txt", "a");

    if (fp == NULL) {
        printf("Unable to open file.\n");
        return 1;
    }

    fprintf(fp, "Error: Invalid Password!\n");
    fprintf(fp, "Error: File Not Found!\n");
    fprintf(fp, "Error: Memory Allocation Failed!\n");

    fclose(fp);

    printf("Errors logged successfully.\n");

    return 0;
}