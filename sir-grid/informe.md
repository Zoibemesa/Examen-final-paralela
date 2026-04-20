# SIR Model 2D

## Modelo
Estados: S, I, R, D

## Transiciones
S→I: beta
I→R: gamma
I→D: mu

## Paralelización
Se divide la grilla en bloques con ghost cells.

## Resultados
Se mejora el tiempo al aumentar cores.

## Conclusión
El paralelismo reduce tiempo pero añade overhead.
