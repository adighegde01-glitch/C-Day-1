#include<stdio.h>
int main()
{
    int a[2][2]={{5,6},{7,8}};
    int b[2][2]={{6,7},{8,9}};
    int C[2][2];
    for(int i=0;i<2;i++)
    {
        for(int j=0;j<2;j++)
        {
            C[i][j]=a[i][j]+b[i][j];
            printf("%d\t",C[i][j]);

        }
    }
    return 0;
}