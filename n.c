#include <stdio.h>

int main(){
    int n;
    printf("Enter n : ");
    scanf("%d", &n);
    
    for (int i = 1; i <=n; i++)
    {
        
        for (int j = 1; j <=i; j++)
        {
            printf("%d",j); //if i write j then it gives 123.. and with i it gives 11.. 22..like this

        }
        
        printf("\n");
    }
     
    return 0;
}