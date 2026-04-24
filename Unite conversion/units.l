%{
#include "units.tab.h"
#include <stdlib.h>
int yywrap(void) { return 1; }
%}

%%

[0-9]+(\.[0-9]+)?    { yylval.d = atof(yytext); return NUMBER; }

"kg"   { yylval.u = KG; return UNIT; }
"g"    { yylval.u = G; return UNIT; }
"lb"   { yylval.u = LB; return UNIT; }

"c"    { yylval.u = CELSIUS; return UNIT; }
"f"    { yylval.u = FAHRENHEIT; return UNIT; }

"cm"   { yylval.u = CM; return UNIT; }
"mm"   { yylval.u = MM; return UNIT; }
"km"   { yylval.u = KM; return UNIT; }
"m"    { yylval.u = METER; return UNIT; }

[ \t]+               ;
\n                   return '\n';
.                    ;

%%
