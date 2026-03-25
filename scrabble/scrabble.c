#include <ctype.h>
#include <stdio.h>

int main()
{
    char player_1[100] = {0}, player_2[100] = {0};
    char letter[] = {'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                     'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'};
    char score[] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};
    int sum_1 = 0, sum_2 = 0;
    printf("Player 1:");
    scanf("%100s", player_1);
    printf("Player 2:");
    scanf("%100s", player_2);
    for (int i = 0; i < 100; i++)
    {
        for (int j = 0; j < 26; j++)
        {
            if (toupper(player_1[i]) == letter[j])
            {
                sum_1 += score[j];
            }
        }
    }
    // printf("Player 1 score: %d\n", sum_1);
    for (int i = 0; i < 100; i++)
    {
        for (int j = 0; j < 26; j++)
        {
            if (toupper(player_2[i]) == letter[j])
            {
                sum_2 += score[j];
            }
        }
    }
    // printf("Player 2 score: %d\n", sum_2);
    if (sum_1 > sum_2)
    {
        printf("Player 1 wins!\n");
    }
    else if (sum_1 < sum_2)
    {
        printf("Player 2 wins!\n");
    }
    else
    {
        printf("Tie!\n");
    }
    return 0;
}