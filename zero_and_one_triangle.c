#include <stdio.h>

int main(){
    int n;
    printf("Enter n : ");
    scanf("%d", &n);
    for (int i = 1; i <=n; i++)
    {
        for (int j = 1; j <=i; j++)
        {
            if (i ==n || i==1 ||(j==1||j==n))
            {
                printf("*");
            }
            else 
            printf("8");
        }
        printf("\n");
    }
    
    return 0;
}