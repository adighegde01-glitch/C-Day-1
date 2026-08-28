#include <stdio.h>

struct Student
{
    int rollNo;
    char grade;
    float marks;
};

int main()
{
    printf("Size of structure Student = %lu bytes\n", sizeof(struct Student));

    return 0;
}