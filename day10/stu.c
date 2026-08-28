#include <stdio.h>
#include <stdlib.h>

struct Student {
    int rollNo;
    char name[50];
    float marks;
};

int main() {
    FILE *fp;
    struct Student s;
    int choice;

    do {
        printf("\n===== Student Database =====\n");
        printf("1. Add Student\n");
        printf("2. Display Students\n");
        printf("3. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1:
                fp = fopen("student.dat", "ab");
                if (fp == NULL) {
                    printf("Error opening file!\n");
                    exit(1);
                }

                printf("Enter Roll Number: ");
                scanf("%d", &s.rollNo);

                printf("Enter Name: ");
                scanf("%s", s.name);

                printf("Enter Marks: ");
                scanf("%f", &s.marks);

                fwrite(&s, sizeof(s), 1, fp);
                fclose(fp);

                printf("Student record added successfully!\n");
                break;

            case 2:
                fp = fopen("student.dat", "rb");
                if (fp == NULL) {
                    printf("No records found!\n");
                    break;
                }

                printf("\nRoll No\tName\tMarks\n");
                printf("--------------------------\n");

                while (fread(&s, sizeof(s), 1, fp)) {
                    printf("%d\t%s\t%.2f\n",
                           s.rollNo, s.name, s.marks);
                }

                fclose(fp);
                break;

            case 3:
                printf("Exiting...\n");
                break;

            default:
                printf("Invalid choice!\n");
        }

    } while (choice != 3);

    return 0;
}