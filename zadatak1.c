#include <stdio.h>
#include <string.h>
#include <stdlib.h>

const void* mymax(const void *base, size_t nmemb, size_t size,
                  int (*compar)(const void *, const void *))
{
  const void *max = base;
  for (size_t i = 1; i < nmemb; i++){
    const void *current = (const char*)base + i * size;
    if (compar(current, max) > 0){
      max = current;
    }
  }
  return max;
}

int gt_int(const void *a, const void *b){
  return *(const int*)a > *(const int*)b ? 1 : 0;
}

int gt_char(const void *a, const void *b){
  return *(const char*)a > *(const char*)b ? 1 : 0;
}

int gt_str(const void *a, const void *b){
  return strcmp(*(const char**)a, *(const char**)b) > 0 ? 1 : 0;
}

int main(){
  int arr_int[] = { 1, 3, 5, 7, 4, 6, 9, 2, 0 };
  char arr_char[] = "Suncana strana ulice";
  const char* arr_str[] = {
    "Gle", "malu", "vocku", "poslije", "kise",
    "Puna", "je", "kapi", "pa", "ih", "njise"
  };

  const int *max_int = (const int*)mymax(arr_int, 9, sizeof(int), gt_int);
  printf("Max int: %d\n", *max_int);

  const char *max_char = (const char*)mymax(arr_char, strlen(arr_char), sizeof(char), gt_char);
  printf("Max char: %c\n", *max_char);

  const char **max_str = (const char**)mymax(arr_str, 11, sizeof(const char*), gt_str);
  printf("Max string: %s\n", *max_str);

  return 0;
}
