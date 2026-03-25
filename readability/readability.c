#include <stdio.h>
int main()
{   
    char name[1000000] = {0};
    int letters = 0, words = 1, sentences = 0, i = 0, index = 0;
    float L = 0, S = 0;
    printf("Text: ");
    fgets(name, sizeof(name), stdin);
    while (name[i] != '\0')
    {
        // if(name[i] <= 'z' && name[i] >= 'a' || name[i] <= 'Z' && name[i] >= 'A')
        if (name[i] != ' ' && name[i] != '.' && name[i] != '!' && name[i] != '?' &&
            name[i] != '\n' && name[i] != '\t')
        {
            letters++;
        }
        if (name[i] == '.' || name[i] == '!' || name[i] == '?')
        {
            sentences++;
        }
        if (name[i] == ' ')
        {
            words++;
        }
        i++;
    }
    // printf("Letters: %d\n", letters);
    // printf("Words: %d\n", words);
    // printf("Sentences: %d\n", sentences);
    // printf("s: %d\n", i);
    L = (float) letters / words * 100;
    S = (float) sentences / words * 100;
    index = 0.0588 * L - 0.296 * S - 15.8;
    if (index < 1)
    {
        printf("Before Grade 1\n");
    }
    else if (index >= 16)
    {
        printf("Grade 16+\n");
    }
    else
    {
        printf("Grade %d\n", (int) index);
    }
    return 0;
}