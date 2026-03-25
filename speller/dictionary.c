#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "dictionary.h"


// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
}
node;

// Set global dictionary size integer and loaded boolean
int DICTIONARYSIZE = 0;
bool DICTIONARYLOADED = false;

const unsigned int N = 110;

// Hash table
node *table[N];

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    int wordlength = strlen(word);

    // Convert string to lowercase
    char *standardword = malloc(sizeof(char) * wordlength + sizeof(char));
    if (standardword == NULL)
    {
        free(standardword);
        return false;
    }

    for (int i = 0; i < wordlength + 1; i++)
    {
        standardword[i] = tolower(word[i]);
    }

    // Assign hash index number to word
    int whichhash = hash(standardword);

    bool found = false;

    // Create iterator node, check to see if applicable hash table entry has been initialized. If not, word is not in dictionary.
    if (table[whichhash]->next == NULL)
    {
        found = false;
    }

    else
    {
        node *iterator = table[whichhash]->next;

        // Iterate through linked list, checking for a match
        do
        {

            // Compare word to current node. If found, set found boolean to true and break
            if (strcmp(iterator->word, standardword) == 0)
            {
                found = true;
                break;
            }

            // Else, move on to the next node
            else
            {
                iterator = iterator->next;
            }
        } while (iterator != NULL);
    }

    // If the word was found, return true. Else, return false. Also, free memory.
    free(standardword);
    return found;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    int wordlength = strlen(word);

    // Calculate additive decimal value of word
    int worddec = 0;
    for (int i = 0; i < wordlength; i++)
    {
        worddec = worddec + word[i];
    }

    // Assign word to hash table linked list number.
    // Hash value here is assigned by placing the word in terms of decimal quantity by 50s.
    int hashvalue = 0;
    for (int i = 0; i < N;)
    {
        if (worddec >= i * 50 && worddec < (i + 1)*50)
        {
            hashvalue = i;
            break;
        }
        else
        {
            i++;
        }
    }

    // return hashvalue
    return hashvalue;

}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    for (int i = 0; i < N; i++)
    {
        table[i] = malloc(sizeof(node));
        table[i]->next = NULL;
    }

    // Open dictionary
    FILE *readdict = fopen(dictionary, "r");
    if (readdict == NULL)
    {
        return false;
    }

    else
    {
        // Create buffer to store largest word
        char *buffer = malloc(sizeof(char) * LENGTH + 1);

        bool success = true;

        // Read all words into memory
        while (fscanf(readdict, "%s", buffer) != EOF)
        {
            node *new_node = malloc(sizeof(node));
            if (new_node == NULL)
            {
                success = false;
            }

            // Assign new node to appropriate linked list in hash table
            else
            {
                strcpy(new_node->word, buffer);
                int whichlinked = hash(new_node->word);

                // Checks to see if this hash index has been initialized
                if (table[whichlinked]->next == NULL)
                {
                    table[whichlinked]->next = new_node;
                    new_node->next = NULL;
                    DICTIONARYSIZE++;
                }
                else
                {
                    new_node->next = table[whichlinked]->next;
                    table[whichlinked]->next = new_node;
                    DICTIONARYSIZE++;
                }
            }

        }

        fclose(readdict);
        free(buffer);

        // Check if memory allocation was successful
        if (success == true)
        {
            DICTIONARYLOADED = true;
            return true;
        }
        else
        {
            return false;
        }
    }
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    if (DICTIONARYLOADED == true)
    {
        return DICTIONARYSIZE;
    }
    else
    {
        return 0;
    }
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    bool success = false;
    for (int i = 0; i < N;)
    {
        if (table[i] == NULL)
        {
            i++;
        }

        else
        {
            node *iterator = table[i];
            node *tmp = iterator;
            while (iterator != NULL)
            {
                tmp = iterator;
                iterator = iterator->next;
                free(tmp);
                success = true;
            }
            i++;
        }
    }

    return success;
}