%{
#include <stdio.h>
%}

%option noyywrap

%%
"int"|"if"|"else"      { printf("Palabra Reservada: %s\n", yytext); }
[a-zA-Z_][a-zA-Z0-9_]* { printf("Identificador: %s\n", yytext); }
[0-9]+                 { printf("Numero: %s\n", yytext); }
"+"|"-"|"="            { printf("Operador: %s\n", yytext); }
"{"|"}"|"("|")"|";"    { printf("Simbolo: %s\n", yytext); }
[ \t\n\r]+             {                                          }
.                      { printf("ERROR - No reconocido: %s\n", yytext); }
%%

int main() {
    yylex();
    return 0;
}