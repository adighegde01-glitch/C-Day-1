/* student name
    department 
    display both */

    #include<stdio.h>
    int main()
    {
        char std [60];
        char dep [60];
        printf("Enter the student name:");
        fgets(std,50,stdin);
        printf("Enter the department name:");
        fgets(dep,50,stdin);
        printf("Student :%s",std );
        printf("Department :%s",dep );
        return 0;
    }