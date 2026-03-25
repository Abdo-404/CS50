#include <ctype.h>
#include <stdio.h>

int main(int x, char *y[26])
{
    char letter[] = {'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
                     'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'};
    char key[26] = {0};
    char mass[1000000] = {0};
    char output[1000000] = {0};
    int check = 0;
    
    if (y[1] == NULL)
    {
        printf("Usage: ./substitution key\n");
        return 1;
    }
    else if (y[1][26] != '\0')
    {
        printf("key must be 26 characters.\n");
        return 1;
    }

    for (int i = 0; i < 26; i++)
    {
        check = toupper(y[1][i]);
        if (check >= 'A' && check <= 'Z')
        {
            for (int j = 0; j < i; j++)
            {
                if (check == key[j])
                {
                    printf("key must not contain repeated characters.\n");
                    return 1;
                }
            }
            key[i] = check;
            // printf("%i\n", key[i]);
        }
        else
        {
            printf("key must only contain alphabetic characters.\n");
            return 1;
        }
    }
    key[26] = '\0';
    // printf("input key %s\n", y[1]);
    printf("key: %s\n", key);
    printf("plaintext: ");
    fgets(mass, sizeof(mass), stdin);
    printf("mass: %s", mass);

    for (int i = 0; mass[i] != '\0'; i++)
    {
        char c = toupper(mass[i]);
        if (c >= 'A' && c <= 'Z')
        {
            for (int j = 0; j < 26; j++)
            {
                if (c == letter[j])
                {
                    if (islower(mass[i]))
                    {
                        output[i] = tolower(key[j]);
                    }
                    else
                    {
                        output[i] = key[j];
                    }
                }
            } 
        }
        else
        {
            output[i] = mass[i];
        }
        output[i + 1] = '\0';
    }
    printf("ciphertext: %s\n", output);
    return 0;
}