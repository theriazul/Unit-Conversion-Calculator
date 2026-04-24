%{
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int yylex(void);
void yyerror(const char *s);
%}

%code requires {
    typedef struct { double v; int u; } Q;
    Q make(double v, int u);
    Q convert(Q q, int u2);

    // Unit constants
    #define KG 1
    #define G 2
    #define LB 3
    #define CELSIUS 4
    #define FAHRENHEIT 5
    #define METER 6
    #define CM 7
    #define MM 8
    #define KM 9
}

%union {
    double d;
    Q q;
    int u;
}

%token <d> NUMBER
%token <u> UNIT
%type <q> expr

%%

input:
    input expr '\n' { printf("%g\n", $2.v); }
    | /* empty */
;

expr:
    NUMBER UNIT    { $$ = make($1, $2); }
    | expr UNIT    { $$ = convert($1, $2); }
;

%%

void yyerror(const char *s) { printf("error\n"); }

Q make(double v, int u) {
    Q q; q.v = v; q.u = u; return q;
}

Q convert(Q q, int u2) {
    if (q.u == u2) return q;

    // Mass
    if (q.u == KG && u2 == LB) { q.v *= 2.20462; q.u = LB; return q; }
    if (q.u == LB && u2 == KG) { q.v /= 2.20462; q.u = KG; return q; }

    // Temperature
    if (q.u == CELSIUS && u2 == FAHRENHEIT) { q.v = q.v * 9/5 + 32; q.u = FAHRENHEIT; return q; }
    if (q.u == FAHRENHEIT && u2 == CELSIUS) { q.v = (q.v - 32) * 5/9; q.u = CELSIUS; return q; }

    // Length
    if (q.u == METER && u2 == CM) { q.v *= 100; q.u = CM; return q; }
    if (q.u == CM && u2 == METER) { q.v /= 100; q.u = METER; return q; }
    if (q.u == METER && u2 == MM) { q.v *= 1000; q.u = MM; return q; }
    if (q.u == MM && u2 == METER) { q.v /= 1000; q.u = METER; return q; }
    if (q.u == KM && u2 == METER) { q.v *= 1000; q.u = METER; return q; }
    if (q.u == METER && u2 == KM) { q.v /= 1000; q.u = KM; return q; }
    if (q.u == CM && u2 == MM) { q.v *= 10; q.u = MM; return q; }
    if (q.u == MM && u2 == CM) { q.v /= 10; q.u = CM; return q; }
    if (q.u == KM && u2 == CM) { q.v *= 100000; q.u = CM; return q; }
    if (q.u == CM && u2 == KM) { q.v /= 100000; q.u = KM; return q; }
    if (q.u == KM && u2 == MM) { q.v *= 1000000; q.u = MM; return q; }
    if (q.u == MM && u2 == KM) { q.v /= 1000000; q.u = KM; return q; }

    return q; // default: no conversion
}

int main() {
    return yyparse();
}
