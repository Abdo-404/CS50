#include <stdio.h>
int main()
{
    int number;
    do
    {
        printf("Hight:");
        scanf("%i", &number);
        if (number > 0 && number < 20)
        {
            for (int i = 0; i < number; i++)
            {
                for (int j = 0; j < number - i - 1; j++)
                {
                    printf(" ");
                }
                for (int k = 0; k < i + 1; k++)
                {
                    printf("#");
                }
                printf("  ");
                for (int l = 0; l < i + 1; l++)
                {
                    printf("#");
                }
                printf("\n");
            }
        }
    }
    while (number <= 0 || number >= 20);
    return 0;
}