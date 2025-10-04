#include <stdio.h>

int main(){
    int n;
    printf("Enter n : ");
    scanf("%d", &n);
    int a;
    for (int i = 1; i <=n; i++)
    {
        if(i%2!=0) a = 1;
        for (int j = 1; j <=n; j++)
        {
          printf("*");  
        }
        printf(" ");
    }
    
    return 0;
}