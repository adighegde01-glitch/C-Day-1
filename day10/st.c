#include <stdio.h>

struct Student {
    int rollNo;
    char name[50];
    float marks;
};

int main() {
    FILE *fp;
    struct Student s;

    // Open file in write binary mode
    fp = fopen("student.dat", "wb");

    if (fp == NULL) {
        printf("Error opening file!\n");
        return 1;
    }

    // Input student details
    printf("Enter Roll Number: ");
    scanf("%d", &s.rollNo);

    printf("Enter Name: ");
    scanf("%s", s.name);

    printf("Enter Marks: ");
    scanf("%f", &s.marks);

    // Write structure to file
    fwrite(&s, sizeof(struct Student), 1, fp);

    fclose(fp);

    printf("Structure stored successfully in file.\n");

    return 0;
}