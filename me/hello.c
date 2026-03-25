#include <stdio.h>
int main()
{
    printf("what is your name?\n");
    char name[100];
    scanf("%s", name);
    printf("hello, %s\n", name);
    return 0;
}
